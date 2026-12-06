"""Join reviewed public licence notices to signed pre-start official cards.

This is an editorial evidence lane: it does not produce forecasts, features,
scores, price signals or public recommendations.
"""
from datetime import date
from . import core as c

# Reviewed source -> exact JRA card jockey ID and the article's licence dates.
# No fuzzy name guessing, no applying an old notice to a later licence.
REVIEWED = {
    "https://www.jra.go.jp/news/202612/120201.html": {
        "title": "ライアン・ムーア騎手に短期免許交付",
        "jockey_name": "R.ムーア",
        "jockey_id": "5366",
        "from_jst": "2026-12-05",
        "through_jst": "2026-12-07",
    },
}


def verified_topics(races, snapshots, observations, now, *, reviewed=None):
    catalogue = REVIEWED if reviewed is None else reviewed
    today = now.astimezone(c.JST).date()
    sources={}
    for observation in observations:
        spec=catalogue.get(observation.get("url"))
        if spec is None:
            continue
        c.verify(observation)
        if (observation.get("kind") != "jockey_event_review"
                or observation.get("domain") != "jra"
                or observation.get("title") != spec["title"]
                or not c.stamp(observation["captured_utc"]) <= now
                or not date.fromisoformat(spec["from_jst"]) <= today <= date.fromisoformat(spec["through_jst"])):
            continue
        sources[observation["url"]]=(observation,spec)
    if not sources:
        return []
    out=[]
    for race in races:
        start=c.stamp(race["scheduled_start_utc"])
        if (race["domain"]!="jra" or race.get("surface") not in c.FLAT or race.get("cancelled")
                or race.get("status")=="unconfirmed" or start.astimezone(c.JST).date()!=today
                or now>=start):
            continue
        card=snapshots.get(c.race_version(race))
        if not card or card.get("pre_race_valid") is not True or c.race_version(card)!=c.race_version(race):
            continue
        c.verify(card)
        if not c.stamp(card["captured_utc"])<=now<start:
            continue
        for url,(source,spec) in sources.items():
            entries=[h for h in card["runners"] if h.get("jockey_id")==spec["jockey_id"]]
            if len(entries)!=1:
                continue
            horse=entries[0]
            if not horse.get("horse_name"):
                continue
            out.append({"race_id":race["race_id"],"scheduled_start_utc":c.iso(start),
                        "venue_code":race["venue_code"],"race_number":race["race_number"],
                        "horse_number":horse["number"],"horse_name":horse["horse_name"],
                        "jockey_name":spec["jockey_name"],"notice_url":url,
                        "source_sha256":source["sha256"],"snapshot_sha256":card["sha256"],
                        "classification":"verified_official_notice_not_a_score"})
    return sorted(out,key=lambda x:(x["scheduled_start_utc"],x["race_id"],x["notice_url"]))
