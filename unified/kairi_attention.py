"""Auditable private K.A.I.R.I. attention tiers; no publication or model changes."""
from collections import Counter
import math
from pathlib import Path

from . import core as c, pre_race_win_odds as odds, kairi_jockey_topics

TOPICS = Path("kairi_data/attention_topic_links.jsonl")
LEVELS = {30: "気になる", 50: "ズレあり", 75: "注目", 90: "ウマいレース"}
TOLERANCE_SECONDS = 60  # Pilot quality window, not a claim about feed cadence.
MINUTES_BEFORE = 15
REASONS = {
    "topic_verified": "公式のファン投票を対象レースと馬IDに照合しました。",
    "confirmed_rank_gap": "発走前の市場人気と、競走情報による予想の順位に2つ以上の差がありました。",
    "no_snapshot": "発走前に固定した出馬表がまだありません。",
    "no_topic_link": "このレースと馬に照合できた公式の話題はまだありません。",
    "no_full_quote": "全頭分がそろった発走前の単勝オッズがありません。",
    "comparison_window_missed": "発走15分前（前後1分）の同じ時間帯で照合できませんでした。",
    "no_form_forecast": "同じ出馬表の、全頭同率ではない実力予想がありません。",
    "no_distinct_gap": "順位差が2つ未満、または比較する首位が同率でした。",
    "repeat_validation_pending": "別時点の再確認と、似た条件の独立検証がまだありません。",
    "forward_validation_pending": "将来の別開催での再現確認と公開承認がまだありません。",
}


def _link_topics(root, observations, snapshots, as_of):
    from .kairi_collect import official_article, eligible_before
    official = {r["sha256"]: r for r in observations}
    linked = {}
    for link in c.read_rows(root / TOPICS):
        c.verify(link)
        if set(link) != {"domain","race_id","scheduled_start_utc","snapshot_sha256",
                         "captured_utc","observation_sha256","horse_id","sha256"}:
            raise ValueError("Unknown K.A.I.R.I. topic link schema")
        snap = snapshots.get(c.race_version(link))
        obs = official.get(link["observation_sha256"])
        when = c.stamp(link["captured_utc"])
        if (link["domain"] != "jra" or not snap or snap["sha256"] != link["snapshot_sha256"]
                or when > as_of
                or not c.stamp(snap["captured_utc"]) <= when < c.stamp(snap["scheduled_start_utc"])
                or not obs or not official_article(obs.get("url", "")) or not eligible_before(obs, when)):
            raise ValueError("Unverified, orphaned or late K.A.I.R.I. topic link")
        horses = [r for r in snap["runners"] if r.get("horse_id") and r["horse_id"] == link["horse_id"]]
        if len(horses) != 1 or sum(v["horse_name"] == horses[0].get("horse_name")
                                  for v in obs["observed_html_rows"]) != 1:
            raise ValueError("K.A.I.R.I. topic does not match the linked active horse")
        linked.setdefault(c.race_version(link), []).append(
            {"number": horses[0]["number"], "source_url": obs["url"], "link_sha256": link["sha256"]})
    return linked


def _market_gap(quote, forecast, snapshot, start, as_of):
    if quote is None:
        return None, "no_full_quote"
    odds.validate_record(quote, snapshot)
    if not forecast:
        return None, "no_form_forecast"
    c.verify(forecast)
    q_at, f_at = (c.stamp(r["captured_utc"]) for r in (quote, forecast))
    target = start - c.dt.timedelta(minutes=MINUTES_BEFORE)
    if (forecast["snapshot_sha256"] != snapshot["sha256"] or c.race_version(forecast) != c.race_version(snapshot)
            or not (q_at <= as_of < start and c.stamp(snapshot["captured_utc"]) <= f_at <= as_of)
            or max(abs((q_at-target).total_seconds()), abs((f_at-target).total_seconds()),
                   abs((f_at-q_at).total_seconds())) > TOLERANCE_SECONDS):
        return None, "comparison_window_missed"
    p = forecast.get("vectors", {}).get("logistic", {})
    if (set(p) != set(quote["win_odds"]) or not all(
            type(x) in (float, int) and math.isfinite(x) and 0 <= x <= 1 for x in p.values())
            or not math.isclose(sum(p.values()), 1, abs_tol=1e-8)
            or max(p.values()) - min(p.values()) <= 1e-10):
        return None, "no_form_forecast"
    leader = max(p, key=p.get)
    if sum(math.isclose(v, p[leader], rel_tol=0, abs_tol=1e-10) for v in p.values()) != 1:
        return None, "no_distinct_gap"
    prices = {n: float(value) for n, value in quote["win_odds"].items()}
    market_rank = 1 + sum(v < prices[leader] for v in prices.values())
    if market_rank < 3 or list(prices.values()).count(prices[leader]) != 1:
        return None, "no_distinct_gap"
    return {"number":int(leader), "market_rank":market_rank, "form_rank":1,
            "comparison":"sealed_logistic_reference", "odds_sha256":quote["sha256"],
            "form_sha256":forecast["sha256"], "observed_utc":quote["captured_utc"]}, None


def evaluate(root, state, observations, as_of):
    """Read the verified state and score only still-upcoming JRA flat cards."""
    plan = c.read_json(root / c.PLAN, default=None)
    if plan is not None:
        c.verify(plan)
    snapshots = {c.race_version(r): r for r in state["snapshots"]
                 if r["domain"] == "jra" and r.get("pre_race_valid") is True}
    topics = _link_topics(root, observations, snapshots, as_of)
    quotes = {r["snapshot_sha256"]: r for r in state.get(odds.PARTITION, ())}
    forecasts = {r["snapshot_sha256"]: r for r in state.get("learning_forecasts", ())}
    races = []
    for r in (plan or {}).get("races", []):
        start = c.stamp(r["scheduled_start_utc"])
        if (r["domain"] != "jra" or r["surface"] not in c.FLAT or r.get("cancelled")
                or not as_of < start or start.astimezone(c.JST).date() != as_of.astimezone(c.JST).date()):
            continue
        v = c.race_version(r)
        snap = snapshots.get(v)
        evidence = topics.get(v, [])
        gap, blocked = (None, "no_snapshot")
        if snap and c.stamp(snap["captured_utc"]) <= as_of:
            key = snap["sha256"]
            gap, blocked = _market_gap(quotes.get(key), forecasts.get(key), snap, start, as_of)
        tier = 50 if gap else 30 if evidence else None
        confirmed = (["topic_verified"] if evidence else []) + (["confirmed_rank_gap"] if gap else [])
        missing = [x for x in ("no_topic_link" if not evidence else None, blocked,
                               "repeat_validation_pending", "forward_validation_pending") if x]
        races.append(c.signed({"domain":"jra","race_id":r["race_id"],"scheduled_start_utc":c.iso(start),
                               "created_utc":c.iso(as_of),"tier":tier,"label":LEVELS.get(tier,"判定材料なし"),
                               "reasons":[{"code":x,"text":REASONS[x]} for x in confirmed],
                               "blocked":[{"code":x,"text":REASONS[x]} for x in missing],
                               "topic_evidence":evidence,"market_comparison":gap,"publishable":False}))
    counts = Counter(str(r["tier"] or "unrated") for r in races)
    jockey_topics=kairi_jockey_topics.verified_topics((plan or {}).get("races",[]), snapshots, observations, as_of)
    return {"version":"attention_v1", "private_only":True, "comparison_minutes_before":MINUTES_BEFORE,
            "active_tiers":[30, 50], "held_tiers":[75, 90], "counts":{str(n):counts[str(n)] for n in LEVELS}
            | {"unrated":counts["unrated"]}, "races":races,
            "verified_jockey_topics":jockey_topics,
            "verified_jockey_topic_count":len(jockey_topics)}


def main(argv=None):
    """Print detailed, non-public diagnostics to the caller, never to git."""
    import argparse
    import json
    from .kairi_collect import OBS

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("unified"))
    args = parser.parse_args(argv)
    print(json.dumps(evaluate(args.root, c.inspect(args.root), c.read_rows(args.root / OBS), c.now()),
                     ensure_ascii=False, allow_nan=False))


if __name__ == "__main__":
    main()
