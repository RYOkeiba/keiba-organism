# 独立研究モニター

更新 UTC: 2026-12-04T23:42:18.258088+00:00

終了済みレースの統計研究。発走前の公開証跡は未確認。未計測はゼロと区別する。

## 観測指標

| 指標 | 値 |
| --- | --- |
| 世代 | 2 |
| レース件数 | 492 |
| 予測件数 | 517 |
| 評価件数 | 517 |
| 平均 LogLoss | 2.691822 (n=492) |
| 平均 Brier Score | 0.929960 (n=492) |
| 台帳イベント | 39 |
| 共通ID件数 | 492 |
| 検証済み整合ID | 492 |
| 適格評価件数 | 492 |
| 孤立ID件数 | 25 |
| 未予測レース | 0 |
| ID整合性 | 不整合 |
| 現世代適格評価件数 | 71 |
| 現世代平均LogLoss | 2.680570 (n=71) |
| 現世代平均Brier Score | 0.930072 (n=71) |
| 停滞状態 | insufficient_valid_evaluation_cycles |
| 停滞判定対象サイクル | 0 |
| 評価推移記録数 | 1 |
| 候補実験件数 | 0 |
| ロールバック完了件数 | 0 |

## ID整合性詳細

| 項目 | 件数 | ID |
| --- | --- | --- |
| 取得のみ・予測なし | 0 |  |
| 取得なし・予測あり | 25 | 202203010311, 202205020211, 202205020811, 202205021011, 202206020311, 202206020411, 202206020511, 202206020711, 202206020811, 202206030311, 202206030511, 202206030811, 202207020211, 202207020311, 202207030511, 202207030711, 202209010711, 202209011011, 202209011211, 202209020411, 202209020511, 202209020611, 202209020711, 202209020811, 202209021011 |
| 取得なし・評価あり | 25 | 202203010311, 202205020211, 202205020811, 202205021011, 202206020311, 202206020411, 202206020511, 202206020711, 202206020811, 202206030311, 202206030511, 202206030811, 202207020211, 202207020311, 202207030511, 202207030711, 202209010711, 202209011011, 202209011211, 202209020411, 202209020511, 202209020611, 202209020711, 202209020811, 202209021011 |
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
| stagnant | False |
| reason | insufficient_valid_evaluation_cycles |
| generation | 未計測 |
| observed_cycles | 0 |
| total_valid_cycles | 0 |
| excluded_cycles | 0 |
| required_cycles | 3 |
| log_loss_gain | 未計測 |
| brier_gain | 未計測 |

## ロールバック履歴

| UTC | 状態 | 理由 | 復元前世代 | 復元先世代 |
| --- | --- | --- | --- | --- |
| 記録なし |  |  |  |  |

## 集計除外ID

| 区分 | ID |
| --- | --- |
| 孤立ID | 202203010311, 202205020211, 202205020811, 202205021011, 202206020311, 202206020411, 202206020511, 202206020711, 202206020811, 202206030311, 202206030511, 202206030811, 202207020211, 202207020311, 202207030511, 202207030711, 202209010711, 202209011011, 202209011211, 202209020411, 202209020511, 202209020611, 202209020711, 202209020811, 202209021011 |
| 評価対象外 | 202203010311, 202205020211, 202205020811, 202205021011, 202206020311, 202206020411, 202206020511, 202206020711, 202206020811, 202206030311, 202206030511, 202206030811, 202207020211, 202207020311, 202207030511, 202207030711, 202209010711, 202209011011, 202209011211, 202209020411, 202209020511, 202209020611, 202209020711, 202209020811, 202209021011 |

## 直近の障害記録

| UTC | 記録元 | 内容 |
| --- | --- | --- |
| 2026-12-04T23:42:17.959005+00:00 | 47448535150-1.json | Historical archive and evaluation coverage incomplete |
| 2026-12-04T23:35:54.086449+00:00 | 47447474649-1.json | Historical archive and evaluation coverage incomplete |
| 2026-12-04T23:33:25.368421+00:00 | 47447379438-1.json | Historical archive and evaluation coverage incomplete |
| 2026-12-04T23:28:31.455290+00:00 | 47446511729-1.json | Historical archive and evaluation coverage incomplete |
| 2026-12-04T23:26:00.430905+00:00 | 47446398269-1.json | Historical archive and evaluation coverage incomplete |
| 2026-12-04T18:24:50.164901+00:00 | 47397395388-1.json | Historical archive and evaluation coverage incomplete |
| 2026-12-04T18:24:49.585606+00:00 | https://db.netkeiba.com | Source denied access |
| 2026-12-04T12:34:25.092616+00:00 | 47334790707-1.json | Historical archive and evaluation coverage incomplete |
| 2026-12-04T12:32:07.923283+00:00 | 47334593870-1.json | Historical archive and evaluation coverage incomplete |
| 2026-12-04T12:29:46.487804+00:00 | 47334415987-1.json | Historical archive and evaluation coverage incomplete |
| 2026-12-04T12:26:43.420760+00:00 | 47333585297-1.json | Historical archive and evaluation coverage incomplete |
| 2026-12-04T12:24:16.531614+00:00 | 47333531035-1.json | Historical archive and evaluation coverage incomplete |
| 2026-12-04T12:21:50.584198+00:00 | 47333199340-1.json | Historical archive and evaluation coverage incomplete |
| 2026-12-04T12:19:20.480423+00:00 | 47332798148-1.json | Historical archive and evaluation coverage incomplete |
| 2026-12-04T12:10:30.777349+00:00 | 47331434904-1.json | Historical archive and evaluation coverage incomplete |
| 2026-12-04T12:03:27.063033+00:00 | 47330369113-1.json | Historical archive and evaluation coverage incomplete |
| 2026-12-04T11:58:13.327002+00:00 | 47329445286-1.json | Historical archive and evaluation coverage incomplete |
| 2026-12-04T11:55:57.383332+00:00 | 47329267128-1.json | Historical archive and evaluation coverage incomplete |
| 2026-12-04T11:48:38.969177+00:00 | 47327906065-1.json | Historical archive and evaluation coverage incomplete |
| 2026-12-04T11:46:20.798770+00:00 | 47327848073-1.json | Historical archive and evaluation coverage incomplete |

