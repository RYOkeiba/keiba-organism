# 事後の定量診断研究

研究専用。封印した昇格用レースを入力・学習・診断の全段階から除外。12月6日以降は発走前に固定した約20%の別標本のみ。事前封印の採点母数は約20%減るため、昇格標本の蓄積は遅くなります。仮想配分と昇格基準は変更しません。

入力コミット: `3a0423ff1aa8032b3994e802fcd1de60f7d0b359`
対象データSHA-256: `b908963ba6b89199c7a880c87c641978a6fd6e2925e5661e235f1631efd4388f`
候補取得・精算件数: 126 ／ 封印済み除外: 506
判定最低条件: 30R・8開催日／過去学習20R。

## 中央・地方ダートの相互学習（研究のみ）

相互学習と単独学習を同じダートレースで採点。試行方向は別々に集計し、本番昇格には利用しません。
- JRA: 対象 9R・相手側 106R・比較 0R／0開催日: 判定なし（標本不足）
- NAR: 対象 106R・相手側 9R・比較 0R／0開催日: 判定なし（標本不足）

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
候補適格106R・時系列採点49R／8開催日: log_loss 2.134651 [2.019647, 2.242056] / brier 0.861094 [0.838242, 0.882851]
較正: ece_top_label 0.076654 / reliability 0.020691 / resolution 0.050690 / uncertainty 0.899796 / binning_residual -0.008703
適格カードの欠損率: distance_missing 0.0% / form_distance_missing 14.0% / form_finish_missing 14.0% / form_missing 14.0% / frame_missing 0.0% / horse_id_missing 0.0% / horse_weight_diff_missing 1.7% / horse_weight_missing 0.9% / jockey_id_missing 0.0% / trainer_id_missing 0.0% / weight_carried_missing 0.0%

### 特徴群を外したとの差（除外−全特徴）
- frame_draw: log_loss -0.003707 [-0.006224, -0.000685] / brier -0.000834 [-0.001329, -0.000251]
- weight_body: log_loss 0.005337 [-0.000527, 0.011693] / brier 0.000669 [-0.000998, 0.002878]
- entity_history: log_loss 0.011300 [-0.038399, 0.060922] / brier 0.004046 [-0.006004, 0.012701]
- relative_form: log_loss 0.123558 [0.086487, 0.161767] / brier 0.028978 [0.019081, 0.040452]

### 発走前区分別

- venue/11: 適格15R・採点10R（5開催日）: 判定なし（標本不足）
- venue/18: 適格1R・採点1R（1開催日）: 判定なし（標本不足）
- venue/19: 適格11R・採点0R（0開催日）: 判定なし（標本不足）
- venue/21: 適格10R・採点10R（5開催日）: 判定なし（標本不足）
- venue/22: 適格13R・採点5R（2開催日）: 判定なし（標本不足）
- venue/23: 適格11R・採点11R（4開催日）: 判定なし（標本不足）
- venue/24: 適格6R・採点0R（0開催日）: 判定なし（標本不足）
- venue/27: 適格10R・採点4R（3開催日）: 判定なし（標本不足）
- venue/31: 適格15R・採点5R（2開催日）: 判定なし（標本不足）
- venue/32: 適格14R・採点3R（2開催日）: 判定なし（標本不足）
- surface/dirt: 適格106R・採点49R（8開催日）: log_loss 2.134651 [2.019647, 2.242056] / brier 0.861094 [0.838242, 0.882851]
- distance_bucket/1200m帯: 適格80R・採点38R（8開催日）: log_loss 2.143446 [2.010819, 2.248821] / brier 0.865595 [0.837853, 0.890910]
- distance_bucket/1600m帯: 適格11R・採点3R（3開催日）: 判定なし（標本不足）
- distance_bucket/2000m帯: 適格2R・採点1R（1開催日）: 判定なし（標本不足）
- distance_bucket/2400m帯: 適格1R・採点0R（0開催日）: 判定なし（標本不足）
- distance_bucket/800m帯: 適格12R・採点7R（6開催日）: 判定なし（標本不足）
- grade/unclassified: 適格103R・採点48R（8開催日）: log_loss 2.124026 [2.019647, 2.225559] / brier 0.859027 [0.838242, 0.879321]
- grade/準重賞: 適格2R・採点1R（1開催日）: 判定なし（標本不足）
- grade/重賞: 適格1R・採点0R（0開催日）: 判定なし（標本不足）
- field_size/13+: 適格6R・採点1R（1開催日）: 判定なし（標本不足）
- field_size/2–8: 適格19R・採点14R（6開催日）: 判定なし（標本不足）
- field_size/9–12: 適格81R・採点34R（8開催日）: log_loss 2.268980 [2.139460, 2.391154] / brier 0.884865 [0.855998, 0.910191]

### 事前登録の競馬・AI仮説

- distance_course: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）
- temperature: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）
- draw_surface_distance: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）
- conditional_choice: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）
- rest_interval: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）
- stronger_shrinkage: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）

