# 事後の定量診断研究

研究専用。封印した昇格用レースを入力・学習・診断の全段階から除外。12月6日以降は発走前に固定した約20%の別標本のみ。事前封印の採点母数は約20%減るため、昇格標本の蓄積は遅くなります。仮想配分と昇格基準は変更しません。

入力コミット: `824cd83449895a7a3cb5ff60ae95c5b467c18591`
対象データSHA-256: `b0caaa751c992ed82559904556d3d92e088d7cc3529811c9dfb3b49b1eecc580`
候補取得・精算件数: 133 ／ 封印済み除外: 518
判定最低条件: 30R・8開催日／過去学習20R。

## 中央・地方ダートの相互学習（研究のみ）

相互学習と単独学習を同じダートレースで採点。試行方向は別々に集計し、本番昇格には利用しません。
- JRA: 対象 9R・相手側 113R・比較 0R／0開催日: 判定なし（標本不足）
- NAR: 対象 113R・相手側 9R・比較 0R／0開催日: 判定なし（標本不足）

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
候補適格113R・時系列採点56R／8開催日: log_loss 2.119001 [2.018221, 2.222196] / brier 0.855642 [0.835526, 0.879560]
較正: ece_top_label 0.076665 / reliability 0.019832 / resolution 0.054135 / uncertainty 0.900885 / binning_residual -0.010940
適格カードの欠損率: distance_missing 0.0% / form_distance_missing 13.1% / form_finish_missing 13.1% / form_missing 13.1% / frame_missing 0.0% / horse_id_missing 0.0% / horse_weight_diff_missing 1.6% / horse_weight_missing 0.8% / jockey_id_missing 0.0% / trainer_id_missing 0.0% / weight_carried_missing 0.0%

### 特徴群を外したとの差（除外−全特徴）
- frame_draw: log_loss -0.003378 [-0.006224, -0.000779] / brier -0.000764 [-0.001329, -0.000257]
- weight_body: log_loss 0.006007 [0.001892, 0.011693] / brier 0.000588 [-0.000845, 0.002688]
- entity_history: log_loss 0.002297 [-0.040919, 0.043892] / brier 0.002258 [-0.006261, 0.009151]
- relative_form: log_loss 0.144653 [0.100087, 0.187158] / brier 0.034771 [0.022799, 0.045757]

### 発走前区分別

- venue/11: 適格17R・採点12R（5開催日）: 判定なし（標本不足）
- venue/18: 適格2R・採点2R（1開催日）: 判定なし（標本不足）
- venue/19: 適格11R・採点0R（0開催日）: 判定なし（標本不足）
- venue/21: 適格10R・採点10R（5開催日）: 判定なし（標本不足）
- venue/22: 適格13R・採点5R（2開催日）: 判定なし（標本不足）
- venue/23: 適格11R・採点11R（4開催日）: 判定なし（標本不足）
- venue/24: 適格8R・採点2R（1開催日）: 判定なし（標本不足）
- venue/27: 適格10R・採点4R（3開催日）: 判定なし（標本不足）
- venue/31: 適格15R・採点5R（2開催日）: 判定なし（標本不足）
- venue/32: 適格16R・採点5R（3開催日）: 判定なし（標本不足）
- surface/dirt: 適格113R・採点56R（8開催日）: log_loss 2.119001 [2.018221, 2.222196] / brier 0.855642 [0.835526, 0.879560]
- distance_bucket/1200m帯: 適格85R・採点43R（8開催日）: log_loss 2.114674 [2.010819, 2.210112] / brier 0.856920 [0.834577, 0.877301]
- distance_bucket/1600m帯: 適格12R・採点4R（4開催日）: 判定なし（標本不足）
- distance_bucket/2000m帯: 適格2R・採点1R（1開催日）: 判定なし（標本不足）
- distance_bucket/2400m帯: 適格1R・採点0R（0開催日）: 判定なし（標本不足）
- distance_bucket/800m帯: 適格13R・採点8R（6開催日）: 判定なし（標本不足）
- grade/unclassified: 適格110R・採点55R（8開催日）: log_loss 2.109444 [2.018221, 2.207554] / brier 0.853739 [0.835526, 0.875522]
- grade/準重賞: 適格2R・採点1R（1開催日）: 判定なし（標本不足）
- grade/重賞: 適格1R・採点0R（0開催日）: 判定なし（標本不足）
- field_size/13+: 適格6R・採点1R（1開催日）: 判定なし（標本不足）
- field_size/2–8: 適格19R・採点14R（6開催日）: 判定なし（標本不足）
- field_size/9–12: 適格88R・採点41R（8開催日）: log_loss 2.224671 [2.095114, 2.391154] / brier 0.873360 [0.842974, 0.910191]

### 事前登録の競馬・AI仮説

- distance_course: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）
- temperature: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）
- draw_surface_distance: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）
- conditional_choice: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）
- rest_interval: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）
- stronger_shrinkage: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）

