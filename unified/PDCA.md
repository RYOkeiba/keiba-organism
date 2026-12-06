# 統合研究 PDCA：定期起動と時点保全

## 2026-12-05 の観測と判断

- 統合 Runner は有効で `main` にあり、15分 cron は構文上有効。11:24 JST の履歴には手動実行しかなく、欠落時刻の GitHub 内部理由は未確定。未登録・キャンセル・クォータなどを推測で原因扱いしない。独立した既存の履歴研究の正常完了を条件付きの補助起点にし、自動本体と区別する。[起動証跡](SCHEDULER_HEALTH.md)
- 取得が遅れたレースは従来の締切で除外する。定期起動が途切れても期限を遡らせず、後知恵を予測に使わない。
- 公開前の失敗を示すテストでは、従来の失敗回復が、同じ checkout 内の未公開コミットも一緒に push し得た。今後は最新の remote main から隔離した作業ツリーで障害だけを追記し、rebase 後も既存 JSONL が厳密に同じバイト接頭辞であることを検査する。
- [既存バックテスト](backtest/reports/BACKTEST_REPORT.md) の NAR 419件ではロジスティック基準が両 HGB に優位。履歴の疎さ、過学習、競走内確率の較正差は候補仮説。事後の馬体重・出走構成、予定発走順の結果利用は当時利用可能であったことの証拠にならない。
- ライブ研究は公式結果の取得完了時刻を可用性の上限とし、予測入力より厳密に早いものだけに限定。時刻欠損、遡行、未確定・事後収集ラベル、矛盾する同時刻結果は採用しない。既存のロック、昇格条件と予算配分は変更しない。

## 再検証の判定

1. GitHub の `schedule`／`workflow_run`／`workflow_dispatch` を分けて、起動だけでなく NAR 窓内取得、台帳追記、公開まで確認する。両方の定期起動が止まれば補助経路も完全の保証にはならない。
2. 元の 648件の原データは Git 管理外で、公開コミットに母集団のバイト列・取得時点の証跡がない。同一標本の再採点結果は未計測。診断用固定ブレンドは本番に入れず、再現用の生データと時点証跡が揃った段階で、同一レース・同一fold・2026-12-04以前のロックボックス上で全候補を比較する。結果公表の証跡を確認できない過去データでは少なくともJST日跨ぎの保守的な embargo を置き、発走前の取得が証明できない特徴量は落とす。LogLoss・Brierのペア差、開催日ブロック・ブートストラップ、全候補×両指標にHolm補正を使う。改善を確認するまでモデルや配分を選ばない。

### Unified paper prediction: safe autonomous learning

* Start fitting each domain after ten distinct eligible race cards have
  authoritative settled matches. Bootstrap across sealed monthly partitions;
  never manufacture a pre-race snapshot from an archive or a current result page.
  A training label/version must have been observed before the target snapshot
  (strict inequality, stronger than before race start). No payout values pass
  the label projection. The historical pre-race locks are never re-issued.
* Strong logistic (C=0.10) is the fixed tabular reference. The single registered
  challenger is the fixed 75% logistic / 25% regularized HGB blend. Every scored
  challenger prediction and its three simultaneous references are sealed before
  the race and checked against the paper locks. The first sample with 300
  distinct paired races and 10 JST race dates is the promotion holdout; the
  same candidate does not retest on an opportunistically extended sample.
* All six paired differences (LogLoss and multiclass Brier against active,
  uniform and logistic) must be negative with negative Bonferroni-adjusted
  upper bounds from the five-race-day block bootstrap. Fit-readiness alone
  cannot replace uniform. On a pass, only unified virtual prediction switches
  on the next eligible card; the active training fold is frozen at promotion
  time, retained unless a future distinct candidate earns the gate. The
  imported legacy production and the S1–S5 allocation rules are independent.

公開フィードの `publication` は、日付またはレース内容が変わって書き出した際の GitHub イベント・実行 ID・試行番号。単なる再実行で同じ内容なら、更新時刻も起動元も変えない。`native_schedule` は定期の初回、`schedule_rerun` はその再実行、`workflow_run_fallback` は連鎖起動、`dispatch` は UI/API の区別がつかない明示起動。`unattributed` や項目のない既存データは、自動更新の証拠にしない。

駆け印の当日公式着順は 2026-12-07 JST から、発走予定の +12 分から +30 分未満の実行枠で早期確認する。着順と対応する公式払戻の検証（暫定・審議中を拒否、単勝の対象一致）が通ったときだけ公開する。同一レース版の早期確認は1回（1実行8Rまで）、通常の15分刻みを維持する。予想・学習・署名済み結果／仮想精算・過去の成績比較は従来の +30 分以降。早期結果と正式データが共存するときは正式データを優先する。早期確認の診断は当日差替えの専用ファイルに隔離し、払戻金額は含めない。
