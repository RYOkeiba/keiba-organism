# 事後の定量診断研究

研究専用。封印した昇格用レースを入力・学習・診断の全段階から除外。12月6日以降は発走前に固定した約20%の別標本のみ。事前封印の採点母数は約20%減るため、昇格標本の蓄積は遅くなります。仮想配分と昇格基準は変更しません。

入力コミット: `201a5d94b45952a268d2a2d591b4ba44f6a8c5d0`
対象データSHA-256: `1a00261398f70e11561d17477b09545bf6665a3ee67da2b600d9a87e9480e760`
候補取得・精算件数: 197 ／ 封印済み除外: 782
判定最低条件: 30R・8開催日／過去学習20R。

## 中央・地方ダートの相互学習（研究のみ）

相互学習と単独学習を同じダートレースで採点。試行方向は別々に集計し、本番昇格には利用しません。
- JRA: 対象 9R・相手側 177R・比較 0R／0開催日: 判定なし（標本不足）
- NAR: 対象 177R・相手側 9R・比較 0R／0開催日: 判定なし（標本不足）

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
候補適格177R・時系列採点120R／16開催日: log_loss 2.100946 [2.031909, 2.192212] / brier 0.851776 [0.831837, 0.879546]
較正: ece_top_label 0.103903 / reliability 0.013302 / resolution 0.049383 / uncertainty 0.903846 / binning_residual -0.015989
適格カードの欠損率: distance_missing 0.0% / form_distance_missing 9.2% / form_finish_missing 9.2% / form_missing 9.2% / frame_missing 0.0% / horse_id_missing 0.0% / horse_weight_diff_missing 2.2% / horse_weight_missing 0.9% / jockey_id_missing 0.0% / trainer_id_missing 0.0% / weight_carried_missing 0.0%

### 特徴群を外したとの差（除外−全特徴）
- frame_draw: log_loss -0.001732 [-0.003702, -0.000168] / brier -0.000373 [-0.000775, -0.000026]
- weight_body: log_loss 0.009842 [0.005427, 0.014375] / brier 0.002025 [0.000279, 0.003730]
- entity_history: log_loss 0.001372 [-0.028462, 0.027549] / brier 0.000938 [-0.006747, 0.007634]
- relative_form: log_loss 0.172095 [0.107268, 0.224569] / brier 0.037156 [0.019197, 0.050712]

### 発走前区分別

- venue/11: 適格25R・採点20R（8開催日）: 判定なし（標本不足）
- venue/18: 適格13R・採点13R（5開催日）: 判定なし（標本不足）
- venue/19: 適格11R・採点0R（0開催日）: 判定なし（標本不足）
- venue/20: 適格9R・採点9R（4開催日）: 判定なし（標本不足）
- venue/21: 適格10R・採点10R（5開催日）: 判定なし（標本不足）
- venue/22: 適格19R・採点11R（5開催日）: 判定なし（標本不足）
- venue/23: 適格18R・採点18R（6開催日）: 判定なし（標本不足）
- venue/24: 適格16R・採点10R（4開催日）: 判定なし（標本不足）
- venue/27: 適格18R・採点12R（7開催日）: 判定なし（標本不足）
- venue/31: 適格18R・採点8R（3開催日）: 判定なし（標本不足）
- venue/32: 適格20R・採点9R（4開催日）: 判定なし（標本不足）
- surface/dirt: 適格177R・採点120R（16開催日）: log_loss 2.100946 [2.031909, 2.192212] / brier 0.851776 [0.831837, 0.879546]
- distance_bucket/1200m帯: 適格133R・採点91R（16開催日）: log_loss 2.065960 [2.001759, 2.152422] / brier 0.845957 [0.824379, 0.874460]
- distance_bucket/1600m帯: 適格18R・採点10R（8開催日）: 判定なし（標本不足）
- distance_bucket/2000m帯: 適格4R・採点3R（3開催日）: 判定なし（標本不足）
- distance_bucket/2400m帯: 適格1R・採点0R（0開催日）: 判定なし（標本不足）
- distance_bucket/800m帯: 適格21R・採点16R（11開催日）: 判定なし（標本不足）
- grade/G1: 適格1R・採点1R（1開催日）: 判定なし（標本不足）
- grade/unclassified: 適格171R・採点116R（16開催日）: log_loss 2.090386 [2.029151, 2.173754] / brier 0.849747 [0.830874, 0.877253]
- grade/準重賞: 適格3R・採点2R（2開催日）: 判定なし（標本不足）
- grade/重賞: 適格2R・採点1R（1開催日）: 判定なし（標本不足）
- field_size/13+: 適格11R・採点6R（3開催日）: 判定なし（標本不足）
- field_size/2–8: 適格29R・採点24R（11開催日）: 判定なし（標本不足）
- field_size/9–12: 適格137R・採点90R（16開催日）: log_loss 2.145666 [2.059786, 2.273540] / brier 0.859118 [0.837393, 0.888981]

### 事前登録の競馬・AI仮説

- distance_course: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）
- temperature: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）
- draw_surface_distance: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）
- conditional_choice: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）
- rest_interval: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）
- stronger_shrinkage: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）

