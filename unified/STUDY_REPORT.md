# 事後の定量診断研究

研究専用。封印した昇格用レースを入力・学習・診断の全段階から除外。12月6日以降は発走前に固定した約20%の別標本のみ。事前封印の採点母数は約20%減るため、昇格標本の蓄積は遅くなります。仮想配分と昇格基準は変更しません。

入力コミット: `fb5fc8fafe35b53f8bbad7bdbf45f14c37120bd4`
対象データSHA-256: `0f9fdbb65b491c5453ab81c9501db0e0b6b9156fedd8c2e7f924714c463d5809`
候補取得・精算件数: 141 ／ 封印済み除外: 561
判定最低条件: 30R・8開催日／過去学習20R。

## 中央・地方ダートの相互学習（研究のみ）

相互学習と単独学習を同じダートレースで採点。試行方向は別々に集計し、本番昇格には利用しません。
- JRA: 対象 9R・相手側 121R・比較 0R／0開催日: 判定なし（標本不足）
- NAR: 対象 121R・相手側 9R・比較 0R／0開催日: 判定なし（標本不足）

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
候補適格121R・時系列採点64R／9開催日: log_loss 2.102248 [2.020291, 2.217087] / brier 0.849286 [0.826179, 0.876710]
較正: ece_top_label 0.127760 / reliability 0.031224 / resolution 0.072952 / uncertainty 0.901690 / binning_residual -0.010676
適格カードの欠損率: distance_missing 0.0% / form_distance_missing 12.2% / form_finish_missing 12.2% / form_missing 12.2% / frame_missing 0.0% / horse_id_missing 0.0% / horse_weight_diff_missing 1.5% / horse_weight_missing 0.8% / jockey_id_missing 0.0% / trainer_id_missing 0.0% / weight_carried_missing 0.0%

### 特徴群を外したとの差（除外−全特徴）
- frame_draw: log_loss -0.003081 [-0.005802, -0.000495] / brier -0.000701 [-0.001220, -0.000179]
- weight_body: log_loss 0.006254 [0.002499, 0.010273] / brier 0.000966 [-0.000493, 0.002625]
- entity_history: log_loss 0.008243 [-0.034987, 0.044290] / brier 0.004725 [-0.002335, 0.013009]
- relative_form: log_loss 0.157371 [0.099367, 0.209300] / brier 0.038681 [0.023925, 0.052715]

### 発走前区分別

- venue/11: 適格17R・採点12R（5開催日）: 判定なし（標本不足）
- venue/18: 適格3R・採点3R（2開催日）: 判定なし（標本不足）
- venue/19: 適格11R・採点0R（0開催日）: 判定なし（標本不足）
- venue/21: 適格10R・採点10R（5開催日）: 判定なし（標本不足）
- venue/22: 適格16R・採点8R（3開催日）: 判定なし（標本不足）
- venue/23: 適格11R・採点11R（4開催日）: 判定なし（標本不足）
- venue/24: 適格9R・採点3R（1開催日）: 判定なし（標本不足）
- venue/27: 適格12R・採点6R（4開催日）: 判定なし（標本不足）
- venue/31: 適格15R・採点5R（2開催日）: 判定なし（標本不足）
- venue/32: 適格17R・採点6R（3開催日）: 判定なし（標本不足）
- surface/dirt: 適格121R・採点64R（9開催日）: log_loss 2.102248 [2.020291, 2.217087] / brier 0.849286 [0.826179, 0.876710]
- distance_bucket/1200m帯: 適格93R・採点51R（9開催日）: log_loss 2.094329 [2.021845, 2.191917] / brier 0.848743 [0.828690, 0.871459]
- distance_bucket/1600m帯: 適格12R・採点4R（4開催日）: 判定なし（標本不足）
- distance_bucket/2000m帯: 適格2R・採点1R（1開催日）: 判定なし（標本不足）
- distance_bucket/2400m帯: 適格1R・採点0R（0開催日）: 判定なし（標本不足）
- distance_bucket/800m帯: 適格13R・採点8R（6開催日）: 判定なし（標本不足）
- grade/unclassified: 適格118R・採点63R（9開催日）: log_loss 2.093639 [2.020291, 2.197354] / brier 0.847523 [0.826179, 0.872851]
- grade/準重賞: 適格2R・採点1R（1開催日）: 判定なし（標本不足）
- grade/重賞: 適格1R・採点0R（0開催日）: 判定なし（標本不足）
- field_size/13+: 適格6R・採点1R（1開催日）: 判定なし（標本不足）
- field_size/2–8: 適格19R・採点14R（6開催日）: 判定なし（標本不足）
- field_size/9–12: 適格96R・採点49R（9開催日）: log_loss 2.185537 [2.056514, 2.380229] / brier 0.862165 [0.830184, 0.906798]

### 事前登録の競馬・AI仮説

- distance_course: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）
- temperature: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）
- draw_surface_distance: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）
- conditional_choice: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）
- rest_interval: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）
- stronger_shrinkage: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）

