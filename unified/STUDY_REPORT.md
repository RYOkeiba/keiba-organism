# 事後の定量診断研究

研究専用。封印した昇格用レースを入力・学習・診断の全段階から除外。12月6日以降は発走前に固定した約20%の別標本のみ。事前封印の採点母数は約20%減るため、昇格標本の蓄積は遅くなります。仮想配分と昇格基準は変更しません。

入力コミット: `b0cdcfbcb0f34e54ba0ae2d41c9584dc41cae217`
対象データSHA-256: `02e921b1467f4257365d8f2f4f34b1fe4b0105a66382feb3bce0d589f39af31d`
候補取得・精算件数: 196 ／ 封印済み除外: 777
判定最低条件: 30R・8開催日／過去学習20R。

## 中央・地方ダートの相互学習（研究のみ）

相互学習と単独学習を同じダートレースで採点。試行方向は別々に集計し、本番昇格には利用しません。
- JRA: 対象 9R・相手側 176R・比較 0R／0開催日: 判定なし（標本不足）
- NAR: 対象 176R・相手側 9R・比較 0R／0開催日: 判定なし（標本不足）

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
候補適格176R・時系列採点119R／16開催日: log_loss 2.095935 [2.030340, 2.180541] / brier 0.850959 [0.831837, 0.877456]
較正: ece_top_label 0.105841 / reliability 0.013468 / resolution 0.050166 / uncertainty 0.903487 / binning_residual -0.015831
適格カードの欠損率: distance_missing 0.0% / form_distance_missing 9.2% / form_finish_missing 9.2% / form_missing 9.2% / frame_missing 0.0% / horse_id_missing 0.0% / horse_weight_diff_missing 2.2% / horse_weight_missing 0.9% / jockey_id_missing 0.0% / trainer_id_missing 0.0% / weight_carried_missing 0.0%

### 特徴群を外したとの差（除外−全特徴）
- frame_draw: log_loss -0.001717 [-0.003702, -0.000113] / brier -0.000372 [-0.000775, -0.000018]
- weight_body: log_loss 0.008302 [0.003267, 0.013675] / brier 0.001837 [-0.000006, 0.003726]
- entity_history: log_loss 0.001953 [-0.027057, 0.028412] / brier 0.001028 [-0.006663, 0.007634]
- relative_form: log_loss 0.173786 [0.110075, 0.224569] / brier 0.037614 [0.020080, 0.050712]

### 発走前区分別

- venue/11: 適格25R・採点20R（8開催日）: 判定なし（標本不足）
- venue/18: 適格13R・採点13R（5開催日）: 判定なし（標本不足）
- venue/19: 適格11R・採点0R（0開催日）: 判定なし（標本不足）
- venue/20: 適格8R・採点8R（4開催日）: 判定なし（標本不足）
- venue/21: 適格10R・採点10R（5開催日）: 判定なし（標本不足）
- venue/22: 適格19R・採点11R（5開催日）: 判定なし（標本不足）
- venue/23: 適格18R・採点18R（6開催日）: 判定なし（標本不足）
- venue/24: 適格16R・採点10R（4開催日）: 判定なし（標本不足）
- venue/27: 適格18R・採点12R（7開催日）: 判定なし（標本不足）
- venue/31: 適格18R・採点8R（3開催日）: 判定なし（標本不足）
- venue/32: 適格20R・採点9R（4開催日）: 判定なし（標本不足）
- surface/dirt: 適格176R・採点119R（16開催日）: log_loss 2.095935 [2.030340, 2.180541] / brier 0.850959 [0.831837, 0.877456]
- distance_bucket/1200m帯: 適格133R・採点91R（16開催日）: log_loss 2.065960 [2.001759, 2.152422] / brier 0.845957 [0.824379, 0.874460]
- distance_bucket/1600m帯: 適格18R・採点10R（8開催日）: 判定なし（標本不足）
- distance_bucket/2000m帯: 適格3R・採点2R（2開催日）: 判定なし（標本不足）
- distance_bucket/2400m帯: 適格1R・採点0R（0開催日）: 判定なし（標本不足）
- distance_bucket/800m帯: 適格21R・採点16R（11開催日）: 判定なし（標本不足）
- grade/unclassified: 適格171R・採点116R（16開催日）: log_loss 2.090386 [2.029151, 2.173754] / brier 0.849747 [0.830874, 0.877253]
- grade/準重賞: 適格3R・採点2R（2開催日）: 判定なし（標本不足）
- grade/重賞: 適格2R・採点1R（1開催日）: 判定なし（標本不足）
- field_size/13+: 適格10R・採点5R（3開催日）: 判定なし（標本不足）
- field_size/2–8: 適格29R・採点24R（11開催日）: 判定なし（標本不足）
- field_size/9–12: 適格137R・採点90R（16開催日）: log_loss 2.145666 [2.059786, 2.273540] / brier 0.859118 [0.837393, 0.888981]

### 事前登録の競馬・AI仮説

- distance_course: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）
- temperature: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）
- draw_surface_distance: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）
- conditional_choice: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）
- rest_interval: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）
- stronger_shrinkage: registered（評価 2026-12-06〜2027-01-17、再現 2027-01-18〜2027-02-28）

