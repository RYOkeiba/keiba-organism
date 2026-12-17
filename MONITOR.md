# 独立研究モニター

更新 UTC: 2026-12-17T14:41:23.080546+00:00

終了済みレースの統計研究。発走前の公開証跡は未確認。未計測はゼロと区別する。

## 観測指標

| 指標 | 値 |
| --- | --- |
| 孤立の原因区分：レース原本なし（予測／評価） | 0／0 |
| シャドー独立比較（昇格なし） | f85f14493b172422866af3aa40d8d24f49abafee5ee865ea551c36b1fac4279f: n=0, ΔLogLoss=未計測, ΔBrier=未計測 (waiting_for_verified_prestart) |
| 世代 | 2 |
| レース件数 | 639 |
| 予測件数 | 639 |
| 評価件数 | 639 |
| 平均 LogLoss | 2.691510 (n=639) |
| 平均 Brier Score | 0.930057 (n=639) |
| 台帳イベント | 107 |
| 共通ID件数 | 639 |
| 検証済み整合ID | 639 |
| 適格評価件数 | 639 |
| 孤立ID件数 | 0 |
| 未予測レース | 0 |
| ID整合性 | 一致 |
| 現世代適格評価件数 | 193 |
| 現世代平均LogLoss | 2.684722 (n=193) |
| 現世代平均Brier Score | 0.930011 (n=193) |
| 停滞状態 | metric_plateau |
| 停滞判定対象サイクル | 6 |
| 評価推移記録数 | 69 |
| 候補実験件数 | 1 |
| ロールバック完了件数 | 0 |

## ID整合性詳細

| 項目 | 件数 | ID |
| --- | --- | --- |
| 取得のみ・予測なし | 0 |  |
| 取得なし・予測あり | 0 |  |
| 取得なし・評価あり | 0 |  |
| 予測なし・評価あり | 0 |  |
| 予測あり・評価なし | 0 |  |
| 取得の重複・無効ID | 0 |  |
| 予測の重複・無効ID | 0 |  |
| 評価の重複・無効ID | 0 |  |

## 特徴量重み

| 特徴量 | 重み |
| --- | --- |
| frame | 0 |
| number | 0 |
| weight | 0.05 |

## 世代判定履歴

| 世代 | 旧 LogLoss | 候補 LogLoss | 旧 Brier | 候補 Brier | 判定 |
| --- | --- | --- | --- | --- | --- |
| 1 | 2.7199161236453837 | 2.7086725463223797 | 未計測 | 未計測 | accepted |

## 停滞検知

| 項目 | 値 |
| --- | --- |
| stagnant | True |
| reason | metric_plateau |
| generation | 2 |
| observed_cycles | 6 |
| total_valid_cycles | 6 |
| excluded_cycles | 62 |
| required_cycles | 3 |
| log_loss_gain | -0.00251046 |
| brier_gain | -0.00015008 |

## ロールバック履歴

| UTC | 状態 | 理由 | 復元前世代 | 復元先世代 |
| --- | --- | --- | --- | --- |
| 記録なし |  |  |  |  |

## 集計除外ID

| 区分 | ID |
| --- | --- |
| 孤立ID |  |
| 評価対象外 |  |

## 直近の障害記録

| UTC | 記録元 | 内容 |
| --- | --- | --- |
| 2026-12-17T14:41:21.011245+00:00 | 2023-05 | 503 Server Error: Service Temporarily Unavailable for url: https://db.netkeiba.com/race/list.html?pid=race_list&amp;yf=2023&amp;mf=5&amp;yt=2023&amp;mt=5&amp;sort=date&amp;list=100&amp;page=1&amp;jyo%5B%5D=01&amp;jyo%5B%5D=02&amp;jyo%5B%5D=03&amp;jyo%5B%5D=04&amp;jyo%5B%5D=05&amp;jyo%5B%5D=06&amp;jyo%5B%5D=07&amp;jyo%5B%5D=08&amp;jyo%5B%5D=09&amp;jyo%5B%5D=10&amp;grade%5B%5D=1&amp;grade%5B%5D=2&amp;grade%5B%5D=3 |
| 2026-12-17T14:41:16.899238+00:00 | 2023-06 | 503 Server Error: Service Temporarily Unavailable for url: https://db.netkeiba.com/race/list.html?pid=race_list&amp;yf=2023&amp;mf=6&amp;yt=2023&amp;mt=6&amp;sort=date&amp;list=100&amp;page=1&amp;jyo%5B%5D=01&amp;jyo%5B%5D=02&amp;jyo%5B%5D=03&amp;jyo%5B%5D=04&amp;jyo%5B%5D=05&amp;jyo%5B%5D=06&amp;jyo%5B%5D=07&amp;jyo%5B%5D=08&amp;jyo%5B%5D=09&amp;jyo%5B%5D=10&amp;grade%5B%5D=1&amp;grade%5B%5D=2&amp;grade%5B%5D=3 |
| 2026-12-17T14:41:12.788418+00:00 | 2023-07 | 503 Server Error: Service Temporarily Unavailable for url: https://db.netkeiba.com/race/list.html?pid=race_list&amp;yf=2023&amp;mf=7&amp;yt=2023&amp;mt=7&amp;sort=date&amp;list=100&amp;page=1&amp;jyo%5B%5D=01&amp;jyo%5B%5D=02&amp;jyo%5B%5D=03&amp;jyo%5B%5D=04&amp;jyo%5B%5D=05&amp;jyo%5B%5D=06&amp;jyo%5B%5D=07&amp;jyo%5B%5D=08&amp;jyo%5B%5D=09&amp;jyo%5B%5D=10&amp;grade%5B%5D=1&amp;grade%5B%5D=2&amp;grade%5B%5D=3 |
| 2026-12-17T14:41:08.677998+00:00 | 2023-08 | 503 Server Error: Service Temporarily Unavailable for url: https://db.netkeiba.com/race/list.html?pid=race_list&amp;yf=2023&amp;mf=8&amp;yt=2023&amp;mt=8&amp;sort=date&amp;list=100&amp;page=1&amp;jyo%5B%5D=01&amp;jyo%5B%5D=02&amp;jyo%5B%5D=03&amp;jyo%5B%5D=04&amp;jyo%5B%5D=05&amp;jyo%5B%5D=06&amp;jyo%5B%5D=07&amp;jyo%5B%5D=08&amp;jyo%5B%5D=09&amp;jyo%5B%5D=10&amp;grade%5B%5D=1&amp;grade%5B%5D=2&amp;grade%5B%5D=3 |
| 2026-12-17T14:41:04.566615+00:00 | 2023-09 | 503 Server Error: Service Temporarily Unavailable for url: https://db.netkeiba.com/race/list.html?pid=race_list&amp;yf=2023&amp;mf=9&amp;yt=2023&amp;mt=9&amp;sort=date&amp;list=100&amp;page=1&amp;jyo%5B%5D=01&amp;jyo%5B%5D=02&amp;jyo%5B%5D=03&amp;jyo%5B%5D=04&amp;jyo%5B%5D=05&amp;jyo%5B%5D=06&amp;jyo%5B%5D=07&amp;jyo%5B%5D=08&amp;jyo%5B%5D=09&amp;jyo%5B%5D=10&amp;grade%5B%5D=1&amp;grade%5B%5D=2&amp;grade%5B%5D=3 |
| 2026-12-17T14:41:00.455726+00:00 | 2023-10 | 503 Server Error: Service Temporarily Unavailable for url: https://db.netkeiba.com/race/list.html?pid=race_list&amp;yf=2023&amp;mf=10&amp;yt=2023&amp;mt=10&amp;sort=date&amp;list=100&amp;page=1&amp;jyo%5B%5D=01&amp;jyo%5B%5D=02&amp;jyo%5B%5D=03&amp;jyo%5B%5D=04&amp;jyo%5B%5D=05&amp;jyo%5B%5D=06&amp;jyo%5B%5D=07&amp;jyo%5B%5D=08&amp;jyo%5B%5D=09&amp;jyo%5B%5D=10&amp;grade%5B%5D=1&amp;grade%5B%5D=2&amp;grade%5B%5D=3 |
| 2026-12-17T14:40:56.344952+00:00 | 2023-11 | 503 Server Error: Service Temporarily Unavailable for url: https://db.netkeiba.com/race/list.html?pid=race_list&amp;yf=2023&amp;mf=11&amp;yt=2023&amp;mt=11&amp;sort=date&amp;list=100&amp;page=1&amp;jyo%5B%5D=01&amp;jyo%5B%5D=02&amp;jyo%5B%5D=03&amp;jyo%5B%5D=04&amp;jyo%5B%5D=05&amp;jyo%5B%5D=06&amp;jyo%5B%5D=07&amp;jyo%5B%5D=08&amp;jyo%5B%5D=09&amp;jyo%5B%5D=10&amp;grade%5B%5D=1&amp;grade%5B%5D=2&amp;grade%5B%5D=3 |
| 2026-12-17T14:40:52.234662+00:00 | 2023-12 | 503 Server Error: Service Temporarily Unavailable for url: https://db.netkeiba.com/race/list.html?pid=race_list&amp;yf=2023&amp;mf=12&amp;yt=2023&amp;mt=12&amp;sort=date&amp;list=100&amp;page=1&amp;jyo%5B%5D=01&amp;jyo%5B%5D=02&amp;jyo%5B%5D=03&amp;jyo%5B%5D=04&amp;jyo%5B%5D=05&amp;jyo%5B%5D=06&amp;jyo%5B%5D=07&amp;jyo%5B%5D=08&amp;jyo%5B%5D=09&amp;jyo%5B%5D=10&amp;grade%5B%5D=1&amp;grade%5B%5D=2&amp;grade%5B%5D=3 |
| 2026-12-17T14:40:48.122440+00:00 | 2024-01 | 503 Server Error: Service Temporarily Unavailable for url: https://db.netkeiba.com/race/list.html?pid=race_list&amp;yf=2024&amp;mf=1&amp;yt=2024&amp;mt=1&amp;sort=date&amp;list=100&amp;page=1&amp;jyo%5B%5D=01&amp;jyo%5B%5D=02&amp;jyo%5B%5D=03&amp;jyo%5B%5D=04&amp;jyo%5B%5D=05&amp;jyo%5B%5D=06&amp;jyo%5B%5D=07&amp;jyo%5B%5D=08&amp;jyo%5B%5D=09&amp;jyo%5B%5D=10&amp;grade%5B%5D=1&amp;grade%5B%5D=2&amp;grade%5B%5D=3 |
| 2026-12-17T14:40:44.011745+00:00 | 2024-02 | 503 Server Error: Service Temporarily Unavailable for url: https://db.netkeiba.com/race/list.html?pid=race_list&amp;yf=2024&amp;mf=2&amp;yt=2024&amp;mt=2&amp;sort=date&amp;list=100&amp;page=1&amp;jyo%5B%5D=01&amp;jyo%5B%5D=02&amp;jyo%5B%5D=03&amp;jyo%5B%5D=04&amp;jyo%5B%5D=05&amp;jyo%5B%5D=06&amp;jyo%5B%5D=07&amp;jyo%5B%5D=08&amp;jyo%5B%5D=09&amp;jyo%5B%5D=10&amp;grade%5B%5D=1&amp;grade%5B%5D=2&amp;grade%5B%5D=3 |
| 2026-12-17T14:40:39.901086+00:00 | 2024-03 | 503 Server Error: Service Temporarily Unavailable for url: https://db.netkeiba.com/race/list.html?pid=race_list&amp;yf=2024&amp;mf=3&amp;yt=2024&amp;mt=3&amp;sort=date&amp;list=100&amp;page=1&amp;jyo%5B%5D=01&amp;jyo%5B%5D=02&amp;jyo%5B%5D=03&amp;jyo%5B%5D=04&amp;jyo%5B%5D=05&amp;jyo%5B%5D=06&amp;jyo%5B%5D=07&amp;jyo%5B%5D=08&amp;jyo%5B%5D=09&amp;jyo%5B%5D=10&amp;grade%5B%5D=1&amp;grade%5B%5D=2&amp;grade%5B%5D=3 |
| 2026-12-17T14:40:35.788896+00:00 | 2024-04 | 503 Server Error: Service Temporarily Unavailable for url: https://db.netkeiba.com/race/list.html?pid=race_list&amp;yf=2024&amp;mf=4&amp;yt=2024&amp;mt=4&amp;sort=date&amp;list=100&amp;page=1&amp;jyo%5B%5D=01&amp;jyo%5B%5D=02&amp;jyo%5B%5D=03&amp;jyo%5B%5D=04&amp;jyo%5B%5D=05&amp;jyo%5B%5D=06&amp;jyo%5B%5D=07&amp;jyo%5B%5D=08&amp;jyo%5B%5D=09&amp;jyo%5B%5D=10&amp;grade%5B%5D=1&amp;grade%5B%5D=2&amp;grade%5B%5D=3 |
| 2026-12-17T14:40:31.677688+00:00 | 2024-05 | 503 Server Error: Service Temporarily Unavailable for url: https://db.netkeiba.com/race/list.html?pid=race_list&amp;yf=2024&amp;mf=5&amp;yt=2024&amp;mt=5&amp;sort=date&amp;list=100&amp;page=1&amp;jyo%5B%5D=01&amp;jyo%5B%5D=02&amp;jyo%5B%5D=03&amp;jyo%5B%5D=04&amp;jyo%5B%5D=05&amp;jyo%5B%5D=06&amp;jyo%5B%5D=07&amp;jyo%5B%5D=08&amp;jyo%5B%5D=09&amp;jyo%5B%5D=10&amp;grade%5B%5D=1&amp;grade%5B%5D=2&amp;grade%5B%5D=3 |
| 2026-12-17T14:40:27.566069+00:00 | 2024-06 | 503 Server Error: Service Temporarily Unavailable for url: https://db.netkeiba.com/race/list.html?pid=race_list&amp;yf=2024&amp;mf=6&amp;yt=2024&amp;mt=6&amp;sort=date&amp;list=100&amp;page=1&amp;jyo%5B%5D=01&amp;jyo%5B%5D=02&amp;jyo%5B%5D=03&amp;jyo%5B%5D=04&amp;jyo%5B%5D=05&amp;jyo%5B%5D=06&amp;jyo%5B%5D=07&amp;jyo%5B%5D=08&amp;jyo%5B%5D=09&amp;jyo%5B%5D=10&amp;grade%5B%5D=1&amp;grade%5B%5D=2&amp;grade%5B%5D=3 |
| 2026-12-17T14:40:23.455248+00:00 | 2024-07 | 503 Server Error: Service Temporarily Unavailable for url: https://db.netkeiba.com/race/list.html?pid=race_list&amp;yf=2024&amp;mf=7&amp;yt=2024&amp;mt=7&amp;sort=date&amp;list=100&amp;page=1&amp;jyo%5B%5D=01&amp;jyo%5B%5D=02&amp;jyo%5B%5D=03&amp;jyo%5B%5D=04&amp;jyo%5B%5D=05&amp;jyo%5B%5D=06&amp;jyo%5B%5D=07&amp;jyo%5B%5D=08&amp;jyo%5B%5D=09&amp;jyo%5B%5D=10&amp;grade%5B%5D=1&amp;grade%5B%5D=2&amp;grade%5B%5D=3 |
| 2026-12-17T14:40:19.343990+00:00 | 2024-08 | 503 Server Error: Service Temporarily Unavailable for url: https://db.netkeiba.com/race/list.html?pid=race_list&amp;yf=2024&amp;mf=8&amp;yt=2024&amp;mt=8&amp;sort=date&amp;list=100&amp;page=1&amp;jyo%5B%5D=01&amp;jyo%5B%5D=02&amp;jyo%5B%5D=03&amp;jyo%5B%5D=04&amp;jyo%5B%5D=05&amp;jyo%5B%5D=06&amp;jyo%5B%5D=07&amp;jyo%5B%5D=08&amp;jyo%5B%5D=09&amp;jyo%5B%5D=10&amp;grade%5B%5D=1&amp;grade%5B%5D=2&amp;grade%5B%5D=3 |
| 2026-12-17T14:40:15.233083+00:00 | 2024-09 | 503 Server Error: Service Temporarily Unavailable for url: https://db.netkeiba.com/race/list.html?pid=race_list&amp;yf=2024&amp;mf=9&amp;yt=2024&amp;mt=9&amp;sort=date&amp;list=100&amp;page=1&amp;jyo%5B%5D=01&amp;jyo%5B%5D=02&amp;jyo%5B%5D=03&amp;jyo%5B%5D=04&amp;jyo%5B%5D=05&amp;jyo%5B%5D=06&amp;jyo%5B%5D=07&amp;jyo%5B%5D=08&amp;jyo%5B%5D=09&amp;jyo%5B%5D=10&amp;grade%5B%5D=1&amp;grade%5B%5D=2&amp;grade%5B%5D=3 |
| 2026-12-17T14:40:11.122209+00:00 | 2024-10 | 503 Server Error: Service Temporarily Unavailable for url: https://db.netkeiba.com/race/list.html?pid=race_list&amp;yf=2024&amp;mf=10&amp;yt=2024&amp;mt=10&amp;sort=date&amp;list=100&amp;page=1&amp;jyo%5B%5D=01&amp;jyo%5B%5D=02&amp;jyo%5B%5D=03&amp;jyo%5B%5D=04&amp;jyo%5B%5D=05&amp;jyo%5B%5D=06&amp;jyo%5B%5D=07&amp;jyo%5B%5D=08&amp;jyo%5B%5D=09&amp;jyo%5B%5D=10&amp;grade%5B%5D=1&amp;grade%5B%5D=2&amp;grade%5B%5D=3 |
| 2026-12-17T14:40:07.011936+00:00 | 2024-11 | 503 Server Error: Service Temporarily Unavailable for url: https://db.netkeiba.com/race/list.html?pid=race_list&amp;yf=2024&amp;mf=11&amp;yt=2024&amp;mt=11&amp;sort=date&amp;list=100&amp;page=1&amp;jyo%5B%5D=01&amp;jyo%5B%5D=02&amp;jyo%5B%5D=03&amp;jyo%5B%5D=04&amp;jyo%5B%5D=05&amp;jyo%5B%5D=06&amp;jyo%5B%5D=07&amp;jyo%5B%5D=08&amp;jyo%5B%5D=09&amp;jyo%5B%5D=10&amp;grade%5B%5D=1&amp;grade%5B%5D=2&amp;grade%5B%5D=3 |
| 2026-12-17T14:40:02.901285+00:00 | 2024-12 | 503 Server Error: Service Temporarily Unavailable for url: https://db.netkeiba.com/race/list.html?pid=race_list&amp;yf=2024&amp;mf=12&amp;yt=2024&amp;mt=12&amp;sort=date&amp;list=100&amp;page=1&amp;jyo%5B%5D=01&amp;jyo%5B%5D=02&amp;jyo%5B%5D=03&amp;jyo%5B%5D=04&amp;jyo%5B%5D=05&amp;jyo%5B%5D=06&amp;jyo%5B%5D=07&amp;jyo%5B%5D=08&amp;jyo%5B%5D=09&amp;jyo%5B%5D=10&amp;grade%5B%5D=1&amp;grade%5B%5D=2&amp;grade%5B%5D=3 |

