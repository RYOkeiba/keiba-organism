# 生命活動モニター

最終記録 UTC: 2026-12-05T14:23:53.503776+00:00

| 指標 | 状態 |
|---|---|
| 孤立の原因区分：レース原本なし（予測／評価） | 25／25 |
| シャドー独立比較（昇格なし） | f85f14493b172422866af3aa40d8d24f49abafee5ee865ea551c36b1fac4279f: n=0, ΔLogLoss=未計測, ΔBrier=未計測 (waiting_for_verified_prestart) |
| 稼働記録 | 55 |
| 取得レース | 611 |
| 予測記録 | 636 |
| 評価記録 | 636 |
| 共通ID | 611 |
| 検証済み整合ID | 611 |
| 適格評価 | 611 |
| 孤立ID | 25 |
| 未予測 | 0 |
| 現世代 | 2 |
| 平均LogLoss | 2.690474 (n=611) |
| 平均Brier Score | 0.929930 (n=611) |
| 現世代適格評価 | 190 |
| 現世代平均LogLoss | 2.683282 (n=190) |
| 現世代平均Brier Score | 0.929906 (n=190) |
| ID整合性 | 不整合 |
| 停滞状態 | metric_plateau |
| 停滞判定対象サイクル | 5 |
| 候補実験 | 1 |
| ロールバック完了 | 0 |
| 紙上収支 | 未計測 |
| 完成判定 | 未達成 |

## 現在の障害

Historical archive and evaluation coverage incomplete / ID整合性未成立。孤立ID 25件、未予測 0件。

## 研究上の制約

Historical archive is not independently verified; no certified pre-race snapshots

適格評価のみを平均指標の集計対象とする。
孤立ID・不整合レコードは原本を保持したまま除外する。

候補実験は正式世代設定と分離する。

詳細は [独立研究モニター](MONITOR.md) と [HTMLダッシュボード](docs/index.html) を参照。

