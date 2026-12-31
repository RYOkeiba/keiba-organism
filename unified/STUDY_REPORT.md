# 事後の定量診断研究

研究専用。封印した昇格用レースを入力・学習・診断の全段階から除外。12月6日以降は発走前に固定した約20%の別標本のみ。事前封印の採点母数は約20%減るため、昇格標本の蓄積は遅くなります。仮想配分と昇格基準は変更しません。

入力コミット: `0d08f6095f3e06ff9ac4c502a09af32caef4225a`
対象データSHA-256: `ece690d4470988b868449dfd1e9e10e429a2d4e2642433a2c4eedbfa312ede0b`
候補取得・精算件数: 218 ／ 封印済み除外: 845
判定最低条件: 30R・8開催日／過去学習20R。

## 中央・地方ダートの相互学習（研究のみ）

相互学習と単独学習を同じダートレースで採点。試行方向は別々に集計し、本番昇格には利用しません。
- JRA: 対象 9R・相手側 198R・比較 0R／0開催日: 判定なし（標本不足）
- NAR: 対象 198R・相手側 9R・比較 0R／0開催日: 判定なし（標本不足）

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
候補適格198R・時系列採点141R／18開催日: log_loss 2.103066 [2.041053, 2.186840] / brier 0.852868 [0.834444, 0.875476]
較正: ece_top_label 0.097994 / reliability 0.011260 / resolution 0.047816 / uncertainty 0.904601 / binning_residual -0.015176
適格カードの欠損率: distance_missing 0.0% / form_distance_missing 8.4% / form_finish_missing 8.4% / form_missing 8.4% / frame_missing 0.0% / horse_id_missing 0.0% / horse_weight_diff_missing 2.3% / horse_weight_missing 0.9% / jockey_id_missing 0.0% / trainer_id_missing 0.0% / weight_carried_missing 0.0%

### 特徴群を外したとの差（除外−全特徴）
- frame_draw: log_loss -0.001479 [-0.003626, -0.000046] / brier -0.000311 [-0.000759, 0.000007]
- weight_body: log_loss 0.006134 [-0.001314, 0.012466] / brier 0.001106 [-0.001203, 0.003289]
- entity_history: log_loss -0.005751 [-0.035726, 0.021345] / brier -0.000411 [-0.007651, 0.005888]
- relative_form: log_loss 0.187780 [0.133534, 0.226842] / brier 0.039494 [0.026925, 0.050079]

### 発走前区分別

- venue/11: 適格28R・採点23R（9開催日）: 判定なし（標本不足）
- venue/18: 適格13R・採点13R（5開催日）: 判定なし（標本不足）
- venue/19: 適格11R・採点0R（0開催日）: 判定なし（標本不足）
- venue/20: 適格13R・採点13R（5開催日）: 判定なし（標本不足）
- venue/21: 適格10R・採点10R（5開催日）: 判定なし（標本不足）
- venue/22: 適格19R・採点11R（5開催日）: 判定なし（標本不足）
- venue/23: 適格19R・採点19R（7開催日）: 判定なし（標本不足）
- venue/24: 適格16R・採点10R（4開催日）: 判定なし（標本不足）
- venue/27: 適格25R・採点19R（9開催日）: 判定なし（標本不足）
- venue/31: 適格24R・採点14R（5開催日）: 判定なし（標本不足）
- venue/32: 適格20R・採点9R（4開催日）: 判定なし（標本不足）
- surface/dirt: 適格198R・採点141R（18開催日）: log_loss 2.103066 [2.041053, 2.186840] / brier 0.852868 [0.834444, 0.875476]
- distance_bucket/1200m帯: 適格148R・採点106R（18開催日）: log_loss 2.074592 [2.012437, 2.159736] / brier 0.848432 [0.827902, 0.874245]
- distance_bucket/1600m帯: 適格22R・採点14R（9開催日）: 判定なし（標本不足）
- distance_bucket/2000m帯: 適格4R・採点3R（3開催日）: 判定なし（標本不足）
- distance_bucket/2400m帯: 適格1R・採点0R（0開催日）: 判定なし（標本不足）
- distance_bucket/800m帯: 適格23R・採点18R（13開催日）: 判定なし（標本不足）
- grade/G1: 適格1R・採点1R（1開催日）: 判定なし（標本不足）
- grade/G2: 適格1R・採点1R（1開催日）: 判定なし（標本不足）
- grade/unclassified: 適格191R・採点136R（18開催日）: log_loss 2.096530 [2.037846, 2.177148] / brier 0.851043 [0.833964, 0.873570]
- grade/準重賞: 適格3R・採点2R（2開催日）: 判定なし（標本不足）
- grade/重賞: 適格2R・採点1R（1開催日）: 判定なし（標本不足）
- field_size/13+: 適格13R・採点8R（4開催日）: 判定なし（標本不足）
- field_size/2–8: 適格30R・採点25R（12開催日）: 判定なし（標本不足）
- field_size/9–12: 適格155R・採点108R（18開催日）: log_loss 2.134602 [2.052418, 2.256518] / brier 0.857510 [0.837534, 0.885567]

### 事前登録の競馬・AI仮説

- distance_course: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）
- temperature: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）
- draw_surface_distance: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）
- conditional_choice: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）
- rest_interval: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）
- stronger_shrinkage: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）

