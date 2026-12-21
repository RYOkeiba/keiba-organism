# 事後の定量診断研究

研究専用。封印した昇格用レースを入力・学習・診断の全段階から除外。12月6日以降は発走前に固定した約20%の別標本のみ。事前封印の採点母数は約20%減るため、昇格標本の蓄積は遅くなります。仮想配分と昇格基準は変更しません。

入力コミット: `b9591365edd88616d40ea9679dd8030199dd2575`
対象データSHA-256: `355140f22a05450e7d79de8953b65fe9db3d0e5c56423d1a805655d90db2f469`
候補取得・精算件数: 135 ／ 封印済み除外: 522
判定最低条件: 30R・8開催日／過去学習20R。

## 中央・地方ダートの相互学習（研究のみ）

相互学習と単独学習を同じダートレースで採点。試行方向は別々に集計し、本番昇格には利用しません。
- JRA: 対象 9R・相手側 115R・比較 0R／0開催日: 判定なし（標本不足）
- NAR: 対象 115R・相手側 9R・比較 0R／0開催日: 判定なし（標本不足）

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
候補適格115R・時系列採点58R／8開催日: log_loss 2.119018 [2.022116, 2.222196] / brier 0.857062 [0.837884, 0.880091]
較正: ece_top_label 0.095352 / reliability 0.021352 / resolution 0.055408 / uncertainty 0.901024 / binning_residual -0.009906
適格カードの欠損率: distance_missing 0.0% / form_distance_missing 12.9% / form_finish_missing 12.9% / form_missing 12.9% / frame_missing 0.0% / horse_id_missing 0.0% / horse_weight_diff_missing 1.6% / horse_weight_missing 0.8% / jockey_id_missing 0.0% / trainer_id_missing 0.0% / weight_carried_missing 0.0%

### 特徴群を外したとの差（除外−全特徴）
- frame_draw: log_loss -0.003273 [-0.006224, -0.000750] / brier -0.000736 [-0.001329, -0.000237]
- weight_body: log_loss 0.006401 [0.001892, 0.011693] / brier 0.000625 [-0.000771, 0.002654]
- entity_history: log_loss -0.001261 [-0.043714, 0.038613] / brier 0.000109 [-0.008159, 0.007213]
- relative_form: log_loss 0.148332 [0.100087, 0.191991] / brier 0.034662 [0.022799, 0.044744]

### 発走前区分別

- venue/11: 適格17R・採点12R（5開催日）: 判定なし（標本不足）
- venue/18: 適格2R・採点2R（1開催日）: 判定なし（標本不足）
- venue/19: 適格11R・採点0R（0開催日）: 判定なし（標本不足）
- venue/21: 適格10R・採点10R（5開催日）: 判定なし（標本不足）
- venue/22: 適格13R・採点5R（2開催日）: 判定なし（標本不足）
- venue/23: 適格11R・採点11R（4開催日）: 判定なし（標本不足）
- venue/24: 適格9R・採点3R（1開催日）: 判定なし（標本不足）
- venue/27: 適格10R・採点4R（3開催日）: 判定なし（標本不足）
- venue/31: 適格15R・採点5R（2開催日）: 判定なし（標本不足）
- venue/32: 適格17R・採点6R（3開催日）: 判定なし（標本不足）
- surface/dirt: 適格115R・採点58R（8開催日）: log_loss 2.119018 [2.022116, 2.222196] / brier 0.857062 [0.837884, 0.880091]
- distance_bucket/1200m帯: 適格87R・採点45R（8開催日）: log_loss 2.114888 [2.010819, 2.206256] / brier 0.858694 [0.837542, 0.878133]
- distance_bucket/1600m帯: 適格12R・採点4R（4開催日）: 判定なし（標本不足）
- distance_bucket/2000m帯: 適格2R・採点1R（1開催日）: 判定なし（標本不足）
- distance_bucket/2400m帯: 適格1R・採点0R（0開催日）: 判定なし（標本不足）
- distance_bucket/800m帯: 適格13R・採点8R（6開催日）: 判定なし（標本不足）
- grade/unclassified: 適格112R・採点57R（8開催日）: log_loss 2.109797 [2.022116, 2.204758] / brier 0.855251 [0.837884, 0.876209]
- grade/準重賞: 適格2R・採点1R（1開催日）: 判定なし（標本不足）
- grade/重賞: 適格1R・採点0R（0開催日）: 判定なし（標本不足）
- field_size/13+: 適格6R・採点1R（1開催日）: 判定なし（標本不足）
- field_size/2–8: 適格19R・採点14R（6開催日）: 判定なし（標本不足）
- field_size/9–12: 適格90R・採点43R（8開催日）: log_loss 2.219779 [2.097520, 2.391154] / brier 0.874452 [0.847810, 0.910191]

### 事前登録の競馬・AI仮説

- distance_course: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）
- temperature: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）
- draw_surface_distance: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）
- conditional_choice: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）
- rest_interval: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）
- stronger_shrinkage: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）

