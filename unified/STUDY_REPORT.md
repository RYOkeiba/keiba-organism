# 事後の定量診断研究

研究専用。封印した昇格用レースを入力・学習・診断の全段階から除外。12月6日以降は発走前に固定した約20%の別標本のみ。事前封印の採点母数は約20%減るため、昇格標本の蓄積は遅くなります。仮想配分と昇格基準は変更しません。

入力コミット: `d9b91bfce40eb29e1f5b8c0aa007493bed2acd1c`
対象データSHA-256: `254e9297ce768f15417a8a0661298d92c85ea32a2185d4b68af0291f4af0ce98`
候補取得・精算件数: 185 ／ 封印済み除外: 740
判定最低条件: 30R・8開催日／過去学習20R。

## 中央・地方ダートの相互学習（研究のみ）

相互学習と単独学習を同じダートレースで採点。試行方向は別々に集計し、本番昇格には利用しません。
- JRA: 対象 9R・相手側 165R・比較 0R／0開催日: 判定なし（標本不足）
- NAR: 対象 165R・相手側 9R・比較 0R／0開催日: 判定なし（標本不足）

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
候補適格165R・時系列採点108R／15開催日: log_loss 2.081711 [2.026032, 2.163035] / brier 0.844293 [0.827938, 0.865746]
較正: ece_top_label 0.115099 / reliability 0.020354 / resolution 0.065337 / uncertainty 0.904085 / binning_residual -0.014809
適格カードの欠損率: distance_missing 0.0% / form_distance_missing 9.7% / form_finish_missing 9.7% / form_missing 9.7% / frame_missing 0.0% / horse_id_missing 0.0% / horse_weight_diff_missing 2.2% / horse_weight_missing 0.9% / jockey_id_missing 0.0% / trainer_id_missing 0.0% / weight_carried_missing 0.0%

### 特徴群を外したとの差（除外−全特徴）
- frame_draw: log_loss -0.001906 [-0.004126, -0.000020] / brier -0.000416 [-0.000876, 0.000005]
- weight_body: log_loss 0.009133 [0.004051, 0.014470] / brier 0.002144 [0.000156, 0.004025]
- entity_history: log_loss 0.004698 [-0.022544, 0.028628] / brier 0.002435 [-0.004017, 0.008793]
- relative_form: log_loss 0.187243 [0.124490, 0.237055] / brier 0.042222 [0.027879, 0.053005]

### 発走前区分別

- venue/11: 適格23R・採点18R（7開催日）: 判定なし（標本不足）
- venue/18: 適格13R・採点13R（5開催日）: 判定なし（標本不足）
- venue/19: 適格11R・採点0R（0開催日）: 判定なし（標本不足）
- venue/20: 適格5R・採点5R（2開催日）: 判定なし（標本不足）
- venue/21: 適格10R・採点10R（5開催日）: 判定なし（標本不足）
- venue/22: 適格19R・採点11R（5開催日）: 判定なし（標本不足）
- venue/23: 適格13R・採点13R（5開催日）: 判定なし（標本不足）
- venue/24: 適格16R・採点10R（4開催日）: 判定なし（標本不足）
- venue/27: 適格17R・採点11R（6開催日）: 判定なし（標本不足）
- venue/31: 適格18R・採点8R（3開催日）: 判定なし（標本不足）
- venue/32: 適格20R・採点9R（4開催日）: 判定なし（標本不足）
- surface/dirt: 適格165R・採点108R（15開催日）: log_loss 2.081711 [2.026032, 2.163035] / brier 0.844293 [0.827938, 0.865746]
- distance_bucket/1200m帯: 適格127R・採点85R（15開催日）: log_loss 2.054023 [1.996039, 2.143730] / brier 0.839481 [0.821636, 0.861371]
- distance_bucket/1600m帯: 適格15R・採点7R（6開催日）: 判定なし（標本不足）
- distance_bucket/2000m帯: 適格3R・採点2R（2開催日）: 判定なし（標本不足）
- distance_bucket/2400m帯: 適格1R・採点0R（0開催日）: 判定なし（標本不足）
- distance_bucket/800m帯: 適格19R・採点14R（10開催日）: 判定なし（標本不足）
- grade/unclassified: 適格161R・採点106R（15開催日）: log_loss 2.073958 [2.022784, 2.148008] / brier 0.842648 [0.827664, 0.862695]
- grade/準重賞: 適格2R・採点1R（1開催日）: 判定なし（標本不足）
- grade/重賞: 適格2R・採点1R（1開催日）: 判定なし（標本不足）
- field_size/13+: 適格9R・採点4R（2開催日）: 判定なし（標本不足）
- field_size/2–8: 適格25R・採点20R（10開催日）: 判定なし（標本不足）
- field_size/9–12: 適格131R・採点84R（15開催日）: log_loss 2.149329 [2.060693, 2.295061] / brier 0.858987 [0.836435, 0.891477]

### 事前登録の競馬・AI仮説

- distance_course: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）
- temperature: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）
- draw_surface_distance: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）
- conditional_choice: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）
- rest_interval: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）
- stronger_shrinkage: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）

