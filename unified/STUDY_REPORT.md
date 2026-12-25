# 事後の定量診断研究

研究専用。封印した昇格用レースを入力・学習・診断の全段階から除外。12月6日以降は発走前に固定した約20%の別標本のみ。事前封印の採点母数は約20%減るため、昇格標本の蓄積は遅くなります。仮想配分と昇格基準は変更しません。

入力コミット: `6a2f00b1290aaafd94c3c9457c09897e9aa843f0`
対象データSHA-256: `42b9e1b7dcf3e710c04638dc019a35334fdaeb0d5c3003a238f27a8f0385cf56`
候補取得・精算件数: 168 ／ 封印済み除外: 676
判定最低条件: 30R・8開催日／過去学習20R。

## 中央・地方ダートの相互学習（研究のみ）

相互学習と単独学習を同じダートレースで採点。試行方向は別々に集計し、本番昇格には利用しません。
- JRA: 対象 9R・相手側 148R・比較 0R／0開催日: 判定なし（標本不足）
- NAR: 対象 148R・相手側 9R・比較 0R／0開催日: 判定なし（標本不足）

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
候補適格148R・時系列採点91R／12開催日: log_loss 2.080923 [2.017205, 2.179051] / brier 0.844260 [0.825841, 0.868371]
較正: ece_top_label 0.127018 / reliability 0.024889 / resolution 0.071521 / uncertainty 0.903602 / binning_residual -0.012709
適格カードの欠損率: distance_missing 0.0% / form_distance_missing 10.9% / form_finish_missing 10.9% / form_missing 10.9% / frame_missing 0.0% / horse_id_missing 0.0% / horse_weight_diff_missing 2.4% / horse_weight_missing 0.9% / jockey_id_missing 0.0% / trainer_id_missing 0.0% / weight_carried_missing 0.0%

### 特徴群を外したとの差（除外−全特徴）
- frame_draw: log_loss -0.002076 [-0.004717, 0.000299] / brier -0.000451 [-0.001006, 0.000095]
- weight_body: log_loss 0.009872 [0.005004, 0.015780] / brier 0.002138 [0.000105, 0.004598]
- entity_history: log_loss 0.004217 [-0.029697, 0.034317] / brier 0.003001 [-0.004202, 0.010158]
- relative_form: log_loss 0.187142 [0.123770, 0.246442] / brier 0.042885 [0.027998, 0.055546]

### 発走前区分別

- venue/11: 適格17R・採点12R（5開催日）: 判定なし（標本不足）
- venue/18: 適格13R・採点13R（5開催日）: 判定なし（標本不足）
- venue/19: 適格11R・採点0R（0開催日）: 判定なし（標本不足）
- venue/20: 適格4R・採点4R（2開催日）: 判定なし（標本不足）
- venue/21: 適格10R・採点10R（5開催日）: 判定なし（標本不足）
- venue/22: 適格17R・採点9R（4開催日）: 判定なし（標本不足）
- venue/23: 適格11R・採点11R（4開催日）: 判定なし（標本不足）
- venue/24: 適格16R・採点10R（4開催日）: 判定なし（標本不足）
- venue/27: 適格17R・採点11R（6開催日）: 判定なし（標本不足）
- venue/31: 適格15R・採点5R（2開催日）: 判定なし（標本不足）
- venue/32: 適格17R・採点6R（3開催日）: 判定なし（標本不足）
- surface/dirt: 適格148R・採点91R（12開催日）: log_loss 2.080923 [2.017205, 2.179051] / brier 0.844260 [0.825841, 0.868371]
- distance_bucket/1200m帯: 適格113R・採点71R（12開催日）: log_loss 2.066634 [1.998993, 2.167106] / brier 0.842093 [0.821697, 0.866978]
- distance_bucket/1600m帯: 適格14R・採点6R（6開催日）: 判定なし（標本不足）
- distance_bucket/2000m帯: 適格3R・採点2R（2開催日）: 判定なし（標本不足）
- distance_bucket/2400m帯: 適格1R・採点0R（0開催日）: 判定なし（標本不足）
- distance_bucket/800m帯: 適格17R・採点12R（9開催日）: 判定なし（標本不足）
- grade/unclassified: 適格145R・採点90R（12開催日）: log_loss 2.074660 [2.017205, 2.162434] / brier 0.842971 [0.825841, 0.865117]
- grade/準重賞: 適格2R・採点1R（1開催日）: 判定なし（標本不足）
- grade/重賞: 適格1R・採点0R（0開催日）: 判定なし（標本不足）
- field_size/13+: 適格8R・採点3R（2開催日）: 判定なし（標本不足）
- field_size/2–8: 適格23R・採点18R（8開催日）: 判定なし（標本不足）
- field_size/9–12: 適格117R・採点70R（12開催日）: log_loss 2.150417 [2.047450, 2.329340] / brier 0.857169 [0.831304, 0.899207]

### 事前登録の競馬・AI仮説

- distance_course: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）
- temperature: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）
- draw_surface_distance: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）
- conditional_choice: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）
- rest_interval: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）
- stronger_shrinkage: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）

