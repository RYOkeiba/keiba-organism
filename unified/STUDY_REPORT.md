# 事後の定量診断研究

研究専用。封印した昇格用レースを入力・学習・診断の全段階から除外。12月6日以降は発走前に固定した約20%の別標本のみ。事前封印の採点母数は約20%減るため、昇格標本の蓄積は遅くなります。仮想配分と昇格基準は変更しません。

入力コミット: `d08d8f074086bbd8d43e8af8be04833d19c3d140`
対象データSHA-256: `556afae7e923e21fe3e4bd4e878330915cde9a5556816d0e1b165fb57d28aa99`
候補取得・精算件数: 181 ／ 封印済み除外: 717
判定最低条件: 30R・8開催日／過去学習20R。

## 中央・地方ダートの相互学習（研究のみ）

相互学習と単独学習を同じダートレースで採点。試行方向は別々に集計し、本番昇格には利用しません。
- JRA: 対象 9R・相手側 161R・比較 0R／0開催日: 判定なし（標本不足）
- NAR: 対象 161R・相手側 9R・比較 0R／0開催日: 判定なし（標本不足）

## JRA
候補適格20R・時系列採点0R／0開催日: 判定なし（標本不足）
適格カードの欠損率: distance_missing 0.0% / form_distance_missing 58.2% / form_finish_missing 58.2% / form_missing 58.2% / frame_missing 0.0% / horse_id_missing 0.0% / horse_weight_diff_missing 3.3% / horse_weight_missing 0.0% / jockey_id_missing 0.7% / trainer_id_missing 0.0% / weight_carried_missing 0.0%

### 特徴群を外したとの差（除外−全特徴）
- frame_draw: 判定なし（標本不足）
- weight_body: 判定なし（標本不足）
- entity_history: 判定なし（標本不足）
- relative_form: 判定なし（標本不足）

### 発走前区分別

- venue/06: 適格7R・採点0R（0開催日）: 判定なし（標本不足）
- venue/07: 適格5R・採点0R（0開催日）: 判定なし（標本不足）
- venue/09: 適格8R・採点0R（0開催日）: 判定なし（標本不足）
- surface/dirt: 適格9R・採点0R（0開催日）: 判定なし（標本不足）
- surface/turf: 適格11R・採点0R（0開催日）: 判定なし（標本不足）
- distance_bucket/1200m帯: 適格5R・採点0R（0開催日）: 判定なし（標本不足）
- distance_bucket/1600m帯: 適格13R・採点0R（0開催日）: 判定なし（標本不足）
- distance_bucket/2000m帯: 適格1R・採点0R（0開催日）: 判定なし（標本不足）
- distance_bucket/3600m帯: 適格1R・採点0R（0開催日）: 判定なし（標本不足）
- grade/G2: 適格1R・採点0R（0開催日）: 判定なし（標本不足）
- grade/G3: 適格1R・採点0R（0開催日）: 判定なし（標本不足）
- grade/ungraded: 適格18R・採点0R（0開催日）: 判定なし（標本不足）
- field_size/13+: 適格13R・採点0R（0開催日）: 判定なし（標本不足）
- field_size/2–8: 適格2R・採点0R（0開催日）: 判定なし（標本不足）
- field_size/9–12: 適格5R・採点0R（0開催日）: 判定なし（標本不足）

### 事前登録の競馬・AI仮説

- distance_course: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）
- temperature: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）
- draw_surface_distance: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）
- conditional_choice: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）
- rest_interval: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）
- stronger_shrinkage: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）

## NAR
候補適格161R・時系列採点104R／14開催日: log_loss 2.092654 [2.027850, 2.178452] / brier 0.846874 [0.829710, 0.869428]
較正: ece_top_label 0.117517 / reliability 0.021146 / resolution 0.064569 / uncertainty 0.904324 / binning_residual -0.014027
適格カードの欠損率: distance_missing 0.0% / form_distance_missing 10.0% / form_finish_missing 10.0% / form_missing 10.0% / frame_missing 0.0% / horse_id_missing 0.0% / horse_weight_diff_missing 2.3% / horse_weight_missing 0.9% / jockey_id_missing 0.0% / trainer_id_missing 0.0% / weight_carried_missing 0.0%

### 特徴群を外したとの差（除外−全特徴）
- frame_draw: log_loss -0.001982 [-0.004167, -0.000135] / brier -0.000434 [-0.000874, -0.000008]
- weight_body: log_loss 0.008857 [0.002678, 0.014695] / brier 0.002052 [0.000041, 0.003974]
- entity_history: log_loss 0.001489 [-0.033347, 0.030005] / brier 0.001590 [-0.007674, 0.008628]
- relative_form: log_loss 0.188224 [0.135126, 0.234194] / brier 0.042513 [0.030311, 0.053318]

### 発走前区分別

- venue/11: 適格23R・採点18R（7開催日）: 判定なし（標本不足）
- venue/18: 適格13R・採点13R（5開催日）: 判定なし（標本不足）
- venue/19: 適格11R・採点0R（0開催日）: 判定なし（標本不足）
- venue/20: 適格5R・採点5R（2開催日）: 判定なし（標本不足）
- venue/21: 適格10R・採点10R（5開催日）: 判定なし（標本不足）
- venue/22: 適格17R・採点9R（4開催日）: 判定なし（標本不足）
- venue/23: 適格11R・採点11R（4開催日）: 判定なし（標本不足）
- venue/24: 適格16R・採点10R（4開催日）: 判定なし（標本不足）
- venue/27: 適格17R・採点11R（6開催日）: 判定なし（標本不足）
- venue/31: 適格18R・採点8R（3開催日）: 判定なし（標本不足）
- venue/32: 適格20R・採点9R（4開催日）: 判定なし（標本不足）
- surface/dirt: 適格161R・採点104R（14開催日）: log_loss 2.092654 [2.027850, 2.178452] / brier 0.846874 [0.829710, 0.869428]
- distance_bucket/1200m帯: 適格123R・採点81R（14開催日）: log_loss 2.066706 [2.003045, 2.153155] / brier 0.842559 [0.824295, 0.865263]
- distance_bucket/1600m帯: 適格15R・採点7R（6開催日）: 判定なし（標本不足）
- distance_bucket/2000m帯: 適格3R・採点2R（2開催日）: 判定なし（標本不足）
- distance_bucket/2400m帯: 適格1R・採点0R（0開催日）: 判定なし（標本不足）
- distance_bucket/800m帯: 適格19R・採点14R（10開催日）: 判定なし（標本不足）
- grade/unclassified: 適格157R・採点102R（14開催日）: log_loss 2.084811 [2.027123, 2.164939] / brier 0.845216 [0.829229, 0.866760]
- grade/準重賞: 適格2R・採点1R（1開催日）: 判定なし（標本不足）
- grade/重賞: 適格2R・採点1R（1開催日）: 判定なし（標本不足）
- field_size/13+: 適格9R・採点4R（2開催日）: 判定なし（標本不足）
- field_size/2–8: 適格24R・採点19R（9開催日）: 判定なし（標本不足）
- field_size/9–12: 適格128R・採点81R（14開催日）: log_loss 2.155168 [2.060545, 2.312246] / brier 0.859658 [0.835574, 0.895602]

### 事前登録の競馬・AI仮説

- distance_course: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）
- temperature: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）
- draw_surface_distance: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）
- conditional_choice: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）
- rest_interval: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）
- stronger_shrinkage: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）

