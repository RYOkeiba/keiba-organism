# 事後の定量診断研究

研究専用。封印した昇格用レースを入力・学習・診断の全段階から除外。12月6日以降は発走前に固定した約20%の別標本のみ。事前封印の採点母数は約20%減るため、昇格標本の蓄積は遅くなります。仮想配分と昇格基準は変更しません。

入力コミット: `c3f64dbf02524b60a37fe80144da20d2db9658d7`
対象データSHA-256: `8f0a3f8369d788a470011c506201b258eeee8e4f148d9e80f4b67f9fab9bfac9`
候補取得・精算件数: 213 ／ 封印済み除外: 829
判定最低条件: 30R・8開催日／過去学習20R。

## 中央・地方ダートの相互学習（研究のみ）

相互学習と単独学習を同じダートレースで採点。試行方向は別々に集計し、本番昇格には利用しません。
- JRA: 対象 9R・相手側 193R・比較 0R／0開催日: 判定なし（標本不足）
- NAR: 対象 193R・相手側 9R・比較 0R／0開催日: 判定なし（標本不足）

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
候補適格193R・時系列採点136R／18開催日: log_loss 2.099102 [2.040099, 2.184917] / brier 0.851176 [0.833865, 0.873389]
較正: ece_top_label 0.101873 / reliability 0.013711 / resolution 0.052030 / uncertainty 0.904895 / binning_residual -0.015401
適格カードの欠損率: distance_missing 0.0% / form_distance_missing 8.6% / form_finish_missing 8.6% / form_missing 8.6% / frame_missing 0.0% / horse_id_missing 0.0% / horse_weight_diff_missing 2.3% / horse_weight_missing 0.8% / jockey_id_missing 0.0% / trainer_id_missing 0.0% / weight_carried_missing 0.0%

### 特徴群を外したとの差（除外−全特徴）
- frame_draw: log_loss -0.001509 [-0.003684, -0.000024] / brier -0.000318 [-0.000785, 0.000012]
- weight_body: log_loss 0.006482 [-0.001021, 0.012513] / brier 0.001305 [-0.000780, 0.003368]
- entity_history: log_loss -0.002875 [-0.030996, 0.021539] / brier 0.000467 [-0.005929, 0.006085]
- relative_form: log_loss 0.189882 [0.133534, 0.232100] / brier 0.040129 [0.027022, 0.051072]

### 発走前区分別

- venue/11: 適格28R・採点23R（9開催日）: 判定なし（標本不足）
- venue/18: 適格13R・採点13R（5開催日）: 判定なし（標本不足）
- venue/19: 適格11R・採点0R（0開催日）: 判定なし（標本不足）
- venue/20: 適格13R・採点13R（5開催日）: 判定なし（標本不足）
- venue/21: 適格10R・採点10R（5開催日）: 判定なし（標本不足）
- venue/22: 適格19R・採点11R（5開催日）: 判定なし（標本不足）
- venue/23: 適格19R・採点19R（7開催日）: 判定なし（標本不足）
- venue/24: 適格16R・採点10R（4開催日）: 判定なし（標本不足）
- venue/27: 適格23R・採点17R（9開催日）: 判定なし（標本不足）
- venue/31: 適格21R・採点11R（4開催日）: 判定なし（標本不足）
- venue/32: 適格20R・採点9R（4開催日）: 判定なし（標本不足）
- surface/dirt: 適格193R・採点136R（18開催日）: log_loss 2.099102 [2.040099, 2.184917] / brier 0.851176 [0.833865, 0.873389]
- distance_bucket/1200m帯: 適格145R・採点103R（17開催日）: log_loss 2.073557 [2.011041, 2.147534] / brier 0.847702 [0.828457, 0.870660]
- distance_bucket/1600m帯: 適格20R・採点12R（8開催日）: 判定なし（標本不足）
- distance_bucket/2000m帯: 適格4R・採点3R（3開催日）: 判定なし（標本不足）
- distance_bucket/2400m帯: 適格1R・採点0R（0開催日）: 判定なし（標本不足）
- distance_bucket/800m帯: 適格23R・採点18R（13開催日）: 判定なし（標本不足）
- grade/G1: 適格1R・採点1R（1開催日）: 判定なし（標本不足）
- grade/G2: 適格1R・採点1R（1開催日）: 判定なし（標本不足）
- grade/unclassified: 適格186R・採点131R（18開催日）: log_loss 2.092166 [2.037846, 2.172631] / brier 0.849216 [0.833590, 0.870702]
- grade/準重賞: 適格3R・採点2R（2開催日）: 判定なし（標本不足）
- grade/重賞: 適格2R・採点1R（1開催日）: 判定なし（標本不足）
- field_size/13+: 適格13R・採点8R（4開催日）: 判定なし（標本不足）
- field_size/2–8: 適格30R・採点25R（12開催日）: 判定なし（標本不足）
- field_size/9–12: 適格150R・採点103R（18開催日）: log_loss 2.130899 [2.048839, 2.261705] / brier 0.855501 [0.836410, 0.883592]

### 事前登録の競馬・AI仮説

- distance_course: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）
- temperature: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）
- draw_surface_distance: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）
- conditional_choice: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）
- rest_interval: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）
- stronger_shrinkage: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）

