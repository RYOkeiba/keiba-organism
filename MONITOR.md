# 独立研究モニター

更新 UTC: 2026-12-05T14:54:47.346487+00:00

終了済みレースの統計研究。発走前の公開証跡は未確認。未計測はゼロと区別する。

## 観測指標

| 指標 | 値 |
| --- | --- |
| 孤立の原因区分：レース原本なし（予測／評価） | 12／12 |
| シャドー独立比較（昇格なし） | f85f14493b172422866af3aa40d8d24f49abafee5ee865ea551c36b1fac4279f: n=0, ΔLogLoss=未計測, ΔBrier=未計測 (waiting_for_verified_prestart) |
| 世代 | 2 |
| レース件数 | 624 |
| 予測件数 | 636 |
| 評価件数 | 636 |
| 平均 LogLoss | 2.691726 (n=624) |
| 平均 Brier Score | 0.930040 (n=624) |
| 台帳イベント | 56 |
| 共通ID件数 | 624 |
| 検証済み整合ID | 624 |
| 適格評価件数 | 624 |
| 孤立ID件数 | 12 |
| 未予測レース | 0 |
| ID整合性 | 不整合 |
| 現世代適格評価件数 | 190 |
| 現世代平均LogLoss | 2.683282 (n=190) |
| 現世代平均Brier Score | 0.929906 (n=190) |
| 停滞状態 | metric_plateau |
| 停滞判定対象サイクル | 5 |
| 評価推移記録数 | 18 |
| 候補実験件数 | 1 |
| ロールバック完了件数 | 0 |

## ID整合性詳細

| 項目 | 件数 | ID |
| --- | --- | --- |
| 取得のみ・予測なし | 0 |  |
| 取得なし・予測あり | 12 | 202206020311, 202206020411, 202206020511, 202206020711, 202206020811, 202206030311, 202207020211, 202207020311, 202209010711, 202209011011, 202209011211, 202209020411 |
| 取得なし・評価あり | 12 | 202206020311, 202206020411, 202206020511, 202206020711, 202206020811, 202206030311, 202207020211, 202207020311, 202209010711, 202209011011, 202209011211, 202209020411 |
| 予測なし・評価あり | 0 |  |
| 予測あり・評価なし | 0 |  |
| 取得の重複・無効ID | 0 |  |
| 予測の重複・無効ID | 0 |  |
| 評価の重複・無効ID | 0 |  |

## 特徴量重み

| 特徴量 | 重み |
| --- | --- |
| frame | 0 |
| number | 0 |
| weight | 0.05 |

## 世代判定履歴

| 世代 | 旧 LogLoss | 候補 LogLoss | 旧 Brier | 候補 Brier | 判定 |
| --- | --- | --- | --- | --- | --- |
| 1 | 2.7199161236453837 | 2.7086725463223797 | 未計測 | 未計測 | accepted |

## 停滞検知

| 項目 | 値 |
| --- | --- |
| stagnant | True |
| reason | metric_plateau |
| generation | 2 |
| observed_cycles | 5 |
| total_valid_cycles | 5 |
| excluded_cycles | 12 |
| required_cycles | 3 |
| log_loss_gain | -0.0004803 |
| brier_gain | 0.00019468 |

## ロールバック履歴

| UTC | 状態 | 理由 | 復元前世代 | 復元先世代 |
| --- | --- | --- | --- | --- |
| 記録なし |  |  |  |  |

## 集計除外ID

| 区分 | ID |
| --- | --- |
| 孤立ID | 202206020311, 202206020411, 202206020511, 202206020711, 202206020811, 202206030311, 202207020211, 202207020311, 202209010711, 202209011011, 202209011211, 202209020411 |
| 評価対象外 | 202206020311, 202206020411, 202206020511, 202206020711, 202206020811, 202206030311, 202207020211, 202207020311, 202209010711, 202209011011, 202209011211, 202209020411 |

## 直近の障害記録

| UTC | 記録元 | 内容 |
| --- | --- | --- |
| 2026-12-05T14:54:46.397896+00:00 | 47532976202-1.json | Historical archive and evaluation coverage incomplete |
| 2026-12-05T14:23:53.503776+00:00 | 47530095906-1.json | Historical archive and evaluation coverage incomplete |
| 2026-12-05T14:14:32.597224+00:00 | 47529184051-1.json | Historical archive and evaluation coverage incomplete |
| 2026-12-05T13:41:15.688284+00:00 | 47526145729-1.json | Historical archive and evaluation coverage incomplete |
| 2026-12-05T13:11:39.516595+00:00 | 47523444243-1.json | Historical archive and evaluation coverage incomplete |
| 2026-12-05T13:04:27.211861+00:00 | 47522789960-1.json | Historical archive and evaluation coverage incomplete |
| 2026-12-05T12:49:22.780853+00:00 | 47521465528-1.json | Historical archive and evaluation coverage incomplete |
| 2026-12-05T11:04:48.732426+00:00 | 47512401754-1.json | Historical archive and evaluation coverage incomplete |
| 2026-12-05T10:42:32.529206+00:00 | 47510563188-1.json | Historical archive and evaluation coverage incomplete |
| 2026-12-05T10:23:30.909462+00:00 | 47508941038-1.json | Historical archive and evaluation coverage incomplete |
| 2026-12-05T09:58:51.834352+00:00 | 47506800201-1.json | Historical archive and evaluation coverage incomplete |
| 2026-12-05T09:50:06.459188+00:00 | 47506074490-1.json | Historical archive and evaluation coverage incomplete |
| 2026-12-05T02:07:28.496085+00:00 | 47465365370-1.json | Historical archive and evaluation coverage incomplete |
| 2026-12-05T01:54:11.890113+00:00 | 47464055187-1.json | Historical archive and evaluation coverage incomplete |
| 2026-12-05T01:26:19.576035+00:00 | 47461096157-1.json | Historical archive and evaluation coverage incomplete |
| 2026-12-04T23:50:51.048071+00:00 | 47449603788-1.json | Historical archive and evaluation coverage incomplete |
| 2026-12-04T23:48:25.177018+00:00 | 47449348966-1.json | Historical archive and evaluation coverage incomplete |
| 2026-12-04T23:46:30.939701+00:00 | 2026-12 | Archive result table missing |
| 2026-12-04T23:42:17.959005+00:00 | 47448535150-1.json | Historical archive and evaluation coverage incomplete |
| 2026-12-04T23:35:54.086449+00:00 | 47447474649-1.json | Historical archive and evaluation coverage incomplete |

