# 仮想売買・予想カード

研究専用・実購入なし。発走前の固定100円単位で計算。正式採用は対数損失・確率の二乗誤差のみ。
[公開モニター](https://ryokeiba.github.io/keiba-organism/unified_tips_roi.html) ｜ [開催カレンダー](https://ryokeiba.github.io/keiba-organism/unified_tips_roi.html#calendar) ｜ [表示用JSON](docs/dashboard_data.json)

予想と収支は、発走前に差が出たモデルの仮想記録だけを表示します。

公開モニターでは「これから／結果」と収支の開催日を切り替えられます。この文書の収支表は累計です。


## 事前封印の実測採点（自律学習・昇格判定）
学習開始: 分野ごとに確定10件。昇格: 事前ロックした同一レース300件・10開催日以上。
JRA: 稼働モデル 非公開の研究対照。適格学習 48件（学習済み）、候補 race_relative_calibrated_v4、比較 25件。比較件数不足。
前の試験: regularized_blend_challenger_v3 対 非公開の研究対照、2件。
active: LogLoss 2.53215 → 3.06774、Brier 0.91820 → 1.01691
uniform: LogLoss 2.53215 → 3.06774、Brier 0.91820 → 1.01691
logistic: LogLoss 2.53100 → 3.06774、Brier 0.91948 → 1.01691
NAR: 稼働モデル race_relative_calibrated_v4。適格学習 821件（学習済み）、候補 なし、比較 0件。新候補なし。
前の試験: race_relative_calibrated_v4 対 非公開の研究対照、300件。
昇格後監視: 標本不足（360件）。自動切戻しなし。前版の保存済み証跡と再現結果の照合が必要。

## 当日・今後の予想（JST）
| 発走 | 場コード・レース | 状態 | モデル | 印・馬名・勝率 | S5の仮想配分・理由／S1の対照 |
|---|---|---|---|---|---|
| 12-27 09:35 | JRA 09 / 1R | 窓を逃した | ― | ― | ― |
| 12-27 09:50 | JRA 06 / 1R | 窓を逃した | ― | ― | ― |
| 12-27 10:05 | JRA 09 / 2R | 窓を逃した | ― | ― | ― |
| 12-27 10:20 | JRA 06 / 2R | 窓を逃した | ― | ― | ― |
| 12-27 10:30 | NAR 11 / 1R | 精算済 | race_relative_calibrated_v4 / S1_equal_5types | ◎5 ブライトベリル 27.1% / ○8 ガーデンバイザベイ 21.8% / ▲6 メイショウアユカゼ 18.1% / △9 エイシンウィゾール 12.3% / ★3 グロー 5.6% | 単勝 5 ¥2,000 / 複勝 5 ¥3,000 / 馬連 5-8 ¥700 / 馬連 5-6 ¥700 / 馬連 5-9 ¥600 / ワイド 5-8 ¥1,500 / ワイド 5-6 ¥1,500。未投資 ¥0。三連複を外し、単勝2,000円・複勝3,000円・馬連2,000円・ワイド3,000円。 |
| 12-27 10:30 | NAR 11 / 1R | 精算済 | race_relative_calibrated_v4 / S5_adaptive_allocator | ◎5 ブライトベリル 27.1% / ○8 ガーデンバイザベイ 21.8% / ▲6 メイショウアユカゼ 18.1% / △9 エイシンウィゾール 12.3% / ★3 グロー 5.6% | ワイド 5-8 ¥2,400 / ワイド 5-6 ¥2,100 / ワイド 5-9 ¥1,500 / 馬連 5-8 ¥1,700 / 馬連 5-6 ¥1,400 / 馬連 5-9 ¥900。未投資 ¥0。上位が競るためワイド・馬連へ配分。 p1=0.271、上位差=0.052、エントロピー=0.794。 |
| 12-27 10:30 | NAR 11 / 1R | 精算済 | strong_logistic_c010_v2 / S1_equal_5types | ◎7 ヨツバミッチー 13.1% / ○5 ブライトベリル 12.1% / ▲3 グロー 10.4% / △6 メイショウアユカゼ 10.3% / ★9 エイシンウィゾール 10.2% | 単勝 7 ¥2,000 / 複勝 7 ¥3,000 / 馬連 5-7 ¥700 / 馬連 3-7 ¥700 / 馬連 6-7 ¥600 / ワイド 5-7 ¥1,500 / ワイド 3-7 ¥1,500。未投資 ¥0。三連複を外し、単勝2,000円・複勝3,000円・馬連2,000円・ワイド3,000円。 |
| 12-27 10:30 | NAR 11 / 1R | 精算済 | strong_logistic_c010_v2 / S5_adaptive_allocator | ◎7 ヨツバミッチー 13.1% / ○5 ブライトベリル 12.1% / ▲3 グロー 10.4% / △6 メイショウアユカゼ 10.3% / ★9 エイシンウィゾール 10.2% | 複勝 7 ¥6,000 / ワイド 5-7 ¥1,600 / ワイド 3-7 ¥1,400 / 単勝 7 ¥1,000。未投資 ¥0。一様・横並びなので、複勝6,000円・ワイド3,000円・単勝1,000円を仮想配分。 p1=0.131、上位差=0.010、エントロピー=0.976。 |
| 12-27 10:35 | JRA 09 / 3R | 窓を逃した | ― | ― | ― |
| 12-27 10:50 | JRA 06 / 3R | 窓を逃した | ― | ― | ― |
| 12-27 11:05 | JRA 09 / 4R | 窓を逃した | ― | ― | ― |
| 12-27 11:10 | NAR 11 / 2R | 発走前ロック | race_relative_calibrated_v4 / S1_equal_5types | ◎7 ラッキーモア 54.0% / ○3 フリュート 13.4% / ▲12 リケアヴィオレ 7.8% / △1 ゼットナッキー 4.8% / ★4 コウノノシラトリ 4.2% | 単勝 7 ¥2,000 / 複勝 7 ¥3,000 / 馬連 3-7 ¥700 / 馬連 7-12 ¥700 / 馬連 1-7 ¥600 / ワイド 3-7 ¥1,500 / ワイド 7-12 ¥1,500。未投資 ¥0。三連複を外し、単勝2,000円・複勝3,000円・馬連2,000円・ワイド3,000円。 |
| 12-27 11:10 | NAR 11 / 2R | 発走前ロック | race_relative_calibrated_v4 / S5_adaptive_allocator | ◎7 ラッキーモア 54.0% / ○3 フリュート 13.4% / ▲12 リケアヴィオレ 7.8% / △1 ゼットナッキー 4.8% / ★4 コウノノシラトリ 4.2% | 単勝 7 ¥5,000 / 馬連 3-7 ¥1,600 / 馬連 7-12 ¥900 / 馬連 1-7 ¥500 / 複勝 7 ¥2,000。未投資 ¥0。首位優勢なので、単勝5,000円・馬連3,000円・◎複勝2,000円。 p1=0.540、上位差=0.406、エントロピー=0.673。 |
| 12-27 11:10 | NAR 11 / 2R | 発走前ロック | strong_logistic_c010_v2 / S1_equal_5types | ◎7 ラッキーモア 28.6% / ○12 リケアヴィオレ 14.6% / ▲3 フリュート 12.3% / △4 コウノノシラトリ 6.9% / ★1 ゼットナッキー 6.7% | 単勝 7 ¥2,000 / 複勝 7 ¥3,000 / 馬連 7-12 ¥700 / 馬連 3-7 ¥700 / 馬連 4-7 ¥600 / ワイド 7-12 ¥1,500 / ワイド 3-7 ¥1,500。未投資 ¥0。三連複を外し、単勝2,000円・複勝3,000円・馬連2,000円・ワイド3,000円。 |
| 12-27 11:10 | NAR 11 / 2R | 発走前ロック | strong_logistic_c010_v2 / S5_adaptive_allocator | ◎7 ラッキーモア 28.6% / ○12 リケアヴィオレ 14.6% / ▲3 フリュート 12.3% / △4 コウノノシラトリ 6.9% / ★1 ゼットナッキー 6.7% | ワイド 7-12 ¥2,500 / ワイド 3-7 ¥2,200 / ワイド 4-7 ¥1,300 / 馬連 7-12 ¥1,700 / 馬連 3-7 ¥1,500 / 馬連 4-7 ¥800。未投資 ¥0。上位が競るためワイド・馬連へ配分。 p1=0.286、上位差=0.140、エントロピー=0.892。 |
| 12-27 11:20 | JRA 06 / 4R | 窓を逃した | ― | ― | ― |
| 12-27 11:45 | NAR 11 / 3R | 発走前ロック | race_relative_calibrated_v4 / S1_equal_5types | ◎12 スターゲイザー 40.6% / ○6 スカーレットジーン 30.8% / ▲2 キタスピエル 8.3% / △4 ブランマジョリティ 7.4% / ★11 ジャージーテーラー 3.9% | 単勝 12 ¥2,000 / 複勝 12 ¥3,000 / 馬連 6-12 ¥700 / 馬連 2-12 ¥700 / 馬連 4-12 ¥600 / ワイド 6-12 ¥1,500 / ワイド 2-12 ¥1,500。未投資 ¥0。三連複を外し、単勝2,000円・複勝3,000円・馬連2,000円・ワイド3,000円。 |
| 12-27 11:45 | NAR 11 / 3R | 発走前ロック | race_relative_calibrated_v4 / S5_adaptive_allocator | ◎12 スターゲイザー 40.6% / ○6 スカーレットジーン 30.8% / ▲2 キタスピエル 8.3% / △4 ブランマジョリティ 7.4% / ★11 ジャージーテーラー 3.9% | ワイド 6-12 ¥3,300 / ワイド 2-12 ¥1,400 / ワイド 4-12 ¥1,300 / 馬連 6-12 ¥2,700 / 馬連 2-12 ¥700 / 馬連 4-12 ¥600。未投資 ¥0。上位が競るためワイド・馬連へ配分。 p1=0.406、上位差=0.098、エントロピー=0.660。 |
| 12-27 11:45 | NAR 11 / 3R | 発走前ロック | strong_logistic_c010_v2 / S1_equal_5types | ◎12 スターゲイザー 26.3% / ○6 スカーレットジーン 15.7% / ▲4 ブランマジョリティ 13.8% / △2 キタスピエル 7.7% / ★11 ジャージーテーラー 7.4% | 単勝 12 ¥2,000 / 複勝 12 ¥3,000 / 馬連 6-12 ¥700 / 馬連 4-12 ¥700 / 馬連 2-12 ¥600 / ワイド 6-12 ¥1,500 / ワイド 4-12 ¥1,500。未投資 ¥0。三連複を外し、単勝2,000円・複勝3,000円・馬連2,000円・ワイド3,000円。 |
| 12-27 11:45 | NAR 11 / 3R | 発走前ロック | strong_logistic_c010_v2 / S5_adaptive_allocator | ◎12 スターゲイザー 26.3% / ○6 スカーレットジーン 15.7% / ▲4 ブランマジョリティ 13.8% / △2 キタスピエル 7.7% / ★11 ジャージーテーラー 7.4% | ワイド 6-12 ¥2,500 / ワイド 4-12 ¥2,200 / ワイド 2-12 ¥1,300 / 馬連 6-12 ¥1,700 / 馬連 4-12 ¥1,500 / 馬連 2-12 ¥800。未投資 ¥0。上位が競るためワイド・馬連へ配分。 p1=0.263、上位差=0.106、エントロピー=0.890。 |
| 12-27 11:50 | JRA 06 / 5R | 未ロック | ― | ― | ― |
| 12-27 12:20 | NAR 11 / 4R | 未ロック | ― | ― | ― |
| 12-27 12:25 | JRA 09 / 6R | 未ロック | ― | ― | ― |
| 12-27 12:35 | NAR 22 / 1R | 未ロック | ― | ― | ― |
| 12-27 12:40 | JRA 06 / 6R | 未ロック | ― | ― | ― |
| 12-27 12:55 | JRA 09 / 7R | 未ロック | ― | ― | ― |
| 12-27 13:00 | NAR 11 / 5R | 未ロック | ― | ― | ― |
| 12-27 13:10 | JRA 06 / 7R | 未ロック | ― | ― | ― |
| 12-27 13:15 | NAR 22 / 2R | 未ロック | ― | ― | ― |
| 12-27 13:25 | JRA 09 / 8R | 未ロック | ― | ― | ― |
| 12-27 13:35 | NAR 11 / 6R | 未ロック | ― | ― | ― |
| 12-27 13:40 | JRA 06 / 8R | 未ロック | ― | ― | ― |
| 12-27 13:50 | NAR 22 / 3R | 未ロック | ― | ― | ― |
| 12-27 14:00 | JRA 09 / 9R | 未ロック | ― | ― | ― |
| 12-27 14:10 | NAR 11 / 7R | 未ロック | ― | ― | ― |
| 12-27 14:15 | JRA 06 / 9R | 未ロック | ― | ― | ― |
| 12-27 14:25 | NAR 22 / 4R | 未ロック | ― | ― | ― |
| 12-27 14:35 | JRA 09 / 10R | 未ロック | ― | ― | ― |
| 12-27 14:45 | NAR 11 / 8R | 未ロック | ― | ― | ― |
| 12-27 14:50 | JRA 06 / 10R | 未ロック | ― | ― | ― |
| 12-27 15:00 | NAR 22 / 5R | 未ロック | ― | ― | ― |
| 12-27 15:15 | JRA 09 / 11R | 未ロック | ― | ― | ― |
| 12-27 15:20 | NAR 11 / 9R | 未ロック | ― | ― | ― |
| 12-27 15:30 | NAR 32 / 1R | 未ロック | ― | ― | ― |
| 12-27 15:40 | JRA 06 / 11R | 未ロック | ― | ― | ― |
| 12-27 15:55 | NAR 11 / 10R | 未ロック | ― | ― | ― |
| 12-27 16:05 | JRA 09 / 12R | 未ロック | ― | ― | ― |
| 12-27 16:10 | NAR 32 / 2R | 未ロック | ― | ― | ― |
| 12-27 16:20 | NAR 22 / 6R | 未ロック | ― | ― | ― |
| 12-27 16:25 | JRA 06 / 12R | 未ロック | ― | ― | ― |
| 12-27 16:30 | NAR 11 / 11R | 未ロック | ― | ― | ― |
| 12-27 16:40 | NAR 32 / 3R | 未ロック | ― | ― | ― |
| 12-27 16:55 | NAR 22 / 7R | 未ロック | ― | ― | ― |
| 12-27 17:05 | NAR 11 / 12R | 未ロック | ― | ― | ― |
| 12-27 17:10 | NAR 32 / 4R | 未ロック | ― | ― | ― |
| 12-27 17:30 | NAR 22 / 8R | 未ロック | ― | ― | ― |
| 12-27 17:40 | NAR 32 / 5R | 未ロック | ― | ― | ― |
| 12-27 18:05 | NAR 22 / 9R | 未ロック | ― | ― | ― |
| 12-27 18:15 | NAR 32 / 6R | 未ロック | ― | ― | ― |
| 12-27 18:45 | NAR 22 / 10R | 未ロック | ― | ― | ― |
| 12-27 18:50 | NAR 32 / 7R | 未ロック | ― | ― | ― |
| 12-27 19:20 | NAR 32 / 8R | 未ロック | ― | ― | ― |
| 12-27 19:50 | NAR 32 / 9R | 未ロック | ― | ― | ― |
| 12-27 20:20 | NAR 32 / 10R | 未ロック | ― | ― | ― |
| 12-27 20:50 | NAR 32 / 11R | 未ロック | ― | ― | ― |
| 12-28 10:30 | NAR 23 / 1R | 未ロック | ― | ― | ― |
| 12-28 11:00 | NAR 23 / 2R | 未ロック | ― | ― | ― |
| 12-28 11:30 | NAR 23 / 3R | 未ロック | ― | ― | ― |
| 12-28 12:00 | NAR 23 / 4R | 未ロック | ― | ― | ― |
| 12-28 12:30 | NAR 23 / 5R | 未ロック | ― | ― | ― |
| 12-28 13:00 | NAR 23 / 6R | 未ロック | ― | ― | ― |
| 12-28 13:35 | NAR 23 / 7R | 未ロック | ― | ― | ― |
| 12-28 14:05 | NAR 23 / 8R | 未ロック | ― | ― | ― |
| 12-28 14:35 | NAR 23 / 9R | 未ロック | ― | ― | ― |
| 12-28 15:05 | NAR 23 / 10R | 未ロック | ― | ― | ― |
| 12-28 15:25 | NAR 20 / 1R | 未ロック | ― | ― | ― |
| 12-28 15:40 | NAR 23 / 11R | 未ロック | ― | ― | ― |
| 12-28 16:00 | NAR 20 / 2R | 未ロック | ― | ― | ― |
| 12-28 16:15 | NAR 23 / 12R | 未ロック | ― | ― | ― |
| 12-28 16:35 | NAR 20 / 3R | 未ロック | ― | ― | ― |
| 12-28 17:10 | NAR 20 / 4R | 未ロック | ― | ― | ― |
| 12-28 17:45 | NAR 20 / 5R | 未ロック | ― | ― | ― |
| 12-28 18:20 | NAR 20 / 6R | 未ロック | ― | ― | ― |
| 12-28 18:55 | NAR 20 / 7R | 未ロック | ― | ― | ― |
| 12-28 19:30 | NAR 20 / 8R | 未ロック | ― | ― | ― |
| 12-28 20:10 | NAR 20 / 9R | 未ロック | ― | ― | ― |
| 12-28 20:50 | NAR 20 / 10R | 未ロック | ― | ― | ― |
| 12-29 10:40 | NAR 27 / 1R | 未ロック | ― | ― | ― |
| 12-29 10:45 | NAR 23 / 1R | 未ロック | ― | ― | ― |
| 12-29 10:50 | NAR 20 / 1R | 未ロック | ― | ― | ― |
| 12-29 11:10 | NAR 27 / 2R | 未ロック | ― | ― | ― |
| 12-29 11:20 | NAR 23 / 2R | 未ロック | ― | ― | ― |
| 12-29 11:25 | NAR 20 / 2R | 未ロック | ― | ― | ― |
| 12-29 11:40 | NAR 27 / 3R | 未ロック | ― | ― | ― |
| 12-29 11:50 | NAR 23 / 3R | 未ロック | ― | ― | ― |
| 12-29 12:00 | NAR 20 / 3R | 未ロック | ― | ― | ― |
| 12-29 12:10 | NAR 27 / 4R | 未ロック | ― | ― | ― |
| 12-29 12:25 | NAR 23 / 4R | 未ロック | ― | ― | ― |
| 12-29 12:35 | NAR 20 / 4R | 未ロック | ― | ― | ― |
| 12-29 12:40 | NAR 27 / 5R | 未ロック | ― | ― | ― |
| 12-29 12:55 | NAR 23 / 5R | 未ロック | ― | ― | ― |
| 12-29 13:10 | NAR 20 / 5R | 未ロック | ― | ― | ― |
| 12-29 13:10 | NAR 27 / 6R | 未ロック | ― | ― | ― |
| 12-29 13:25 | NAR 23 / 6R | 未ロック | ― | ― | ― |
| 12-29 13:40 | NAR 27 / 7R | 未ロック | ― | ― | ― |
| 12-29 13:45 | NAR 20 / 6R | 未ロック | ― | ― | ― |
| 12-29 13:55 | NAR 23 / 7R | 未ロック | ― | ― | ― |
| 12-29 14:15 | NAR 27 / 8R | 未ロック | ― | ― | ― |
| 12-29 14:20 | NAR 20 / 7R | 未ロック | ― | ― | ― |
| 12-29 14:30 | NAR 23 / 8R | 未ロック | ― | ― | ― |
| 12-29 14:45 | NAR 27 / 9R | 未ロック | ― | ― | ― |
| 12-29 14:55 | NAR 20 / 8R | 未ロック | ― | ― | ― |
| 12-29 15:00 | NAR 31 / 1R | 未ロック | ― | ― | ― |
| 12-29 15:05 | NAR 23 / 9R | 未ロック | ― | ― | ― |
| 12-29 15:20 | NAR 27 / 10R | 未ロック | ― | ― | ― |
| 12-29 15:30 | NAR 31 / 2R | 未ロック | ― | ― | ― |
| 12-29 15:35 | NAR 23 / 10R | 未ロック | ― | ― | ― |
| 12-29 15:40 | NAR 20 / 9R | 未ロック | ― | ― | ― |
| 12-29 15:55 | NAR 27 / 11R | 未ロック | ― | ― | ― |
| 12-29 16:00 | NAR 31 / 3R | 未ロック | ― | ― | ― |
| 12-29 16:10 | NAR 23 / 11R | 未ロック | ― | ― | ― |
| 12-29 16:25 | NAR 20 / 10R | 未ロック | ― | ― | ― |
| 12-29 16:30 | NAR 31 / 4R | 未ロック | ― | ― | ― |
| 12-29 16:35 | NAR 27 / 12R | 未ロック | ― | ― | ― |
| 12-29 17:00 | NAR 31 / 5R | 未ロック | ― | ― | ― |
| 12-29 17:05 | NAR 20 / 11R | 未ロック | ― | ― | ― |
| 12-29 17:35 | NAR 31 / 6R | 未ロック | ― | ― | ― |
| 12-29 17:45 | NAR 20 / 12R | 未ロック | ― | ― | ― |
| 12-29 18:10 | NAR 31 / 7R | 未ロック | ― | ― | ― |
| 12-29 18:40 | NAR 31 / 8R | 未ロック | ― | ― | ― |
| 12-29 19:15 | NAR 31 / 9R | 未ロック | ― | ― | ― |
| 12-29 19:45 | NAR 31 / 10R | 未ロック | ― | ― | ― |
| 12-29 20:20 | NAR 31 / 11R | 未ロック | ― | ― | ― |
| 12-29 20:50 | NAR 31 / 12R | 未ロック | ― | ― | ― |
| 12-30 10:40 | NAR 27 / 1R | 未ロック | ― | ― | ― |
| 12-30 11:10 | NAR 27 / 2R | 未ロック | ― | ― | ― |
| 12-30 11:40 | NAR 27 / 3R | 未ロック | ― | ― | ― |
| 12-30 12:10 | NAR 27 / 4R | 未ロック | ― | ― | ― |
| 12-30 12:40 | NAR 27 / 5R | 未ロック | ― | ― | ― |
| 12-30 13:10 | NAR 27 / 6R | 未ロック | ― | ― | ― |
| 12-30 13:45 | NAR 27 / 7R | 未ロック | ― | ― | ― |
| 12-30 14:20 | NAR 27 / 8R | 未ロック | ― | ― | ― |
| 12-30 14:55 | NAR 27 / 9R | 未ロック | ― | ― | ― |
| 12-30 15:30 | NAR 27 / 10R | 未ロック | ― | ― | ― |
| 12-30 16:05 | NAR 27 / 11R | 未ロック | ― | ― | ― |
| 12-30 16:40 | NAR 27 / 12R | 未ロック | ― | ― | ― |

## 1万円枠・戦略別効率
累計は公開対象の仮想精算だけを集計します。新規ロックは全戦略で1万円を配分し、旧版の見送りは変更しません。純損益率は純損益÷実質投資。見送りは損失に含めません。単一のモデル・配分版の95%区間はJST開催日単位の再標本化。

| 区分 | モデル | 戦略 | 投資レース | 見送り | 的中 | トリガミ | 投資 | 返還 | 払戻 | 損益 | 純損益率・推定範囲（95%） | 最大の落ち込み | 変動幅（ポイント） | 値動きに対する成績 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| JRA | baseline | S1_equal_5types | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| JRA | baseline | S2_core_low_variance | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| JRA | baseline | S3_quinella_wide_focus | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| JRA | baseline | S4_trio_leverage | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| JRA | baseline | S5_adaptive_allocator | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| JRA | shadow | S1_equal_5types | 36 | 0.0% | 41.7% | 11.1% | 360000 | 0 | 323730 | -36270 | -10.1%（版混在・区間なし） | 117860 | 195.79 | -0.051 |
| JRA | shadow | S2_core_low_variance | 36 | 0.0% | 41.7% | 8.3% | 360000 | 0 | 343800 | -16200 | -4.5%（版混在・区間なし） | 84900 | 148.64 | -0.030 |
| JRA | shadow | S3_quinella_wide_focus | 36 | 0.0% | 33.3% | 5.6% | 360000 | 0 | 514660 | 154660 | 43.0%（版混在・区間なし） | 123600 | 414.59 | 0.104 |
| JRA | shadow | S4_trio_leverage | 36 | 0.0% | 16.7% | 8.3% | 360000 | 0 | 56200 | -303800 | -84.4%（版混在・区間なし） | 303800 | 38.11 | -2.215 |
| JRA | shadow | S5_adaptive_allocator | 36 | 0.0% | 33.3% | 5.6% | 360000 | 0 | 396740 | 36740 | 10.2%（版混在・区間なし） | 120760 | 274.14 | 0.037 |
| NAR | baseline | S1_equal_5types | 450 | 0.0% | 62.2% | 33.3% | 4500000 | 10200 | 3359210 | -1130590 | -25.2%（版混在・区間なし） | 1155700 | 98.24 | -0.257 |
| NAR | baseline | S2_core_low_variance | 450 | 0.0% | 62.2% | 28.9% | 4500000 | 4500 | 3387250 | -1108250 | -24.7%（版混在・区間なし） | 1146300 | 81.09 | -0.304 |
| NAR | baseline | S3_quinella_wide_focus | 450 | 0.0% | 54.9% | 26.9% | 4500000 | 25300 | 3394870 | -1079830 | -24.1%（版混在・区間なし） | 1102000 | 152.22 | -0.160 |
| NAR | baseline | S4_trio_leverage | 450 | 0.0% | 62.2% | 28.7% | 4500000 | 5000 | 3484100 | -1010900 | -22.5%（版混在・区間なし） | 1057200 | 101.68 | -0.221 |
| NAR | baseline | S5_adaptive_allocator | 450 | 0.0% | 57.1% | 29.3% | 4500000 | 20500 | 3535180 | -944320 | -21.1%（版混在・区間なし） | 970320 | 165.22 | -0.129 |
| NAR | shadow | S1_equal_5types | 819 | 0.0% | 58.1% | 35.2% | 8190000 | 131200 | 5993990 | -2064810 | -25.6%（版混在・区間なし） | 2120900 | 139.57 | -0.184 |
| NAR | shadow | S2_core_low_variance | 819 | 0.0% | 58.1% | 29.0% | 8190000 | 126000 | 6238500 | -1825500 | -22.6%（版混在・区間なし） | 1932150 | 116.04 | -0.195 |
| NAR | shadow | S3_quinella_wide_focus | 819 | 0.0% | 47.2% | 26.5% | 8190000 | 144200 | 5989410 | -2056390 | -25.6%（版混在・区間なし） | 2156510 | 213.72 | -0.119 |
| NAR | shadow | S4_trio_leverage | 819 | 0.0% | 58.1% | 29.5% | 8190000 | 124000 | 6397040 | -1668960 | -20.7%（版混在・区間なし） | 2025500 | 144.93 | -0.143 |
| NAR | shadow | S5_adaptive_allocator | 819 | 0.0% | 48.2% | 23.4% | 8190000 | 135600 | 6033550 | -2020850 | -25.1%（版混在・区間なし） | 2273440 | 167.79 | -0.147 |
| TOTAL | baseline | S1_equal_5types | 450 | 0.0% | 62.2% | 33.3% | 4500000 | 10200 | 3359210 | -1130590 | -25.2%（版混在・区間なし） | 1155700 | 98.24 | -0.257 |
| TOTAL | baseline | S2_core_low_variance | 450 | 0.0% | 62.2% | 28.9% | 4500000 | 4500 | 3387250 | -1108250 | -24.7%（版混在・区間なし） | 1146300 | 81.09 | -0.304 |
| TOTAL | baseline | S3_quinella_wide_focus | 450 | 0.0% | 54.9% | 26.9% | 4500000 | 25300 | 3394870 | -1079830 | -24.1%（版混在・区間なし） | 1102000 | 152.22 | -0.160 |
| TOTAL | baseline | S4_trio_leverage | 450 | 0.0% | 62.2% | 28.7% | 4500000 | 5000 | 3484100 | -1010900 | -22.5%（版混在・区間なし） | 1057200 | 101.68 | -0.221 |
| TOTAL | baseline | S5_adaptive_allocator | 450 | 0.0% | 57.1% | 29.3% | 4500000 | 20500 | 3535180 | -944320 | -21.1%（版混在・区間なし） | 970320 | 165.22 | -0.129 |
| TOTAL | shadow | S1_equal_5types | 855 | 0.0% | 57.4% | 34.2% | 8550000 | 131200 | 6317720 | -2101080 | -25.0%（版混在・区間なし） | 2178000 | 142.30 | -0.175 |
| TOTAL | shadow | S2_core_low_variance | 855 | 0.0% | 57.4% | 28.1% | 8550000 | 126000 | 6582300 | -1841700 | -21.9%（版混在・区間なし） | 1932150 | 117.56 | -0.186 |
| TOTAL | shadow | S3_quinella_wide_focus | 855 | 0.0% | 46.6% | 25.6% | 8550000 | 144200 | 6504070 | -1901730 | -22.6%（版混在・区間なし） | 2166270 | 225.96 | -0.100 |
| TOTAL | shadow | S4_trio_leverage | 855 | 0.0% | 56.3% | 28.6% | 8550000 | 124000 | 6453240 | -1972760 | -23.4%（版混在・区間なし） | 2129660 | 142.60 | -0.164 |
| TOTAL | shadow | S5_adaptive_allocator | 855 | 0.0% | 47.6% | 22.7% | 8550000 | 135600 | 6430290 | -1984110 | -23.6%（版混在・区間なし） | 2293510 | 173.56 | -0.134 |
| JRA | shadow | S6_equalized_win | 23 | 0.0% | 52.2% | 17.4% | 230000 | 0 | 238650 | 8650 | 3.8%（標本不足） | 70240 | 176.74 | 0.021 |
| NAR | baseline | S6_equalized_win | 406 | 0.0% | 80.8% | 58.1% | 4060000 | 4100 | 2921220 | -1134680 | -28.0%（-32.4%〜-23.4%） | 1138960 | 51.42 | -0.544 |
| NAR | shadow | S6_equalized_win | 722 | 0.0% | 76.8% | 51.3% | 7220000 | 62400 | 5468550 | -1689050 | -23.6%（版混在・区間なし） | 1765730 | 75.25 | -0.315 |
| TOTAL | baseline | S6_equalized_win | 406 | 0.0% | 80.8% | 58.1% | 4060000 | 4100 | 2921220 | -1134680 | -28.0%（-32.4%〜-23.4%） | 1138960 | 51.42 | -0.544 |
| TOTAL | shadow | S6_equalized_win | 745 | 0.0% | 76.1% | 50.3% | 7450000 | 62400 | 5707200 | -1680400 | -22.7%（版混在・区間なし） | 1765730 | 80.24 | -0.284 |

モデルID・配分版別の精算。legacyは配分版の記載がない旧記録です。

| 区分 | モデル | モデルID | 配分版 | 戦略 | 投資レース | 見送り | 的中 | トリガミ | 投資 | 返還 | 払戻 | 損益 | 純損益率・推定範囲（95%） | 最大の落ち込み | 変動幅（ポイント） | 値動きに対する成績 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| JRA | shadow | race_relative_calibrated_v4 | full_budget_v2 | S1_equal_5types | 34 | 0.0% | 38.2% | 5.9% | 340000 | 0 | 310130 | -29870 | -8.8%（標本不足） | 117860 | 201.43 | -0.044 |
| JRA | shadow | race_relative_calibrated_v4 | full_budget_v2 | S2_core_low_variance | 34 | 0.0% | 38.2% | 5.9% | 340000 | 0 | 316200 | -23800 | -7.0%（標本不足） | 84900 | 152.33 | -0.046 |
| JRA | shadow | race_relative_calibrated_v4 | full_budget_v2 | S3_quinella_wide_focus | 34 | 0.0% | 32.4% | 5.9% | 340000 | 0 | 500580 | 160580 | 47.2%（標本不足） | 123600 | 426.22 | 0.111 |
| JRA | shadow | race_relative_calibrated_v4 | full_budget_v2 | S4_trio_leverage | 34 | 0.0% | 17.6% | 8.8% | 340000 | 0 | 56200 | -283800 | -83.5%（標本不足） | 287000 | 39.04 | -2.138 |
| JRA | shadow | race_relative_calibrated_v4 | full_budget_v2 | S5_adaptive_allocator | 34 | 0.0% | 29.4% | 2.9% | 340000 | 0 | 369140 | 29140 | 8.6%（標本不足） | 120760 | 282.04 | 0.030 |
| JRA | shadow | regularized_blend_challenger_v3 | full_budget_v2 | S1_equal_5types | 2 | 0.0% | 100.0% | 100.0% | 20000 | 0 | 13600 | -6400 | -32.0%（標本不足） | 6400 | 42.43 | -0.754 |
| JRA | shadow | regularized_blend_challenger_v3 | full_budget_v2 | S2_core_low_variance | 2 | 0.0% | 100.0% | 50.0% | 20000 | 0 | 27600 | 7600 | 38.0%（標本不足） | 500 | 60.81 | 0.625 |
| JRA | shadow | regularized_blend_challenger_v3 | full_budget_v2 | S3_quinella_wide_focus | 2 | 0.0% | 50.0% | 0.0% | 20000 | 0 | 14080 | -5920 | -29.6%（標本不足） | 10000 | 99.56 | -0.297 |
| JRA | shadow | regularized_blend_challenger_v3 | full_budget_v2 | S4_trio_leverage | 2 | 0.0% | 0.0% | 0.0% | 20000 | 0 | 0 | -20000 | -100.0%（標本不足） | 20000 | 0.00 | 未計測 |
| JRA | shadow | regularized_blend_challenger_v3 | full_budget_v2 | S5_adaptive_allocator | 2 | 0.0% | 100.0% | 50.0% | 20000 | 0 | 27600 | 7600 | 38.0%（標本不足） | 500 | 60.81 | 0.625 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v2 | S1_equal_5types | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v2 | S2_core_low_variance | 450 | 0.0% | 62.2% | 28.9% | 4500000 | 4500 | 3387250 | -1108250 | -24.7%（-31.3%〜-17.4%） | 1146300 | 81.09 | -0.304 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v2 | S3_quinella_wide_focus | 450 | 0.0% | 54.9% | 26.9% | 4500000 | 25300 | 3394870 | -1079830 | -24.1%（-36.3%〜-7.5%） | 1102000 | 152.22 | -0.160 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v2 | S4_trio_leverage | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v2 | S5_adaptive_allocator | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v3 | S1_equal_5types | 450 | 0.0% | 62.2% | 33.3% | 4500000 | 10200 | 3359210 | -1130590 | -25.2%（-33.3%〜-15.5%） | 1155700 | 98.24 | -0.257 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v3 | S2_core_low_variance | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v3 | S3_quinella_wide_focus | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v3 | S4_trio_leverage | 450 | 0.0% | 62.2% | 28.7% | 4500000 | 5000 | 3484100 | -1010900 | -22.5%（-30.0%〜-14.2%） | 1057200 | 101.68 | -0.221 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v3 | S5_adaptive_allocator | 450 | 0.0% | 57.1% | 29.3% | 4500000 | 20500 | 3535180 | -944320 | -21.1%（-36.6%〜-2.5%） | 970320 | 165.22 | -0.129 |
| NAR | shadow | race_relative_calibrated_v4 | full_budget_v2 | S1_equal_5types | 22 | 0.0% | 38.5% | 7.7% | 220000 | 90000 | 131150 | 1150 | 0.9%（標本不足） | 53100 | 184.36 | 0.005 |
| NAR | shadow | race_relative_calibrated_v4 | full_budget_v2 | S2_core_low_variance | 369 | 0.0% | 60.1% | 29.6% | 3690000 | 111500 | 2660100 | -918400 | -25.7%（-35.9%〜-15.2%） | 983850 | 92.85 | -0.277 |
| NAR | shadow | race_relative_calibrated_v4 | full_budget_v2 | S3_quinella_wide_focus | 369 | 0.0% | 51.1% | 27.7% | 3690000 | 116200 | 2402480 | -1171320 | -32.8%（-44.2%〜-17.8%） | 1254220 | 110.47 | -0.298 |
| NAR | shadow | race_relative_calibrated_v4 | full_budget_v2 | S4_trio_leverage | 22 | 0.0% | 38.5% | 15.4% | 220000 | 90000 | 220040 | 90040 | 69.3%（標本不足） | 59900 | 452.86 | 0.153 |
| NAR | shadow | race_relative_calibrated_v4 | full_budget_v2 | S5_adaptive_allocator | 22 | 0.0% | 30.8% | 7.7% | 220000 | 90000 | 123850 | -6150 | -4.7%（標本不足） | 75800 | 226.43 | -0.021 |
| NAR | shadow | race_relative_calibrated_v4 | full_budget_v3 | S1_equal_5types | 347 | 0.0% | 60.9% | 35.9% | 3470000 | 22800 | 2335390 | -1111810 | -32.3%（-41.1%〜-22.7%） | 1139470 | 85.00 | -0.380 |
| NAR | shadow | race_relative_calibrated_v4 | full_budget_v3 | S2_core_low_variance | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | shadow | race_relative_calibrated_v4 | full_budget_v3 | S3_quinella_wide_focus | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | shadow | race_relative_calibrated_v4 | full_budget_v3 | S4_trio_leverage | 347 | 0.0% | 60.9% | 29.3% | 3470000 | 21000 | 2540800 | -908200 | -26.3%（-38.8%〜-10.1%） | 1023100 | 101.05 | -0.261 |
| NAR | shadow | race_relative_calibrated_v4 | full_budget_v3 | S5_adaptive_allocator | 347 | 0.0% | 51.6% | 25.2% | 3470000 | 24900 | 2224470 | -1220630 | -35.4%（-46.7%〜-23.2%） | 1273470 | 97.63 | -0.364 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v2 | S1_equal_5types | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v2 | S2_core_low_variance | 450 | 0.0% | 56.6% | 28.5% | 4500000 | 14500 | 3578400 | -907100 | -20.2%（-32.7%〜-7.6%） | 956950 | 131.69 | -0.153 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v2 | S3_quinella_wide_focus | 450 | 0.0% | 44.1% | 25.6% | 4500000 | 28000 | 3586930 | -885070 | -19.8%（-45.4%〜14.2%） | 912360 | 269.02 | -0.073 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v2 | S4_trio_leverage | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v2 | S5_adaptive_allocator | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v3 | S1_equal_5types | 450 | 0.0% | 56.6% | 35.4% | 4500000 | 18400 | 3527450 | -954150 | -21.3%（-37.9%〜-1.9%） | 992580 | 168.86 | -0.126 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v3 | S2_core_low_variance | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v3 | S3_quinella_wide_focus | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v3 | S4_trio_leverage | 450 | 0.0% | 56.6% | 30.1% | 4500000 | 13000 | 3636200 | -850800 | -19.0%（-34.7%〜-2.0%） | 1007700 | 155.54 | -0.122 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v3 | S5_adaptive_allocator | 450 | 0.0% | 46.1% | 22.5% | 4500000 | 20700 | 3685230 | -794070 | -17.7%（-38.5%〜5.2%） | 1012010 | 204.45 | -0.083 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v2 | S1_equal_5types | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v2 | S2_core_low_variance | 450 | 0.0% | 62.2% | 28.9% | 4500000 | 4500 | 3387250 | -1108250 | -24.7%（-31.3%〜-17.4%） | 1146300 | 81.09 | -0.304 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v2 | S3_quinella_wide_focus | 450 | 0.0% | 54.9% | 26.9% | 4500000 | 25300 | 3394870 | -1079830 | -24.1%（-36.3%〜-7.5%） | 1102000 | 152.22 | -0.160 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v2 | S4_trio_leverage | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v2 | S5_adaptive_allocator | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v3 | S1_equal_5types | 450 | 0.0% | 62.2% | 33.3% | 4500000 | 10200 | 3359210 | -1130590 | -25.2%（-33.3%〜-15.5%） | 1155700 | 98.24 | -0.257 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v3 | S2_core_low_variance | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v3 | S3_quinella_wide_focus | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v3 | S4_trio_leverage | 450 | 0.0% | 62.2% | 28.7% | 4500000 | 5000 | 3484100 | -1010900 | -22.5%（-30.0%〜-14.2%） | 1057200 | 101.68 | -0.221 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v3 | S5_adaptive_allocator | 450 | 0.0% | 57.1% | 29.3% | 4500000 | 20500 | 3535180 | -944320 | -21.1%（-36.6%〜-2.5%） | 970320 | 165.22 | -0.129 |
| TOTAL | shadow | race_relative_calibrated_v4 | full_budget_v2 | S1_equal_5types | 56 | 0.0% | 38.3% | 6.4% | 560000 | 90000 | 441280 | -28720 | -6.1%（標本不足） | 118660 | 194.92 | -0.031 |
| TOTAL | shadow | race_relative_calibrated_v4 | full_budget_v2 | S2_core_low_variance | 403 | 0.0% | 58.2% | 27.6% | 4030000 | 111500 | 2976300 | -942200 | -24.0%（-35.0%〜-14.1%） | 983850 | 99.28 | -0.242 |
| TOTAL | shadow | race_relative_calibrated_v4 | full_budget_v2 | S3_quinella_wide_focus | 403 | 0.0% | 49.5% | 25.8% | 4030000 | 116200 | 2903060 | -1010740 | -25.8%（-43.6%〜-0.5%） | 1263980 | 164.27 | -0.158 |
| TOTAL | shadow | race_relative_calibrated_v4 | full_budget_v2 | S4_trio_leverage | 56 | 0.0% | 23.4% | 10.6% | 560000 | 90000 | 276240 | -193760 | -41.2%（標本不足） | 311100 | 243.65 | -0.169 |
| TOTAL | shadow | race_relative_calibrated_v4 | full_budget_v2 | S5_adaptive_allocator | 56 | 0.0% | 29.8% | 4.3% | 560000 | 90000 | 492990 | 22990 | 4.9%（標本不足） | 110840 | 265.47 | 0.018 |
| TOTAL | shadow | race_relative_calibrated_v4 | full_budget_v3 | S1_equal_5types | 347 | 0.0% | 60.9% | 35.9% | 3470000 | 22800 | 2335390 | -1111810 | -32.3%（-41.1%〜-22.7%） | 1139470 | 85.00 | -0.380 |
| TOTAL | shadow | race_relative_calibrated_v4 | full_budget_v3 | S2_core_low_variance | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | shadow | race_relative_calibrated_v4 | full_budget_v3 | S3_quinella_wide_focus | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | shadow | race_relative_calibrated_v4 | full_budget_v3 | S4_trio_leverage | 347 | 0.0% | 60.9% | 29.3% | 3470000 | 21000 | 2540800 | -908200 | -26.3%（-38.8%〜-10.1%） | 1023100 | 101.05 | -0.261 |
| TOTAL | shadow | race_relative_calibrated_v4 | full_budget_v3 | S5_adaptive_allocator | 347 | 0.0% | 51.6% | 25.2% | 3470000 | 24900 | 2224470 | -1220630 | -35.4%（-46.7%〜-23.2%） | 1273470 | 97.63 | -0.364 |
| TOTAL | shadow | regularized_blend_challenger_v3 | full_budget_v2 | S1_equal_5types | 2 | 0.0% | 100.0% | 100.0% | 20000 | 0 | 13600 | -6400 | -32.0%（標本不足） | 6400 | 42.43 | -0.754 |
| TOTAL | shadow | regularized_blend_challenger_v3 | full_budget_v2 | S2_core_low_variance | 2 | 0.0% | 100.0% | 50.0% | 20000 | 0 | 27600 | 7600 | 38.0%（標本不足） | 500 | 60.81 | 0.625 |
| TOTAL | shadow | regularized_blend_challenger_v3 | full_budget_v2 | S3_quinella_wide_focus | 2 | 0.0% | 50.0% | 0.0% | 20000 | 0 | 14080 | -5920 | -29.6%（標本不足） | 10000 | 99.56 | -0.297 |
| TOTAL | shadow | regularized_blend_challenger_v3 | full_budget_v2 | S4_trio_leverage | 2 | 0.0% | 0.0% | 0.0% | 20000 | 0 | 0 | -20000 | -100.0%（標本不足） | 20000 | 0.00 | 未計測 |
| TOTAL | shadow | regularized_blend_challenger_v3 | full_budget_v2 | S5_adaptive_allocator | 2 | 0.0% | 100.0% | 50.0% | 20000 | 0 | 27600 | 7600 | 38.0%（標本不足） | 500 | 60.81 | 0.625 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v2 | S1_equal_5types | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v2 | S2_core_low_variance | 450 | 0.0% | 56.6% | 28.5% | 4500000 | 14500 | 3578400 | -907100 | -20.2%（-32.7%〜-7.6%） | 956950 | 131.69 | -0.153 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v2 | S3_quinella_wide_focus | 450 | 0.0% | 44.1% | 25.6% | 4500000 | 28000 | 3586930 | -885070 | -19.8%（-45.4%〜14.2%） | 912360 | 269.02 | -0.073 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v2 | S4_trio_leverage | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v2 | S5_adaptive_allocator | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v3 | S1_equal_5types | 450 | 0.0% | 56.6% | 35.4% | 4500000 | 18400 | 3527450 | -954150 | -21.3%（-37.9%〜-1.9%） | 992580 | 168.86 | -0.126 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v3 | S2_core_low_variance | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v3 | S3_quinella_wide_focus | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v3 | S4_trio_leverage | 450 | 0.0% | 56.6% | 30.1% | 4500000 | 13000 | 3636200 | -850800 | -19.0%（-34.7%〜-2.0%） | 1007700 | 155.54 | -0.122 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v3 | S5_adaptive_allocator | 450 | 0.0% | 46.1% | 22.5% | 4500000 | 20700 | 3685230 | -794070 | -17.7%（-38.5%〜5.2%） | 1012010 | 204.45 | -0.083 |
| JRA | shadow | race_relative_calibrated_v4 | win_odds_equalized_v1 | S6_equalized_win | 23 | 0.0% | 52.2% | 17.4% | 230000 | 0 | 238650 | 8650 | 3.8%（標本不足） | 70240 | 176.74 | 0.021 |
| NAR | baseline | race_relative_calibrated_v4 | win_odds_equalized_v1 | S6_equalized_win | 406 | 0.0% | 80.8% | 58.1% | 4060000 | 4100 | 2921220 | -1134680 | -28.0%（-32.4%〜-23.4%） | 1138960 | 51.42 | -0.544 |
| NAR | shadow | race_relative_calibrated_v4 | win_odds_equalized_v1 | S6_equalized_win | 316 | 0.0% | 82.3% | 59.5% | 3160000 | 55200 | 2478050 | -626750 | -20.2%（-29.4%〜-9.6%） | 722020 | 84.72 | -0.240 |
| NAR | shadow | strong_logistic_c010_v2 | win_odds_equalized_v1 | S6_equalized_win | 406 | 0.0% | 72.7% | 45.1% | 4060000 | 7200 | 2990500 | -1062300 | -26.2%（-32.2%〜-19.9%） | 1069050 | 67.09 | -0.391 |
| TOTAL | baseline | race_relative_calibrated_v4 | win_odds_equalized_v1 | S6_equalized_win | 406 | 0.0% | 80.8% | 58.1% | 4060000 | 4100 | 2921220 | -1134680 | -28.0%（-32.4%〜-23.4%） | 1138960 | 51.42 | -0.544 |
| TOTAL | shadow | race_relative_calibrated_v4 | win_odds_equalized_v1 | S6_equalized_win | 339 | 0.0% | 80.2% | 56.6% | 3390000 | 55200 | 2716700 | -618100 | -18.5%（-28.0%〜-8.0%） | 722020 | 93.72 | -0.199 |
| TOTAL | shadow | strong_logistic_c010_v2 | win_odds_equalized_v1 | S6_equalized_win | 406 | 0.0% | 72.7% | 45.1% | 4060000 | 7200 | 2990500 | -1062300 | -26.2%（-32.2%〜-19.9%） | 1069050 | 67.09 | -0.391 |

## 配分分析（budget_metrics）
標本不足なら勝者なし。異なるモデル・配分版は混ぜて推奨せず、運用中の配分は自動変更しません。

| 区分 | 確信度 | モデル | 候補 | 判定 | 券種構成 | 損益・注意点 | 次の検証 |
|---|---|---|---|---|---|---|---|
| JRA | all | baseline | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 同じレースとモデルで追加観測する。 |
| JRA | all | shadow | なし | mixed_cohorts | ― | モデル・配分版が混在するため合算は参考値 | モデルID・配分版別の同一レースで比較する。 |
| JRA | balanced | baseline | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 同じレースとモデルで追加観測する。 |
| JRA | balanced | shadow | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 同じレースとモデルで追加観測する。 |
| JRA | dominant | baseline | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 同じレースとモデルで追加観測する。 |
| JRA | dominant | shadow | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 同じレースとモデルで追加観測する。 |
| JRA | high_entropy | baseline | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 高エントロピー帯の全額配分で、ワイドと馬連の比率を次の別標本で比較する。 |
| JRA | high_entropy | shadow | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 高エントロピー帯の全額配分で、ワイドと馬連の比率を次の別標本で比較する。 |
| JRA | uniform_or_flat | baseline | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 高エントロピー帯の全額配分で、ワイドと馬連の比率を次の別標本で比較する。 |
| JRA | uniform_or_flat | shadow | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 高エントロピー帯の全額配分で、ワイドと馬連の比率を次の別標本で比較する。 |
| NAR | all | baseline | なし | mixed_cohorts | ― | モデル・配分版が混在するため合算は参考値 | モデルID・配分版別の同一レースで比較する。 |
| NAR | all | shadow | なし | mixed_cohorts | ― | モデル・配分版が混在するため合算は参考値 | モデルID・配分版別の同一レースで比較する。 |
| NAR | balanced | baseline | なし | mixed_cohorts | ― | モデル・配分版が混在するため合算は参考値 | モデルID・配分版別の同一レースで比較する。 |
| NAR | balanced | shadow | なし | mixed_cohorts | ― | モデル・配分版が混在するため合算は参考値 | モデルID・配分版別の同一レースで比較する。 |
| NAR | dominant | baseline | なし | mixed_cohorts | ― | モデル・配分版が混在するため合算は参考値 | モデルID・配分版別の同一レースで比較する。 |
| NAR | dominant | shadow | なし | mixed_cohorts | ― | モデル・配分版が混在するため合算は参考値 | モデルID・配分版別の同一レースで比較する。 |
| NAR | high_entropy | baseline | なし | mixed_cohorts | ― | モデル・配分版が混在するため合算は参考値 | モデルID・配分版別の同一レースで比較する。 |
| NAR | high_entropy | shadow | なし | mixed_cohorts | ― | モデル・配分版が混在するため合算は参考値 | モデルID・配分版別の同一レースで比較する。 |
| NAR | uniform_or_flat | baseline | なし | mixed_cohorts | ― | モデル・配分版が混在するため合算は参考値 | モデルID・配分版別の同一レースで比較する。 |
| NAR | uniform_or_flat | shadow | なし | mixed_cohorts | ― | モデル・配分版が混在するため合算は参考値 | モデルID・配分版別の同一レースで比較する。 |
| TOTAL | all | baseline | なし | mixed_cohorts | ― | モデル・配分版が混在するため合算は参考値 | モデルID・配分版別の同一レースで比較する。 |
| TOTAL | all | shadow | なし | mixed_cohorts | ― | モデル・配分版が混在するため合算は参考値 | モデルID・配分版別の同一レースで比較する。 |
| TOTAL | balanced | baseline | なし | mixed_cohorts | ― | モデル・配分版が混在するため合算は参考値 | モデルID・配分版別の同一レースで比較する。 |
| TOTAL | balanced | shadow | なし | mixed_cohorts | ― | モデル・配分版が混在するため合算は参考値 | モデルID・配分版別の同一レースで比較する。 |
| TOTAL | dominant | baseline | なし | mixed_cohorts | ― | モデル・配分版が混在するため合算は参考値 | モデルID・配分版別の同一レースで比較する。 |
| TOTAL | dominant | shadow | なし | mixed_cohorts | ― | モデル・配分版が混在するため合算は参考値 | モデルID・配分版別の同一レースで比較する。 |
| TOTAL | high_entropy | baseline | なし | mixed_cohorts | ― | モデル・配分版が混在するため合算は参考値 | モデルID・配分版別の同一レースで比較する。 |
| TOTAL | high_entropy | shadow | なし | mixed_cohorts | ― | モデル・配分版が混在するため合算は参考値 | モデルID・配分版別の同一レースで比較する。 |
| TOTAL | uniform_or_flat | baseline | なし | mixed_cohorts | ― | モデル・配分版が混在するため合算は参考値 | モデルID・配分版別の同一レースで比較する。 |
| TOTAL | uniform_or_flat | shadow | なし | mixed_cohorts | ― | モデル・配分版が混在するため合算は参考値 | モデルID・配分版別の同一レースで比較する。 |

モデルID・配分版別の比較は、全戦略が精算された同一レースだけを対象にします。

| 区分 | 確信度 | モデル | モデルID | 配分版 | 候補 | 判定 | 券種構成 | 損益・注意点 | 次の検証 |
|---|---|---|---|---|---|---|---|---|---|
| JRA | all | shadow | race_relative_calibrated_v4 | full_budget_v2 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 同じレースとモデルで追加観測する。 |
| JRA | all | shadow | regularized_blend_challenger_v3 | full_budget_v2 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 同じレースとモデルで追加観測する。 |
| JRA | balanced | shadow | race_relative_calibrated_v4 | full_budget_v2 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 同じレースとモデルで追加観測する。 |
| JRA | dominant | shadow | race_relative_calibrated_v4 | full_budget_v2 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 同じレースとモデルで追加観測する。 |
| JRA | high_entropy | shadow | race_relative_calibrated_v4 | full_budget_v2 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 高エントロピー帯の全額配分で、ワイドと馬連の比率を次の別標本で比較する。 |
| JRA | uniform_or_flat | shadow | regularized_blend_challenger_v3 | full_budget_v2 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 高エントロピー帯の全額配分で、ワイドと馬連の比率を次の別標本で比較する。 |
| NAR | all | baseline | race_relative_calibrated_v4 | full_budget_v2 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 同じレースとモデルで追加観測する。 |
| NAR | all | baseline | race_relative_calibrated_v4 | full_budget_v3 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 同じレースとモデルで追加観測する。 |
| NAR | all | shadow | race_relative_calibrated_v4 | full_budget_v2 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 同じレースとモデルで追加観測する。 |
| NAR | all | shadow | race_relative_calibrated_v4 | full_budget_v3 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 同じレースとモデルで追加観測する。 |
| NAR | all | shadow | strong_logistic_c010_v2 | full_budget_v2 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 同じレースとモデルで追加観測する。 |
| NAR | all | shadow | strong_logistic_c010_v2 | full_budget_v3 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 同じレースとモデルで追加観測する。 |
| NAR | balanced | baseline | race_relative_calibrated_v4 | full_budget_v2 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 同じレースとモデルで追加観測する。 |
| NAR | balanced | baseline | race_relative_calibrated_v4 | full_budget_v3 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 同じレースとモデルで追加観測する。 |
| NAR | balanced | shadow | race_relative_calibrated_v4 | full_budget_v2 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 同じレースとモデルで追加観測する。 |
| NAR | balanced | shadow | race_relative_calibrated_v4 | full_budget_v3 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 同じレースとモデルで追加観測する。 |
| NAR | balanced | shadow | strong_logistic_c010_v2 | full_budget_v2 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 同じレースとモデルで追加観測する。 |
| NAR | balanced | shadow | strong_logistic_c010_v2 | full_budget_v3 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 同じレースとモデルで追加観測する。 |
| NAR | dominant | baseline | race_relative_calibrated_v4 | full_budget_v2 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 同じレースとモデルで追加観測する。 |
| NAR | dominant | baseline | race_relative_calibrated_v4 | full_budget_v3 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 同じレースとモデルで追加観測する。 |
| NAR | dominant | shadow | race_relative_calibrated_v4 | full_budget_v2 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 同じレースとモデルで追加観測する。 |
| NAR | dominant | shadow | race_relative_calibrated_v4 | full_budget_v3 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 同じレースとモデルで追加観測する。 |
| NAR | dominant | shadow | strong_logistic_c010_v2 | full_budget_v2 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 同じレースとモデルで追加観測する。 |
| NAR | dominant | shadow | strong_logistic_c010_v2 | full_budget_v3 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 同じレースとモデルで追加観測する。 |
| NAR | high_entropy | baseline | race_relative_calibrated_v4 | full_budget_v2 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 高エントロピー帯の全額配分で、ワイドと馬連の比率を次の別標本で比較する。 |
| NAR | high_entropy | baseline | race_relative_calibrated_v4 | full_budget_v3 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 高エントロピー帯の全額配分で、ワイドと馬連の比率を次の別標本で比較する。 |
| NAR | high_entropy | shadow | race_relative_calibrated_v4 | full_budget_v2 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 高エントロピー帯の全額配分で、ワイドと馬連の比率を次の別標本で比較する。 |
| NAR | high_entropy | shadow | race_relative_calibrated_v4 | full_budget_v3 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 高エントロピー帯の全額配分で、ワイドと馬連の比率を次の別標本で比較する。 |
| NAR | high_entropy | shadow | strong_logistic_c010_v2 | full_budget_v2 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 高エントロピー帯の全額配分で、ワイドと馬連の比率を次の別標本で比較する。 |
| NAR | high_entropy | shadow | strong_logistic_c010_v2 | full_budget_v3 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 高エントロピー帯の全額配分で、ワイドと馬連の比率を次の別標本で比較する。 |
| NAR | uniform_or_flat | baseline | race_relative_calibrated_v4 | full_budget_v2 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 高エントロピー帯の全額配分で、ワイドと馬連の比率を次の別標本で比較する。 |
| NAR | uniform_or_flat | baseline | race_relative_calibrated_v4 | full_budget_v3 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 高エントロピー帯の全額配分で、ワイドと馬連の比率を次の別標本で比較する。 |
| NAR | uniform_or_flat | shadow | race_relative_calibrated_v4 | full_budget_v2 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 高エントロピー帯の全額配分で、ワイドと馬連の比率を次の別標本で比較する。 |
| NAR | uniform_or_flat | shadow | race_relative_calibrated_v4 | full_budget_v3 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 高エントロピー帯の全額配分で、ワイドと馬連の比率を次の別標本で比較する。 |
| NAR | uniform_or_flat | shadow | strong_logistic_c010_v2 | full_budget_v2 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 高エントロピー帯の全額配分で、ワイドと馬連の比率を次の別標本で比較する。 |
| NAR | uniform_or_flat | shadow | strong_logistic_c010_v2 | full_budget_v3 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 高エントロピー帯の全額配分で、ワイドと馬連の比率を次の別標本で比較する。 |
| TOTAL | all | baseline | race_relative_calibrated_v4 | full_budget_v2 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 同じレースとモデルで追加観測する。 |
| TOTAL | all | baseline | race_relative_calibrated_v4 | full_budget_v3 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 同じレースとモデルで追加観測する。 |
| TOTAL | all | shadow | race_relative_calibrated_v4 | full_budget_v2 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 同じレースとモデルで追加観測する。 |
| TOTAL | all | shadow | race_relative_calibrated_v4 | full_budget_v3 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 同じレースとモデルで追加観測する。 |
| TOTAL | all | shadow | regularized_blend_challenger_v3 | full_budget_v2 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 同じレースとモデルで追加観測する。 |
| TOTAL | all | shadow | strong_logistic_c010_v2 | full_budget_v2 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 同じレースとモデルで追加観測する。 |
| TOTAL | all | shadow | strong_logistic_c010_v2 | full_budget_v3 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 同じレースとモデルで追加観測する。 |
| TOTAL | balanced | baseline | race_relative_calibrated_v4 | full_budget_v2 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 同じレースとモデルで追加観測する。 |
| TOTAL | balanced | baseline | race_relative_calibrated_v4 | full_budget_v3 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 同じレースとモデルで追加観測する。 |
| TOTAL | balanced | shadow | race_relative_calibrated_v4 | full_budget_v2 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 同じレースとモデルで追加観測する。 |
| TOTAL | balanced | shadow | race_relative_calibrated_v4 | full_budget_v3 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 同じレースとモデルで追加観測する。 |
| TOTAL | balanced | shadow | strong_logistic_c010_v2 | full_budget_v2 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 同じレースとモデルで追加観測する。 |
| TOTAL | balanced | shadow | strong_logistic_c010_v2 | full_budget_v3 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 同じレースとモデルで追加観測する。 |
| TOTAL | dominant | baseline | race_relative_calibrated_v4 | full_budget_v2 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 同じレースとモデルで追加観測する。 |
| TOTAL | dominant | baseline | race_relative_calibrated_v4 | full_budget_v3 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 同じレースとモデルで追加観測する。 |
| TOTAL | dominant | shadow | race_relative_calibrated_v4 | full_budget_v2 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 同じレースとモデルで追加観測する。 |
| TOTAL | dominant | shadow | race_relative_calibrated_v4 | full_budget_v3 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 同じレースとモデルで追加観測する。 |
| TOTAL | dominant | shadow | strong_logistic_c010_v2 | full_budget_v2 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 同じレースとモデルで追加観測する。 |
| TOTAL | dominant | shadow | strong_logistic_c010_v2 | full_budget_v3 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 同じレースとモデルで追加観測する。 |
| TOTAL | high_entropy | baseline | race_relative_calibrated_v4 | full_budget_v2 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 高エントロピー帯の全額配分で、ワイドと馬連の比率を次の別標本で比較する。 |
| TOTAL | high_entropy | baseline | race_relative_calibrated_v4 | full_budget_v3 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 高エントロピー帯の全額配分で、ワイドと馬連の比率を次の別標本で比較する。 |
| TOTAL | high_entropy | shadow | race_relative_calibrated_v4 | full_budget_v2 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 高エントロピー帯の全額配分で、ワイドと馬連の比率を次の別標本で比較する。 |
| TOTAL | high_entropy | shadow | race_relative_calibrated_v4 | full_budget_v3 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 高エントロピー帯の全額配分で、ワイドと馬連の比率を次の別標本で比較する。 |
| TOTAL | high_entropy | shadow | strong_logistic_c010_v2 | full_budget_v2 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 高エントロピー帯の全額配分で、ワイドと馬連の比率を次の別標本で比較する。 |
| TOTAL | high_entropy | shadow | strong_logistic_c010_v2 | full_budget_v3 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 高エントロピー帯の全額配分で、ワイドと馬連の比率を次の別標本で比較する。 |
| TOTAL | uniform_or_flat | baseline | race_relative_calibrated_v4 | full_budget_v2 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 高エントロピー帯の全額配分で、ワイドと馬連の比率を次の別標本で比較する。 |
| TOTAL | uniform_or_flat | baseline | race_relative_calibrated_v4 | full_budget_v3 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 高エントロピー帯の全額配分で、ワイドと馬連の比率を次の別標本で比較する。 |
| TOTAL | uniform_or_flat | shadow | race_relative_calibrated_v4 | full_budget_v2 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 高エントロピー帯の全額配分で、ワイドと馬連の比率を次の別標本で比較する。 |
| TOTAL | uniform_or_flat | shadow | race_relative_calibrated_v4 | full_budget_v3 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 高エントロピー帯の全額配分で、ワイドと馬連の比率を次の別標本で比較する。 |
| TOTAL | uniform_or_flat | shadow | regularized_blend_challenger_v3 | full_budget_v2 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 高エントロピー帯の全額配分で、ワイドと馬連の比率を次の別標本で比較する。 |
| TOTAL | uniform_or_flat | shadow | strong_logistic_c010_v2 | full_budget_v2 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 高エントロピー帯の全額配分で、ワイドと馬連の比率を次の別標本で比較する。 |
| TOTAL | uniform_or_flat | shadow | strong_logistic_c010_v2 | full_budget_v3 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 高エントロピー帯の全額配分で、ワイドと馬連の比率を次の別標本で比較する。 |

## 固定100円の比較用集計（1万円戦略とは別）
公開対象に残ったモデル別の仮想成績。モデルごとに対象レース数が異なります。
純損益率＝純損益÷（投資−返還）。的中率は全額返還レースを除く。払戻と返還は別表示。

| 区分 | 役割 | モデル | 券種 | 件数 | 的中 | 的中率 | 投資 | 返還 | 払戻 | 純損益 | 純損益率 | 最大の落ち込み |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| JRA | shadow | race_relative_calibrated_v4 | 複勝 | 34 | 13 | 38.2% | 3400 | 0 | 2710 | -690 | -20.3% | 950 |
| JRA | shadow | race_relative_calibrated_v4 | 馬連 | 34 | 5 | 14.7% | 10200 | 0 | 17100 | 6900 | 67.6% | 5060 |
| JRA | shadow | race_relative_calibrated_v4 | 三連複 | 34 | 0 | 0.0% | 10200 | 0 | 0 | -10200 | -100.0% | 10200 |
| JRA | shadow | race_relative_calibrated_v4 | ワイド | 34 | 6 | 17.6% | 6800 | 0 | 8300 | 1500 | 22.1% | 2440 |
| JRA | shadow | race_relative_calibrated_v4 | 単勝 | 34 | 6 | 17.6% | 3400 | 0 | 2810 | -590 | -17.4% | 2000 |
| JRA | shadow | regularized_blend_challenger_v3 | 複勝 | 2 | 2 | 100.0% | 200 | 0 | 360 | 160 | 80.0% | 0 |
| JRA | shadow | regularized_blend_challenger_v3 | 馬連 | 2 | 0 | 0.0% | 600 | 0 | 0 | -600 | -100.0% | 600 |
| JRA | shadow | regularized_blend_challenger_v3 | 三連複 | 2 | 0 | 0.0% | 600 | 0 | 0 | -600 | -100.0% | 600 |
| JRA | shadow | regularized_blend_challenger_v3 | ワイド | 2 | 1 | 50.0% | 400 | 0 | 640 | 240 | 60.0% | 200 |
| JRA | shadow | regularized_blend_challenger_v3 | 単勝 | 2 | 0 | 0.0% | 200 | 0 | 0 | -200 | -100.0% | 200 |
| NAR | baseline | race_relative_calibrated_v4 | 複勝 | 450 | 278 | 61.8% | 45000 | 0 | 36180 | -8820 | -19.6% | 9340 |
| NAR | baseline | race_relative_calibrated_v4 | 馬連 | 450 | 161 | 35.8% | 135000 | 900 | 104590 | -29510 | -22.0% | 32630 |
| NAR | baseline | race_relative_calibrated_v4 | 三連複 | 450 | 101 | 22.5% | 135000 | 1600 | 85270 | -48130 | -36.1% | 57040 |
| NAR | baseline | race_relative_calibrated_v4 | ワイド | 450 | 217 | 48.2% | 90000 | 300 | 65990 | -23710 | -26.4% | 24820 |
| NAR | baseline | race_relative_calibrated_v4 | 単勝 | 450 | 133 | 29.6% | 45000 | 0 | 29420 | -15580 | -34.6% | 16200 |
| NAR | shadow | race_relative_calibrated_v4 | 複勝 | 369 | 213 | 59.5% | 36900 | 1100 | 29180 | -6620 | -18.5% | 7560 |
| NAR | shadow | race_relative_calibrated_v4 | 馬連 | 369 | 101 | 28.2% | 110700 | 3500 | 59990 | -47210 | -44.0% | 50860 |
| NAR | shadow | race_relative_calibrated_v4 | 三連複 | 369 | 65 | 18.2% | 110700 | 3800 | 61390 | -45510 | -42.6% | 45510 |
| NAR | shadow | race_relative_calibrated_v4 | ワイド | 369 | 146 | 40.8% | 73800 | 2300 | 52300 | -19200 | -26.9% | 22510 |
| NAR | shadow | race_relative_calibrated_v4 | 単勝 | 369 | 108 | 30.2% | 36900 | 1100 | 20830 | -14970 | -41.8% | 15140 |
| NAR | shadow | strong_logistic_c010_v2 | 複勝 | 450 | 251 | 55.9% | 45000 | 100 | 38560 | -6340 | -14.1% | 6810 |
| NAR | shadow | strong_logistic_c010_v2 | 馬連 | 450 | 109 | 24.3% | 135000 | 900 | 106340 | -27760 | -20.7% | 31950 |
| NAR | shadow | strong_logistic_c010_v2 | 三連複 | 450 | 65 | 14.5% | 135000 | 1400 | 84820 | -48780 | -36.5% | 49310 |
| NAR | shadow | strong_logistic_c010_v2 | ワイド | 450 | 164 | 36.5% | 90000 | 500 | 72440 | -17060 | -19.1% | 23030 |
| NAR | shadow | strong_logistic_c010_v2 | 単勝 | 450 | 94 | 20.9% | 45000 | 100 | 28190 | -16710 | -37.2% | 16710 |
| TOTAL | baseline | race_relative_calibrated_v4 | 複勝 | 450 | 278 | 61.8% | 45000 | 0 | 36180 | -8820 | -19.6% | 9340 |
| TOTAL | baseline | race_relative_calibrated_v4 | 馬連 | 450 | 161 | 35.8% | 135000 | 900 | 104590 | -29510 | -22.0% | 32630 |
| TOTAL | baseline | race_relative_calibrated_v4 | 三連複 | 450 | 101 | 22.5% | 135000 | 1600 | 85270 | -48130 | -36.1% | 57040 |
| TOTAL | baseline | race_relative_calibrated_v4 | ワイド | 450 | 217 | 48.2% | 90000 | 300 | 65990 | -23710 | -26.4% | 24820 |
| TOTAL | baseline | race_relative_calibrated_v4 | 単勝 | 450 | 133 | 29.6% | 45000 | 0 | 29420 | -15580 | -34.6% | 16200 |
| TOTAL | shadow | race_relative_calibrated_v4 | 複勝 | 403 | 226 | 57.7% | 40300 | 1100 | 31890 | -7310 | -18.6% | 7560 |
| TOTAL | shadow | race_relative_calibrated_v4 | 馬連 | 403 | 106 | 27.0% | 120900 | 3500 | 77090 | -40310 | -34.3% | 51760 |
| TOTAL | shadow | race_relative_calibrated_v4 | 三連複 | 403 | 65 | 16.6% | 120900 | 3800 | 61390 | -55710 | -47.6% | 55710 |
| TOTAL | shadow | race_relative_calibrated_v4 | ワイド | 403 | 152 | 38.8% | 80600 | 2300 | 60600 | -17700 | -22.6% | 22510 |
| TOTAL | shadow | race_relative_calibrated_v4 | 単勝 | 403 | 114 | 29.1% | 40300 | 1100 | 23640 | -15560 | -39.7% | 15860 |
| TOTAL | shadow | regularized_blend_challenger_v3 | 複勝 | 2 | 2 | 100.0% | 200 | 0 | 360 | 160 | 80.0% | 0 |
| TOTAL | shadow | regularized_blend_challenger_v3 | 馬連 | 2 | 0 | 0.0% | 600 | 0 | 0 | -600 | -100.0% | 600 |
| TOTAL | shadow | regularized_blend_challenger_v3 | 三連複 | 2 | 0 | 0.0% | 600 | 0 | 0 | -600 | -100.0% | 600 |
| TOTAL | shadow | regularized_blend_challenger_v3 | ワイド | 2 | 1 | 50.0% | 400 | 0 | 640 | 240 | 60.0% | 200 |
| TOTAL | shadow | regularized_blend_challenger_v3 | 単勝 | 2 | 0 | 0.0% | 200 | 0 | 0 | -200 | -100.0% | 200 |
| TOTAL | shadow | strong_logistic_c010_v2 | 複勝 | 450 | 251 | 55.9% | 45000 | 100 | 38560 | -6340 | -14.1% | 6810 |
| TOTAL | shadow | strong_logistic_c010_v2 | 馬連 | 450 | 109 | 24.3% | 135000 | 900 | 106340 | -27760 | -20.7% | 31950 |
| TOTAL | shadow | strong_logistic_c010_v2 | 三連複 | 450 | 65 | 14.5% | 135000 | 1400 | 84820 | -48780 | -36.5% | 49310 |
| TOTAL | shadow | strong_logistic_c010_v2 | ワイド | 450 | 164 | 36.5% | 90000 | 500 | 72440 | -17060 | -19.1% | 23030 |
| TOTAL | shadow | strong_logistic_c010_v2 | 単勝 | 450 | 94 | 20.9% | 45000 | 100 | 28190 | -16710 | -37.2% | 16710 |

## 直近の精算（20レースまで）

| 発走 | レース | モデル | 戦略 | 印 | 確定上位 | 的中券種 | 投資 | 返還 | 払戻 | 純損益 |
|---|---|---|---|---|---|---|---|---|---|---|
| 12-27 10:30 | NAR nar-20261227-11-01 | race_relative_calibrated_v4 | S1_equal_5types | ◎5 ブライトベリル 27.1% / ○8 ガーデンバイザベイ 21.8% / ▲6 メイショウアユカゼ 18.1% / △9 エイシンウィゾール 12.3% / ★3 グロー 5.6% | 1着:5番／2着:9番／3着:4番 | 単勝／複勝／馬連 | 10000 | 0 | 11260 | 1260 |
| 12-27 10:30 | NAR nar-20261227-11-01 | race_relative_calibrated_v4 | S2_core_low_variance | ◎5 ブライトベリル 27.1% / ○8 ガーデンバイザベイ 21.8% / ▲6 メイショウアユカゼ 18.1% / △9 エイシンウィゾール 12.3% / ★3 グロー 5.6% | 1着:5番／2着:9番／3着:4番 | 複勝／単勝 | 10000 | 0 | 9900 | -100 |
| 12-27 10:30 | NAR nar-20261227-11-01 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎5 ブライトベリル 27.1% / ○8 ガーデンバイザベイ 21.8% / ▲6 メイショウアユカゼ 18.1% / △9 エイシンウィゾール 12.3% / ★3 グロー 5.6% | 1着:5番／2着:9番／3着:4番 | 馬連／ワイド | 10000 | 0 | 10590 | 590 |
| 12-27 10:30 | NAR nar-20261227-11-01 | race_relative_calibrated_v4 | S4_trio_leverage | ◎5 ブライトベリル 27.1% / ○8 ガーデンバイザベイ 21.8% / ▲6 メイショウアユカゼ 18.1% / △9 エイシンウィゾール 12.3% / ★3 グロー 5.6% | 1着:5番／2着:9番／3着:4番 | 単勝／複勝 | 10000 | 0 | 8600 | -1400 |
| 12-27 10:30 | NAR nar-20261227-11-01 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎5 ブライトベリル 27.1% / ○8 ガーデンバイザベイ 21.8% / ▲6 メイショウアユカゼ 18.1% / △9 エイシンウィゾール 12.3% / ★3 グロー 5.6% | 1着:5番／2着:9番／3着:4番 | ワイド／馬連 | 10000 | 0 | 10590 | 590 |
| 12-27 10:30 | NAR nar-20261227-11-01 | strong_logistic_c010_v2 | S1_equal_5types | ◎7 ヨツバミッチー 13.1% / ○5 ブライトベリル 12.1% / ▲3 グロー 10.4% / △6 メイショウアユカゼ 10.3% / ★9 エイシンウィゾール 10.2% | 1着:5番／2着:9番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 10:30 | NAR nar-20261227-11-01 | strong_logistic_c010_v2 | S2_core_low_variance | ◎7 ヨツバミッチー 13.1% / ○5 ブライトベリル 12.1% / ▲3 グロー 10.4% / △6 メイショウアユカゼ 10.3% / ★9 エイシンウィゾール 10.2% | 1着:5番／2着:9番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 10:30 | NAR nar-20261227-11-01 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎7 ヨツバミッチー 13.1% / ○5 ブライトベリル 12.1% / ▲3 グロー 10.4% / △6 メイショウアユカゼ 10.3% / ★9 エイシンウィゾール 10.2% | 1着:5番／2着:9番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 10:30 | NAR nar-20261227-11-01 | strong_logistic_c010_v2 | S4_trio_leverage | ◎7 ヨツバミッチー 13.1% / ○5 ブライトベリル 12.1% / ▲3 グロー 10.4% / △6 メイショウアユカゼ 10.3% / ★9 エイシンウィゾール 10.2% | 1着:5番／2着:9番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 10:30 | NAR nar-20261227-11-01 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎7 ヨツバミッチー 13.1% / ○5 ブライトベリル 12.1% / ▲3 グロー 10.4% / △6 メイショウアユカゼ 10.3% / ★9 エイシンウィゾール 10.2% | 1着:5番／2着:9番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 20:50 | NAR nar-20261226-31-12 | race_relative_calibrated_v4 | S1_equal_5types | ◎7 シティオブロンドン 18.7% / ○6 ロードイモータル 10.8% / ▲10 グランパリッシュ 10.2% / △12 タイガーワゴン 9.9% / ★8 フォルベルール 9.6% | 1着:5番／2着:9番／3着:7番 | 複勝 | 10000 | 0 | 11700 | 1700 |
| 12-26 20:50 | NAR nar-20261226-31-12 | race_relative_calibrated_v4 | S2_core_low_variance | ◎7 シティオブロンドン 18.7% / ○6 ロードイモータル 10.8% / ▲10 グランパリッシュ 10.2% / △12 タイガーワゴン 9.9% / ★8 フォルベルール 9.6% | 1着:5番／2着:9番／3着:7番 | 複勝 | 10000 | 0 | 19500 | 9500 |
| 12-26 20:50 | NAR nar-20261226-31-12 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎7 シティオブロンドン 18.7% / ○6 ロードイモータル 10.8% / ▲10 グランパリッシュ 10.2% / △12 タイガーワゴン 9.9% / ★8 フォルベルール 9.6% | 1着:5番／2着:9番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 20:50 | NAR nar-20261226-31-12 | race_relative_calibrated_v4 | S4_trio_leverage | ◎7 シティオブロンドン 18.7% / ○6 ロードイモータル 10.8% / ▲10 グランパリッシュ 10.2% / △12 タイガーワゴン 9.9% / ★8 フォルベルール 9.6% | 1着:5番／2着:9番／3着:7番 | 複勝 | 10000 | 0 | 15600 | 5600 |
| 12-26 20:50 | NAR nar-20261226-31-12 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎7 シティオブロンドン 18.7% / ○6 ロードイモータル 10.8% / ▲10 グランパリッシュ 10.2% / △12 タイガーワゴン 9.9% / ★8 フォルベルール 9.6% | 1着:5番／2着:9番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 20:50 | NAR nar-20261226-31-12 | race_relative_calibrated_v4 | S6_equalized_win | ◎7 シティオブロンドン 18.7% / ○6 ロードイモータル 10.8% / ▲10 グランパリッシュ 10.2% / △12 タイガーワゴン 9.9% / ★8 フォルベルール 9.6% | 1着:5番／2着:9番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 20:50 | NAR nar-20261226-31-12 | strong_logistic_c010_v2 | S1_equal_5types | ◎12 タイガーワゴン 14.7% / ○8 フォルベルール 12.6% / ▲7 シティオブロンドン 11.7% / △6 ロードイモータル 10.3% / ★1 ジョウショーボビー 8.2% | 1着:5番／2着:9番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 20:50 | NAR nar-20261226-31-12 | strong_logistic_c010_v2 | S2_core_low_variance | ◎12 タイガーワゴン 14.7% / ○8 フォルベルール 12.6% / ▲7 シティオブロンドン 11.7% / △6 ロードイモータル 10.3% / ★1 ジョウショーボビー 8.2% | 1着:5番／2着:9番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 20:50 | NAR nar-20261226-31-12 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎12 タイガーワゴン 14.7% / ○8 フォルベルール 12.6% / ▲7 シティオブロンドン 11.7% / △6 ロードイモータル 10.3% / ★1 ジョウショーボビー 8.2% | 1着:5番／2着:9番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 20:50 | NAR nar-20261226-31-12 | strong_logistic_c010_v2 | S4_trio_leverage | ◎12 タイガーワゴン 14.7% / ○8 フォルベルール 12.6% / ▲7 シティオブロンドン 11.7% / △6 ロードイモータル 10.3% / ★1 ジョウショーボビー 8.2% | 1着:5番／2着:9番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 20:50 | NAR nar-20261226-31-12 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎12 タイガーワゴン 14.7% / ○8 フォルベルール 12.6% / ▲7 シティオブロンドン 11.7% / △6 ロードイモータル 10.3% / ★1 ジョウショーボビー 8.2% | 1着:5番／2着:9番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 20:50 | NAR nar-20261226-31-12 | strong_logistic_c010_v2 | S6_equalized_win | ◎12 タイガーワゴン 14.7% / ○8 フォルベルール 12.6% / ▲7 シティオブロンドン 11.7% / △6 ロードイモータル 10.3% / ★1 ジョウショーボビー 8.2% | 1着:5番／2着:9番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 20:40 | NAR nar-20261226-32-12 | race_relative_calibrated_v4 | S1_equal_5types | ◎7 グリュイエール 44.3% / ○3 アマイクチヅケ 14.6% / ▲10 スタークルージング 14.5% / △4 エイヨーニニギ 6.8% / ★1 エスケーダンディ 6.2% | 1着:7番／2着:10番／3着:2番 | 単勝／複勝／馬連／ワイド | 10000 | 0 | 10170 | 170 |
| 12-26 20:40 | NAR nar-20261226-32-12 | race_relative_calibrated_v4 | S2_core_low_variance | ◎7 グリュイエール 44.3% / ○3 アマイクチヅケ 14.6% / ▲10 スタークルージング 14.5% / △4 エイヨーニニギ 6.8% / ★1 エスケーダンディ 6.2% | 1着:7番／2着:10番／3着:2番 | 複勝／単勝／ワイド | 10000 | 0 | 10900 | 900 |
| 12-26 20:40 | NAR nar-20261226-32-12 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎7 グリュイエール 44.3% / ○3 アマイクチヅケ 14.6% / ▲10 スタークルージング 14.5% / △4 エイヨーニニギ 6.8% / ★1 エスケーダンディ 6.2% | 1着:7番／2着:10番／3着:2番 | 馬連／ワイド | 10000 | 0 | 7200 | -2800 |
| 12-26 20:40 | NAR nar-20261226-32-12 | race_relative_calibrated_v4 | S4_trio_leverage | ◎7 グリュイエール 44.3% / ○3 アマイクチヅケ 14.6% / ▲10 スタークルージング 14.5% / △4 エイヨーニニギ 6.8% / ★1 エスケーダンディ 6.2% | 1着:7番／2着:10番／3着:2番 | 単勝／複勝／ワイド | 10000 | 0 | 9000 | -1000 |
| 12-26 20:40 | NAR nar-20261226-32-12 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎7 グリュイエール 44.3% / ○3 アマイクチヅケ 14.6% / ▲10 スタークルージング 14.5% / △4 エイヨーニニギ 6.8% / ★1 エスケーダンディ 6.2% | 1着:7番／2着:10番／3着:2番 | 単勝／馬連／複勝 | 10000 | 0 | 12220 | 2220 |
| 12-26 20:40 | NAR nar-20261226-32-12 | race_relative_calibrated_v4 | S6_equalized_win | ◎7 グリュイエール 44.3% / ○3 アマイクチヅケ 14.6% / ▲10 スタークルージング 14.5% / △4 エイヨーニニギ 6.8% / ★1 エスケーダンディ 6.2% | 1着:7番／2着:10番／3着:2番 | 単勝 | 10000 | 0 | 6300 | -3700 |
| 12-26 20:40 | NAR nar-20261226-32-12 | strong_logistic_c010_v2 | S1_equal_5types | ◎7 グリュイエール 26.1% / ○4 エイヨーニニギ 9.1% / ▲1 エスケーダンディ 8.3% / △10 スタークルージング 8.1% / ★3 アマイクチヅケ 7.9% | 1着:7番／2着:10番／3着:2番 | 単勝／複勝／馬連 | 10000 | 0 | 7560 | -2440 |
| 12-26 20:40 | NAR nar-20261226-32-12 | strong_logistic_c010_v2 | S2_core_low_variance | ◎7 グリュイエール 26.1% / ○4 エイヨーニニギ 9.1% / ▲1 エスケーダンディ 8.3% / △10 スタークルージング 8.1% / ★3 アマイクチヅケ 7.9% | 1着:7番／2着:10番／3着:2番 | 複勝／単勝 | 10000 | 0 | 8500 | -1500 |
| 12-26 20:40 | NAR nar-20261226-32-12 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎7 グリュイエール 26.1% / ○4 エイヨーニニギ 9.1% / ▲1 エスケーダンディ 8.3% / △10 スタークルージング 8.1% / ★3 アマイクチヅケ 7.9% | 1着:7番／2着:10番／3着:2番 | 馬連／ワイド | 10000 | 0 | 5770 | -4230 |
| 12-26 20:40 | NAR nar-20261226-32-12 | strong_logistic_c010_v2 | S4_trio_leverage | ◎7 グリュイエール 26.1% / ○4 エイヨーニニギ 9.1% / ▲1 エスケーダンディ 8.3% / △10 スタークルージング 8.1% / ★3 アマイクチヅケ 7.9% | 1着:7番／2着:10番／3着:2番 | 単勝／複勝 | 10000 | 0 | 7400 | -2600 |
| 12-26 20:40 | NAR nar-20261226-32-12 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎7 グリュイエール 26.1% / ○4 エイヨーニニギ 9.1% / ▲1 エスケーダンディ 8.3% / △10 スタークルージング 8.1% / ★3 アマイクチヅケ 7.9% | 1着:7番／2着:10番／3着:2番 | 馬連 | 10000 | 0 | 1260 | -8740 |
| 12-26 20:40 | NAR nar-20261226-32-12 | strong_logistic_c010_v2 | S6_equalized_win | ◎7 グリュイエール 26.1% / ○4 エイヨーニニギ 9.1% / ▲1 エスケーダンディ 8.3% / △10 スタークルージング 8.1% / ★3 アマイクチヅケ 7.9% | 1着:7番／2着:10番／3着:2番 | 単勝 | 10000 | 0 | 6300 | -3700 |
| 12-26 20:20 | NAR nar-20261226-31-11 | race_relative_calibrated_v4 | S1_equal_5types | ◎10 クレド 22.8% / ○9 ストリンジェンド 17.7% / ▲2 トゥルーナイト 10.2% / △7 ウィンダミア 9.7% / ★12 クリフハンガー 7.2% | 1着:10番／2着:11番／3着:9番 | 単勝／複勝／ワイド | 10000 | 0 | 11650 | 1650 |
| 12-26 20:20 | NAR nar-20261226-31-11 | race_relative_calibrated_v4 | S2_core_low_variance | ◎10 クレド 22.8% / ○9 ストリンジェンド 17.7% / ▲2 トゥルーナイト 10.2% / △7 ウィンダミア 9.7% / ★12 クリフハンガー 7.2% | 1着:10番／2着:11番／3着:9番 | 複勝／単勝／ワイド | 10000 | 0 | 14450 | 4450 |
| 12-26 20:20 | NAR nar-20261226-31-11 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎10 クレド 22.8% / ○9 ストリンジェンド 17.7% / ▲2 トゥルーナイト 10.2% / △7 ウィンダミア 9.7% / ★12 クリフハンガー 7.2% | 1着:10番／2着:11番／3着:9番 | ワイド | 10000 | 0 | 5130 | -4870 |
| 12-26 20:20 | NAR nar-20261226-31-11 | race_relative_calibrated_v4 | S4_trio_leverage | ◎10 クレド 22.8% / ○9 ストリンジェンド 17.7% / ▲2 トゥルーナイト 10.2% / △7 ウィンダミア 9.7% / ★12 クリフハンガー 7.2% | 1着:10番／2着:11番／3着:9番 | 単勝／複勝／ワイド | 10000 | 0 | 15900 | 5900 |
| 12-26 20:20 | NAR nar-20261226-31-11 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎10 クレド 22.8% / ○9 ストリンジェンド 17.7% / ▲2 トゥルーナイト 10.2% / △7 ウィンダミア 9.7% / ★12 クリフハンガー 7.2% | 1着:10番／2着:11番／3着:9番 | ワイド | 10000 | 0 | 9500 | -500 |
| 12-26 20:20 | NAR nar-20261226-31-11 | strong_logistic_c010_v2 | S1_equal_5types | ◎9 ストリンジェンド 16.8% / ○10 クレド 14.2% / ▲2 トゥルーナイト 10.9% / △11 ハイクライテリア 10.3% / ★7 ウィンダミア 9.7% | 1着:10番／2着:11番／3着:9番 | 複勝／ワイド | 10000 | 0 | 7350 | -2650 |
| 12-26 20:20 | NAR nar-20261226-31-11 | strong_logistic_c010_v2 | S2_core_low_variance | ◎9 ストリンジェンド 16.8% / ○10 クレド 14.2% / ▲2 トゥルーナイト 10.9% / △11 ハイクライテリア 10.3% / ★7 ウィンダミア 9.7% | 1着:10番／2着:11番／3着:9番 | 複勝／ワイド | 10000 | 0 | 10350 | 350 |
| 12-26 20:20 | NAR nar-20261226-31-11 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎9 ストリンジェンド 16.8% / ○10 クレド 14.2% / ▲2 トゥルーナイト 10.9% / △11 ハイクライテリア 10.3% / ★7 ウィンダミア 9.7% | 1着:10番／2着:11番／3着:9番 | ワイド | 10000 | 0 | 12120 | 2120 |
| 12-26 20:20 | NAR nar-20261226-31-11 | strong_logistic_c010_v2 | S4_trio_leverage | ◎9 ストリンジェンド 16.8% / ○10 クレド 14.2% / ▲2 トゥルーナイト 10.9% / △11 ハイクライテリア 10.3% / ★7 ウィンダミア 9.7% | 1着:10番／2着:11番／3着:9番 | 複勝／ワイド | 10000 | 0 | 11700 | 1700 |
| 12-26 20:20 | NAR nar-20261226-31-11 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎9 ストリンジェンド 16.8% / ○10 クレド 14.2% / ▲2 トゥルーナイト 10.9% / △11 ハイクライテリア 10.3% / ★7 ウィンダミア 9.7% | 1着:10番／2着:11番／3着:9番 | 複勝／ワイド | 10000 | 0 | 12230 | 2230 |
| 12-26 20:10 | NAR nar-20261226-32-11 | race_relative_calibrated_v4 | S1_equal_5types | ◎7 テイエムヒショウ 34.9% / ○4 テイエムダイタカ 25.8% / ▲9 デジタルサイオン 24.0% / △5 エスシーアルベル 5.5% / ★3 ドンカポノ 4.2% | 1着:1番／2着:4番／3着:7番 | 複勝／ワイド | 10000 | 0 | 6600 | -3400 |
| 12-26 20:10 | NAR nar-20261226-32-11 | race_relative_calibrated_v4 | S2_core_low_variance | ◎7 テイエムヒショウ 34.9% / ○4 テイエムダイタカ 25.8% / ▲9 デジタルサイオン 24.0% / △5 エスシーアルベル 5.5% / ★3 ドンカポノ 4.2% | 1着:1番／2着:4番／3着:7番 | 複勝／ワイド | 10000 | 0 | 9200 | -800 |
| 12-26 20:10 | NAR nar-20261226-32-11 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎7 テイエムヒショウ 34.9% / ○4 テイエムダイタカ 25.8% / ▲9 デジタルサイオン 24.0% / △5 エスシーアルベル 5.5% / ★3 ドンカポノ 4.2% | 1着:1番／2着:4番／3着:7番 | ワイド | 10000 | 0 | 4860 | -5140 |
| 12-26 20:10 | NAR nar-20261226-32-11 | race_relative_calibrated_v4 | S4_trio_leverage | ◎7 テイエムヒショウ 34.9% / ○4 テイエムダイタカ 25.8% / ▲9 デジタルサイオン 24.0% / △5 エスシーアルベル 5.5% / ★3 ドンカポノ 4.2% | 1着:1番／2着:4番／3着:7番 | 複勝／ワイド | 10000 | 0 | 10600 | 600 |
| 12-26 20:10 | NAR nar-20261226-32-11 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎7 テイエムヒショウ 34.9% / ○4 テイエムダイタカ 25.8% / ▲9 デジタルサイオン 24.0% / △5 エスシーアルベル 5.5% / ★3 ドンカポノ 4.2% | 1着:1番／2着:4番／3着:7番 | ワイド | 10000 | 0 | 4860 | -5140 |
| 12-26 20:10 | NAR nar-20261226-32-11 | race_relative_calibrated_v4 | S6_equalized_win | ◎7 テイエムヒショウ 34.9% / ○4 テイエムダイタカ 25.8% / ▲9 デジタルサイオン 24.0% / △5 エスシーアルベル 5.5% / ★3 ドンカポノ 4.2% | 1着:1番／2着:4番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 20:10 | NAR nar-20261226-32-11 | strong_logistic_c010_v2 | S1_equal_5types | ◎7 テイエムヒショウ 24.9% / ○4 テイエムダイタカ 19.9% / ▲9 デジタルサイオン 18.1% / △2 テイエムフォンテ 10.7% / ★5 エスシーアルベル 6.7% | 1着:1番／2着:4番／3着:7番 | 複勝／ワイド | 10000 | 0 | 6600 | -3400 |
| 12-26 20:10 | NAR nar-20261226-32-11 | strong_logistic_c010_v2 | S2_core_low_variance | ◎7 テイエムヒショウ 24.9% / ○4 テイエムダイタカ 19.9% / ▲9 デジタルサイオン 18.1% / △2 テイエムフォンテ 10.7% / ★5 エスシーアルベル 6.7% | 1着:1番／2着:4番／3着:7番 | 複勝／ワイド | 10000 | 0 | 9200 | -800 |
| 12-26 20:10 | NAR nar-20261226-32-11 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎7 テイエムヒショウ 24.9% / ○4 テイエムダイタカ 19.9% / ▲9 デジタルサイオン 18.1% / △2 テイエムフォンテ 10.7% / ★5 エスシーアルベル 6.7% | 1着:1番／2着:4番／3着:7番 | ワイド | 10000 | 0 | 4320 | -5680 |
| 12-26 20:10 | NAR nar-20261226-32-11 | strong_logistic_c010_v2 | S4_trio_leverage | ◎7 テイエムヒショウ 24.9% / ○4 テイエムダイタカ 19.9% / ▲9 デジタルサイオン 18.1% / △2 テイエムフォンテ 10.7% / ★5 エスシーアルベル 6.7% | 1着:1番／2着:4番／3着:7番 | 複勝／ワイド | 10000 | 0 | 10600 | 600 |
| 12-26 20:10 | NAR nar-20261226-32-11 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎7 テイエムヒショウ 24.9% / ○4 テイエムダイタカ 19.9% / ▲9 デジタルサイオン 18.1% / △2 テイエムフォンテ 10.7% / ★5 エスシーアルベル 6.7% | 1着:1番／2着:4番／3着:7番 | ワイド | 10000 | 0 | 7560 | -2440 |
| 12-26 20:10 | NAR nar-20261226-32-11 | strong_logistic_c010_v2 | S6_equalized_win | ◎7 テイエムヒショウ 24.9% / ○4 テイエムダイタカ 19.9% / ▲9 デジタルサイオン 18.1% / △2 テイエムフォンテ 10.7% / ★5 エスシーアルベル 6.7% | 1着:1番／2着:4番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 19:50 | NAR nar-20261226-31-10 | race_relative_calibrated_v4 | S1_equal_5types | ◎3 ウインアルドーレ 28.4% / ○1 エコロカディス 27.9% / ▲7 アッティラ 13.5% / △8 ペタルビジュー 11.6% / ★4 ロイヤルダンス 7.2% | 1着:1番／2着:3番／3着:7番 | 複勝／馬連／ワイド | 10000 | 0 | 10920 | 920 |
| 12-26 19:50 | NAR nar-20261226-31-10 | race_relative_calibrated_v4 | S2_core_low_variance | ◎3 ウインアルドーレ 28.4% / ○1 エコロカディス 27.9% / ▲7 アッティラ 13.5% / △8 ペタルビジュー 11.6% / ★4 ロイヤルダンス 7.2% | 1着:1番／2着:3番／3着:7番 | 複勝／ワイド | 10000 | 0 | 10800 | 800 |
| 12-26 19:50 | NAR nar-20261226-31-10 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎3 ウインアルドーレ 28.4% / ○1 エコロカディス 27.9% / ▲7 アッティラ 13.5% / △8 ペタルビジュー 11.6% / ★4 ロイヤルダンス 7.2% | 1着:1番／2着:3番／3着:7番 | 馬連／ワイド | 10000 | 0 | 15280 | 5280 |
| 12-26 19:50 | NAR nar-20261226-31-10 | race_relative_calibrated_v4 | S4_trio_leverage | ◎3 ウインアルドーレ 28.4% / ○1 エコロカディス 27.9% / ▲7 アッティラ 13.5% / △8 ペタルビジュー 11.6% / ★4 ロイヤルダンス 7.2% | 1着:1番／2着:3番／3着:7番 | 複勝／ワイド | 10000 | 0 | 11200 | 1200 |
| 12-26 19:50 | NAR nar-20261226-31-10 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎3 ウインアルドーレ 28.4% / ○1 エコロカディス 27.9% / ▲7 アッティラ 13.5% / △8 ペタルビジュー 11.6% / ★4 ロイヤルダンス 7.2% | 1着:1番／2着:3番／3着:7番 | ワイド／馬連 | 10000 | 0 | 15280 | 5280 |
| 12-26 19:50 | NAR nar-20261226-31-10 | race_relative_calibrated_v4 | S6_equalized_win | ◎3 ウインアルドーレ 28.4% / ○1 エコロカディス 27.9% / ▲7 アッティラ 13.5% / △8 ペタルビジュー 11.6% / ★4 ロイヤルダンス 7.2% | 1着:1番／2着:3番／3着:7番 | 単勝 | 10000 | 0 | 4050 | -5950 |
| 12-26 19:50 | NAR nar-20261226-31-10 | strong_logistic_c010_v2 | S1_equal_5types | ◎3 ウインアルドーレ 26.9% / ○1 エコロカディス 25.7% / ▲8 ペタルビジュー 12.8% / △4 ロイヤルダンス 10.3% / ★2 ノースザワールド 8.3% | 1着:1番／2着:3番／3着:7番 | 複勝／馬連／ワイド | 10000 | 0 | 8520 | -1480 |
| 12-26 19:50 | NAR nar-20261226-31-10 | strong_logistic_c010_v2 | S2_core_low_variance | ◎3 ウインアルドーレ 26.9% / ○1 エコロカディス 25.7% / ▲8 ペタルビジュー 12.8% / △4 ロイヤルダンス 10.3% / ★2 ノースザワールド 8.3% | 1着:1番／2着:3番／3着:7番 | 複勝／ワイド | 10000 | 0 | 8400 | -1600 |
| 12-26 19:50 | NAR nar-20261226-31-10 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎3 ウインアルドーレ 26.9% / ○1 エコロカディス 25.7% / ▲8 ペタルビジュー 12.8% / △4 ロイヤルダンス 10.3% / ★2 ノースザワールド 8.3% | 1着:1番／2着:3番／3着:7番 | 馬連／ワイド | 10000 | 0 | 12560 | 2560 |
| 12-26 19:50 | NAR nar-20261226-31-10 | strong_logistic_c010_v2 | S4_trio_leverage | ◎3 ウインアルドーレ 26.9% / ○1 エコロカディス 25.7% / ▲8 ペタルビジュー 12.8% / △4 ロイヤルダンス 10.3% / ★2 ノースザワールド 8.3% | 1着:1番／2着:3番／3着:7番 | 複勝／ワイド | 10000 | 0 | 9600 | -400 |
| 12-26 19:50 | NAR nar-20261226-31-10 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎3 ウインアルドーレ 26.9% / ○1 エコロカディス 25.7% / ▲8 ペタルビジュー 12.8% / △4 ロイヤルダンス 10.3% / ★2 ノースザワールド 8.3% | 1着:1番／2着:3番／3着:7番 | ワイド／馬連 | 10000 | 0 | 12120 | 2120 |
| 12-26 19:50 | NAR nar-20261226-31-10 | strong_logistic_c010_v2 | S6_equalized_win | ◎3 ウインアルドーレ 26.9% / ○1 エコロカディス 25.7% / ▲8 ペタルビジュー 12.8% / △4 ロイヤルダンス 10.3% / ★2 ノースザワールド 8.3% | 1着:1番／2着:3番／3着:7番 | 単勝 | 10000 | 0 | 4050 | -5950 |
| 12-26 19:35 | NAR nar-20261226-32-10 | race_relative_calibrated_v4 | S1_equal_5types | ◎4 ラブミーテキーラ 28.5% / ○2 テイエムランウェイ 23.3% / ▲8 カルテメトレス 21.4% / △7 トリオンファーレ 17.0% / ★3 イナフセド 5.8% | 1着:4番／2着:7番／3着:2番 | 単勝／複勝／馬連／ワイド | 10000 | 0 | 17380 | 7380 |
| 12-26 19:35 | NAR nar-20261226-32-10 | race_relative_calibrated_v4 | S2_core_low_variance | ◎4 ラブミーテキーラ 28.5% / ○2 テイエムランウェイ 23.3% / ▲8 カルテメトレス 21.4% / △7 トリオンファーレ 17.0% / ★3 イナフセド 5.8% | 1着:4番／2着:7番／3着:2番 | 複勝／単勝／ワイド | 10000 | 0 | 14200 | 4200 |
| 12-26 19:35 | NAR nar-20261226-32-10 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎4 ラブミーテキーラ 28.5% / ○2 テイエムランウェイ 23.3% / ▲8 カルテメトレス 21.4% / △7 トリオンファーレ 17.0% / ★3 イナフセド 5.8% | 1着:4番／2着:7番／3着:2番 | 馬連／ワイド | 10000 | 0 | 21860 | 11860 |
| 12-26 19:35 | NAR nar-20261226-32-10 | race_relative_calibrated_v4 | S4_trio_leverage | ◎4 ラブミーテキーラ 28.5% / ○2 テイエムランウェイ 23.3% / ▲8 カルテメトレス 21.4% / △7 トリオンファーレ 17.0% / ★3 イナフセド 5.8% | 1着:4番／2着:7番／3着:2番 | 単勝／複勝／ワイド | 10000 | 0 | 17800 | 7800 |
| 12-26 19:35 | NAR nar-20261226-32-10 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎4 ラブミーテキーラ 28.5% / ○2 テイエムランウェイ 23.3% / ▲8 カルテメトレス 21.4% / △7 トリオンファーレ 17.0% / ★3 イナフセド 5.8% | 1着:4番／2着:7番／3着:2番 | ワイド／馬連 | 10000 | 0 | 21860 | 11860 |
| 12-26 19:35 | NAR nar-20261226-32-10 | race_relative_calibrated_v4 | S6_equalized_win | ◎4 ラブミーテキーラ 28.5% / ○2 テイエムランウェイ 23.3% / ▲8 カルテメトレス 21.4% / △7 トリオンファーレ 17.0% / ★3 イナフセド 5.8% | 1着:4番／2着:7番／3着:2番 | 単勝 | 10000 | 0 | 4250 | -5750 |
| 12-26 19:35 | NAR nar-20261226-32-10 | strong_logistic_c010_v2 | S1_equal_5types | ◎7 トリオンファーレ 24.5% / ○2 テイエムランウェイ 16.9% / ▲4 ラブミーテキーラ 12.7% / △5 テクノダイヤモンド 11.8% / ★3 イナフセド 11.7% | 1着:4番／2着:7番／3着:2番 | 複勝／馬連／ワイド | 10000 | 0 | 27360 | 17360 |
| 12-26 19:35 | NAR nar-20261226-32-10 | strong_logistic_c010_v2 | S2_core_low_variance | ◎7 トリオンファーレ 24.5% / ○2 テイエムランウェイ 16.9% / ▲4 ラブミーテキーラ 12.7% / △5 テクノダイヤモンド 11.8% / ★3 イナフセド 11.7% | 1着:4番／2着:7番／3着:2番 | 複勝／ワイド | 10000 | 0 | 23850 | 13850 |
| 12-26 19:35 | NAR nar-20261226-32-10 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎7 トリオンファーレ 24.5% / ○2 テイエムランウェイ 16.9% / ▲4 ラブミーテキーラ 12.7% / △5 テクノダイヤモンド 11.8% / ★3 イナフセド 11.7% | 1着:4番／2着:7番／3着:2番 | 馬連／ワイド | 10000 | 0 | 35970 | 25970 |
| 12-26 19:35 | NAR nar-20261226-32-10 | strong_logistic_c010_v2 | S4_trio_leverage | ◎7 トリオンファーレ 24.5% / ○2 テイエムランウェイ 16.9% / ▲4 ラブミーテキーラ 12.7% / △5 テクノダイヤモンド 11.8% / ★3 イナフセド 11.7% | 1着:4番／2着:7番／3着:2番 | 複勝／ワイド | 10000 | 0 | 33300 | 23300 |
| 12-26 19:35 | NAR nar-20261226-32-10 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎7 トリオンファーレ 24.5% / ○2 テイエムランウェイ 16.9% / ▲4 ラブミーテキーラ 12.7% / △5 テクノダイヤモンド 11.8% / ★3 イナフセド 11.7% | 1着:4番／2着:7番／3着:2番 | ワイド／馬連 | 10000 | 0 | 51930 | 41930 |
| 12-26 19:35 | NAR nar-20261226-32-10 | strong_logistic_c010_v2 | S6_equalized_win | ◎7 トリオンファーレ 24.5% / ○2 テイエムランウェイ 16.9% / ▲4 ラブミーテキーラ 12.7% / △5 テクノダイヤモンド 11.8% / ★3 イナフセド 11.7% | 1着:4番／2着:7番／3着:2番 | 単勝 | 10000 | 0 | 4420 | -5580 |
| 12-26 19:20 | NAR nar-20261226-31-09 | race_relative_calibrated_v4 | S1_equal_5types | ◎9 メイショウフジタカ 26.5% / ○1 パーリーブラック 17.7% / ▲8 ダノンペドロ 15.9% / △2 ザガラ 11.4% / ★4 エクストラノート 9.0% | 1着:3番／2着:7番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 19:20 | NAR nar-20261226-31-09 | race_relative_calibrated_v4 | S2_core_low_variance | ◎9 メイショウフジタカ 26.5% / ○1 パーリーブラック 17.7% / ▲8 ダノンペドロ 15.9% / △2 ザガラ 11.4% / ★4 エクストラノート 9.0% | 1着:3番／2着:7番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 19:20 | NAR nar-20261226-31-09 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎9 メイショウフジタカ 26.5% / ○1 パーリーブラック 17.7% / ▲8 ダノンペドロ 15.9% / △2 ザガラ 11.4% / ★4 エクストラノート 9.0% | 1着:3番／2着:7番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 19:20 | NAR nar-20261226-31-09 | race_relative_calibrated_v4 | S4_trio_leverage | ◎9 メイショウフジタカ 26.5% / ○1 パーリーブラック 17.7% / ▲8 ダノンペドロ 15.9% / △2 ザガラ 11.4% / ★4 エクストラノート 9.0% | 1着:3番／2着:7番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 19:20 | NAR nar-20261226-31-09 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎9 メイショウフジタカ 26.5% / ○1 パーリーブラック 17.7% / ▲8 ダノンペドロ 15.9% / △2 ザガラ 11.4% / ★4 エクストラノート 9.0% | 1着:3番／2着:7番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 19:20 | NAR nar-20261226-31-09 | race_relative_calibrated_v4 | S6_equalized_win | ◎9 メイショウフジタカ 26.5% / ○1 パーリーブラック 17.7% / ▲8 ダノンペドロ 15.9% / △2 ザガラ 11.4% / ★4 エクストラノート 9.0% | 1着:3番／2着:7番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 19:20 | NAR nar-20261226-31-09 | strong_logistic_c010_v2 | S1_equal_5types | ◎9 メイショウフジタカ 20.3% / ○2 ザガラ 18.0% / ▲4 エクストラノート 11.4% / △1 パーリーブラック 11.0% / ★6 ビッグバンド 8.6% | 1着:3番／2着:7番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 19:20 | NAR nar-20261226-31-09 | strong_logistic_c010_v2 | S2_core_low_variance | ◎9 メイショウフジタカ 20.3% / ○2 ザガラ 18.0% / ▲4 エクストラノート 11.4% / △1 パーリーブラック 11.0% / ★6 ビッグバンド 8.6% | 1着:3番／2着:7番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 19:20 | NAR nar-20261226-31-09 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎9 メイショウフジタカ 20.3% / ○2 ザガラ 18.0% / ▲4 エクストラノート 11.4% / △1 パーリーブラック 11.0% / ★6 ビッグバンド 8.6% | 1着:3番／2着:7番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 19:20 | NAR nar-20261226-31-09 | strong_logistic_c010_v2 | S4_trio_leverage | ◎9 メイショウフジタカ 20.3% / ○2 ザガラ 18.0% / ▲4 エクストラノート 11.4% / △1 パーリーブラック 11.0% / ★6 ビッグバンド 8.6% | 1着:3番／2着:7番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 19:20 | NAR nar-20261226-31-09 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎9 メイショウフジタカ 20.3% / ○2 ザガラ 18.0% / ▲4 エクストラノート 11.4% / △1 パーリーブラック 11.0% / ★6 ビッグバンド 8.6% | 1着:3番／2着:7番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 19:20 | NAR nar-20261226-31-09 | strong_logistic_c010_v2 | S6_equalized_win | ◎9 メイショウフジタカ 20.3% / ○2 ザガラ 18.0% / ▲4 エクストラノート 11.4% / △1 パーリーブラック 11.0% / ★6 ビッグバンド 8.6% | 1着:3番／2着:7番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 19:05 | NAR nar-20261226-32-09 | race_relative_calibrated_v4 | S1_equal_5types | ◎6 リリークリスタル 27.9% / ○9 ツトムユニバース 23.1% / ▲11 ハッピーキングダム 16.8% / △4 オーマイラッキーン 9.2% / ★8 メイショウトレック 8.3% | 1着:3番／2着:6番／3着:11番 | 複勝／ワイド | 10000 | 0 | 21450 | 11450 |
| 12-26 19:05 | NAR nar-20261226-32-09 | race_relative_calibrated_v4 | S2_core_low_variance | ◎6 リリークリスタル 27.9% / ○9 ツトムユニバース 23.1% / ▲11 ハッピーキングダム 16.8% / △4 オーマイラッキーン 9.2% / ★8 メイショウトレック 8.3% | 1着:3番／2着:6番／3着:11番 | 複勝／ワイド | 10000 | 0 | 24850 | 14850 |
| 12-26 19:05 | NAR nar-20261226-32-09 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎6 リリークリスタル 27.9% / ○9 ツトムユニバース 23.1% / ▲11 ハッピーキングダム 16.8% / △4 オーマイラッキーン 9.2% / ★8 メイショウトレック 8.3% | 1着:3番／2着:6番／3着:11番 | ワイド | 10000 | 0 | 22890 | 12890 |
| 12-26 19:05 | NAR nar-20261226-32-09 | race_relative_calibrated_v4 | S4_trio_leverage | ◎6 リリークリスタル 27.9% / ○9 ツトムユニバース 23.1% / ▲11 ハッピーキングダム 16.8% / △4 オーマイラッキーン 9.2% / ★8 メイショウトレック 8.3% | 1着:3番／2着:6番／3着:11番 | 複勝／ワイド | 10000 | 0 | 17700 | 7700 |
| 12-26 19:05 | NAR nar-20261226-32-09 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎6 リリークリスタル 27.9% / ○9 ツトムユニバース 23.1% / ▲11 ハッピーキングダム 16.8% / △4 オーマイラッキーン 9.2% / ★8 メイショウトレック 8.3% | 1着:3番／2着:6番／3着:11番 | ワイド | 10000 | 0 | 22890 | 12890 |
| 12-26 19:05 | NAR nar-20261226-32-09 | race_relative_calibrated_v4 | S6_equalized_win | ◎6 リリークリスタル 27.9% / ○9 ツトムユニバース 23.1% / ▲11 ハッピーキングダム 16.8% / △4 オーマイラッキーン 9.2% / ★8 メイショウトレック 8.3% | 1着:3番／2着:6番／3着:11番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 19:05 | NAR nar-20261226-32-09 | strong_logistic_c010_v2 | S1_equal_5types | ◎11 ハッピーキングダム 13.5% / ○6 リリークリスタル 12.8% / ▲10 ニシノイッキサス 11.2% / △8 メイショウトレック 11.0% / ★4 オーマイラッキーン 9.3% | 1着:3番／2着:6番／3着:11番 | 複勝／ワイド | 10000 | 0 | 34050 | 24050 |
| 12-26 19:05 | NAR nar-20261226-32-09 | strong_logistic_c010_v2 | S2_core_low_variance | ◎11 ハッピーキングダム 13.5% / ○6 リリークリスタル 12.8% / ▲10 ニシノイッキサス 11.2% / △8 メイショウトレック 11.0% / ★4 オーマイラッキーン 9.3% | 1着:3番／2着:6番／3着:11番 | 複勝／ワイド | 10000 | 0 | 45850 | 35850 |
| 12-26 19:05 | NAR nar-20261226-32-09 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎11 ハッピーキングダム 13.5% / ○6 リリークリスタル 12.8% / ▲10 ニシノイッキサス 11.2% / △8 メイショウトレック 11.0% / ★4 オーマイラッキーン 9.3% | 1着:3番／2着:6番／3着:11番 | ワイド | 10000 | 0 | 23980 | 13980 |
| 12-26 19:05 | NAR nar-20261226-32-09 | strong_logistic_c010_v2 | S4_trio_leverage | ◎11 ハッピーキングダム 13.5% / ○6 リリークリスタル 12.8% / ▲10 ニシノイッキサス 11.2% / △8 メイショウトレック 11.0% / ★4 オーマイラッキーン 9.3% | 1着:3番／2着:6番／3着:11番 | 複勝／ワイド | 10000 | 0 | 56300 | 46300 |
| 12-26 19:05 | NAR nar-20261226-32-09 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎11 ハッピーキングダム 13.5% / ○6 リリークリスタル 12.8% / ▲10 ニシノイッキサス 11.2% / △8 メイショウトレック 11.0% / ★4 オーマイラッキーン 9.3% | 1着:3番／2着:6番／3着:11番 | 複勝／ワイド | 10000 | 0 | 52840 | 42840 |
| 12-26 19:05 | NAR nar-20261226-32-09 | strong_logistic_c010_v2 | S6_equalized_win | ◎11 ハッピーキングダム 13.5% / ○6 リリークリスタル 12.8% / ▲10 ニシノイッキサス 11.2% / △8 メイショウトレック 11.0% / ★4 オーマイラッキーン 9.3% | 1着:3番／2着:6番／3着:11番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 18:50 | NAR nar-20261226-31-08 | race_relative_calibrated_v4 | S1_equal_5types | ◎11 グッドヴァイブス 45.7% / ○1 ロードオルデン 25.2% / ▲3 ソルデマジョ 8.0% / △2 リワードファラオン 7.3% / ★4 セージグリーン 3.7% | 1着:9番／2着:1番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 18:50 | NAR nar-20261226-31-08 | race_relative_calibrated_v4 | S2_core_low_variance | ◎11 グッドヴァイブス 45.7% / ○1 ロードオルデン 25.2% / ▲3 ソルデマジョ 8.0% / △2 リワードファラオン 7.3% / ★4 セージグリーン 3.7% | 1着:9番／2着:1番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 18:50 | NAR nar-20261226-31-08 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎11 グッドヴァイブス 45.7% / ○1 ロードオルデン 25.2% / ▲3 ソルデマジョ 8.0% / △2 リワードファラオン 7.3% / ★4 セージグリーン 3.7% | 1着:9番／2着:1番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 18:50 | NAR nar-20261226-31-08 | race_relative_calibrated_v4 | S4_trio_leverage | ◎11 グッドヴァイブス 45.7% / ○1 ロードオルデン 25.2% / ▲3 ソルデマジョ 8.0% / △2 リワードファラオン 7.3% / ★4 セージグリーン 3.7% | 1着:9番／2着:1番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 18:50 | NAR nar-20261226-31-08 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎11 グッドヴァイブス 45.7% / ○1 ロードオルデン 25.2% / ▲3 ソルデマジョ 8.0% / △2 リワードファラオン 7.3% / ★4 セージグリーン 3.7% | 1着:9番／2着:1番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 18:50 | NAR nar-20261226-31-08 | race_relative_calibrated_v4 | S6_equalized_win | ◎11 グッドヴァイブス 45.7% / ○1 ロードオルデン 25.2% / ▲3 ソルデマジョ 8.0% / △2 リワードファラオン 7.3% / ★4 セージグリーン 3.7% | 1着:9番／2着:1番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 18:50 | NAR nar-20261226-31-08 | strong_logistic_c010_v2 | S1_equal_5types | ◎11 グッドヴァイブス 22.5% / ○1 ロードオルデン 14.2% / ▲3 ソルデマジョ 13.7% / △9 メズメライザー 12.4% / ★2 リワードファラオン 9.2% | 1着:9番／2着:1番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 18:50 | NAR nar-20261226-31-08 | strong_logistic_c010_v2 | S2_core_low_variance | ◎11 グッドヴァイブス 22.5% / ○1 ロードオルデン 14.2% / ▲3 ソルデマジョ 13.7% / △9 メズメライザー 12.4% / ★2 リワードファラオン 9.2% | 1着:9番／2着:1番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 18:50 | NAR nar-20261226-31-08 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎11 グッドヴァイブス 22.5% / ○1 ロードオルデン 14.2% / ▲3 ソルデマジョ 13.7% / △9 メズメライザー 12.4% / ★2 リワードファラオン 9.2% | 1着:9番／2着:1番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 18:50 | NAR nar-20261226-31-08 | strong_logistic_c010_v2 | S4_trio_leverage | ◎11 グッドヴァイブス 22.5% / ○1 ロードオルデン 14.2% / ▲3 ソルデマジョ 13.7% / △9 メズメライザー 12.4% / ★2 リワードファラオン 9.2% | 1着:9番／2着:1番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 18:50 | NAR nar-20261226-31-08 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎11 グッドヴァイブス 22.5% / ○1 ロードオルデン 14.2% / ▲3 ソルデマジョ 13.7% / △9 メズメライザー 12.4% / ★2 リワードファラオン 9.2% | 1着:9番／2着:1番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 18:50 | NAR nar-20261226-31-08 | strong_logistic_c010_v2 | S6_equalized_win | ◎11 グッドヴァイブス 22.5% / ○1 ロードオルデン 14.2% / ▲3 ソルデマジョ 13.7% / △9 メズメライザー 12.4% / ★2 リワードファラオン 9.2% | 1着:9番／2着:1番／3着:4番 | 単勝 | 10000 | 0 | 24480 | 14480 |
| 12-26 18:35 | NAR nar-20261226-32-08 | race_relative_calibrated_v4 | S1_equal_5types | ◎2 ディグニダドレアル 25.9% / ○9 カシノユメミヅキ 18.3% / ▲4 チャンピオンヤマト 18.2% / △1 ダイメイミラクル 16.8% / ★6 グランブーケ 11.2% | 1着:4番／2着:10番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 18:35 | NAR nar-20261226-32-08 | race_relative_calibrated_v4 | S2_core_low_variance | ◎2 ディグニダドレアル 25.9% / ○9 カシノユメミヅキ 18.3% / ▲4 チャンピオンヤマト 18.2% / △1 ダイメイミラクル 16.8% / ★6 グランブーケ 11.2% | 1着:4番／2着:10番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 18:35 | NAR nar-20261226-32-08 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎2 ディグニダドレアル 25.9% / ○9 カシノユメミヅキ 18.3% / ▲4 チャンピオンヤマト 18.2% / △1 ダイメイミラクル 16.8% / ★6 グランブーケ 11.2% | 1着:4番／2着:10番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 18:35 | NAR nar-20261226-32-08 | race_relative_calibrated_v4 | S4_trio_leverage | ◎2 ディグニダドレアル 25.9% / ○9 カシノユメミヅキ 18.3% / ▲4 チャンピオンヤマト 18.2% / △1 ダイメイミラクル 16.8% / ★6 グランブーケ 11.2% | 1着:4番／2着:10番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 18:35 | NAR nar-20261226-32-08 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎2 ディグニダドレアル 25.9% / ○9 カシノユメミヅキ 18.3% / ▲4 チャンピオンヤマト 18.2% / △1 ダイメイミラクル 16.8% / ★6 グランブーケ 11.2% | 1着:4番／2着:10番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 18:35 | NAR nar-20261226-32-08 | race_relative_calibrated_v4 | S6_equalized_win | ◎2 ディグニダドレアル 25.9% / ○9 カシノユメミヅキ 18.3% / ▲4 チャンピオンヤマト 18.2% / △1 ダイメイミラクル 16.8% / ★6 グランブーケ 11.2% | 1着:4番／2着:10番／3着:6番 | 単勝 | 10000 | 0 | 10080 | 80 |
| 12-26 18:35 | NAR nar-20261226-32-08 | strong_logistic_c010_v2 | S1_equal_5types | ◎4 チャンピオンヤマト 18.6% / ○1 ダイメイミラクル 11.6% / ▲9 カシノユメミヅキ 11.5% / △2 ディグニダドレアル 10.8% / ★10 ダイメイノボル 8.6% | 1着:4番／2着:10番／3着:6番 | 単勝／複勝 | 10000 | 0 | 7200 | -2800 |
| 12-26 18:35 | NAR nar-20261226-32-08 | strong_logistic_c010_v2 | S2_core_low_variance | ◎4 チャンピオンヤマト 18.6% / ○1 ダイメイミラクル 11.6% / ▲9 カシノユメミヅキ 11.5% / △2 ディグニダドレアル 10.8% / ★10 ダイメイノボル 8.6% | 1着:4番／2着:10番／3着:6番 | 複勝／単勝 | 10000 | 0 | 9600 | -400 |
| 12-26 18:35 | NAR nar-20261226-32-08 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎4 チャンピオンヤマト 18.6% / ○1 ダイメイミラクル 11.6% / ▲9 カシノユメミヅキ 11.5% / △2 ディグニダドレアル 10.8% / ★10 ダイメイノボル 8.6% | 1着:4番／2着:10番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 18:35 | NAR nar-20261226-32-08 | strong_logistic_c010_v2 | S4_trio_leverage | ◎4 チャンピオンヤマト 18.6% / ○1 ダイメイミラクル 11.6% / ▲9 カシノユメミヅキ 11.5% / △2 ディグニダドレアル 10.8% / ★10 ダイメイノボル 8.6% | 1着:4番／2着:10番／3着:6番 | 単勝／複勝 | 10000 | 0 | 8400 | -1600 |
| 12-26 18:35 | NAR nar-20261226-32-08 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎4 チャンピオンヤマト 18.6% / ○1 ダイメイミラクル 11.6% / ▲9 カシノユメミヅキ 11.5% / △2 ディグニダドレアル 10.8% / ★10 ダイメイノボル 8.6% | 1着:4番／2着:10番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 18:35 | NAR nar-20261226-32-08 | strong_logistic_c010_v2 | S6_equalized_win | ◎4 チャンピオンヤマト 18.6% / ○1 ダイメイミラクル 11.6% / ▲9 カシノユメミヅキ 11.5% / △2 ディグニダドレアル 10.8% / ★10 ダイメイノボル 8.6% | 1着:4番／2着:10番／3着:6番 | 単勝 | 10000 | 0 | 10080 | 80 |
| 12-26 18:20 | NAR nar-20261226-31-07 | race_relative_calibrated_v4 | S1_equal_5types | ◎8 モズガネシア 37.8% / ○4 ドンカルロ 17.5% / ▲6 ヒデノブルースカイ 16.6% / △1 ティアップマッハ 15.9% / ★9 ビッグショータイム 4.5% | 1着:8番／2着:6番／3着:3番 | 単勝／複勝／馬連／ワイド | 10000 | 0 | 9060 | -940 |
| 12-26 18:20 | NAR nar-20261226-31-07 | race_relative_calibrated_v4 | S2_core_low_variance | ◎8 モズガネシア 37.8% / ○4 ドンカルロ 17.5% / ▲6 ヒデノブルースカイ 16.6% / △1 ティアップマッハ 15.9% / ★9 ビッグショータイム 4.5% | 1着:8番／2着:6番／3着:3番 | 複勝／単勝／ワイド | 10000 | 0 | 9450 | -550 |
| 12-26 18:20 | NAR nar-20261226-31-07 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎8 モズガネシア 37.8% / ○4 ドンカルロ 17.5% / ▲6 ヒデノブルースカイ 16.6% / △1 ティアップマッハ 15.9% / ★9 ビッグショータイム 4.5% | 1着:8番／2着:6番／3着:3番 | 馬連／ワイド | 10000 | 0 | 5990 | -4010 |
| 12-26 18:20 | NAR nar-20261226-31-07 | race_relative_calibrated_v4 | S4_trio_leverage | ◎8 モズガネシア 37.8% / ○4 ドンカルロ 17.5% / ▲6 ヒデノブルースカイ 16.6% / △1 ティアップマッハ 15.9% / ★9 ビッグショータイム 4.5% | 1着:8番／2着:6番／3着:3番 | 単勝／複勝／ワイド | 10000 | 0 | 7700 | -2300 |
| 12-26 18:20 | NAR nar-20261226-31-07 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎8 モズガネシア 37.8% / ○4 ドンカルロ 17.5% / ▲6 ヒデノブルースカイ 16.6% / △1 ティアップマッハ 15.9% / ★9 ビッグショータイム 4.5% | 1着:8番／2着:6番／3着:3番 | ワイド／馬連 | 10000 | 0 | 5990 | -4010 |
| 12-26 18:20 | NAR nar-20261226-31-07 | race_relative_calibrated_v4 | S6_equalized_win | ◎8 モズガネシア 37.8% / ○4 ドンカルロ 17.5% / ▲6 ヒデノブルースカイ 16.6% / △1 ティアップマッハ 15.9% / ★9 ビッグショータイム 4.5% | 1着:8番／2着:6番／3着:3番 | 単勝 | 10000 | 0 | 8030 | -1970 |
| 12-26 18:20 | NAR nar-20261226-31-07 | strong_logistic_c010_v2 | S1_equal_5types | ◎1 ティアップマッハ 21.4% / ○8 モズガネシア 16.4% / ▲4 ドンカルロ 15.9% / △6 ヒデノブルースカイ 15.4% / ★9 ビッグショータイム 8.7% | 1着:8番／2着:6番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 18:20 | NAR nar-20261226-31-07 | strong_logistic_c010_v2 | S2_core_low_variance | ◎1 ティアップマッハ 21.4% / ○8 モズガネシア 16.4% / ▲4 ドンカルロ 15.9% / △6 ヒデノブルースカイ 15.4% / ★9 ビッグショータイム 8.7% | 1着:8番／2着:6番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 18:20 | NAR nar-20261226-31-07 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎1 ティアップマッハ 21.4% / ○8 モズガネシア 16.4% / ▲4 ドンカルロ 15.9% / △6 ヒデノブルースカイ 15.4% / ★9 ビッグショータイム 8.7% | 1着:8番／2着:6番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 18:20 | NAR nar-20261226-31-07 | strong_logistic_c010_v2 | S4_trio_leverage | ◎1 ティアップマッハ 21.4% / ○8 モズガネシア 16.4% / ▲4 ドンカルロ 15.9% / △6 ヒデノブルースカイ 15.4% / ★9 ビッグショータイム 8.7% | 1着:8番／2着:6番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 18:20 | NAR nar-20261226-31-07 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎1 ティアップマッハ 21.4% / ○8 モズガネシア 16.4% / ▲4 ドンカルロ 15.9% / △6 ヒデノブルースカイ 15.4% / ★9 ビッグショータイム 8.7% | 1着:8番／2着:6番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 18:20 | NAR nar-20261226-31-07 | strong_logistic_c010_v2 | S6_equalized_win | ◎1 ティアップマッハ 21.4% / ○8 モズガネシア 16.4% / ▲4 ドンカルロ 15.9% / △6 ヒデノブルースカイ 15.4% / ★9 ビッグショータイム 8.7% | 1着:8番／2着:6番／3着:3番 | 単勝 | 10000 | 0 | 8030 | -1970 |
| 12-26 18:05 | NAR nar-20261226-32-07 | race_relative_calibrated_v4 | S1_equal_5types | ◎11 ミヤノクインリー 24.7% / ○8 フランシーヌ 22.8% / ▲1 テンノウズアイル 13.7% / △3 クリノゴッホ 9.2% / ★4 エイシンラーラ 7.7% | 1着:8番／2着:4番／3着:11番 | 複勝／ワイド | 10000 | 0 | 23100 | 13100 |
| 12-26 18:05 | NAR nar-20261226-32-07 | race_relative_calibrated_v4 | S2_core_low_variance | ◎11 ミヤノクインリー 24.7% / ○8 フランシーヌ 22.8% / ▲1 テンノウズアイル 13.7% / △3 クリノゴッホ 9.2% / ★4 エイシンラーラ 7.7% | 1着:8番／2着:4番／3着:11番 | 複勝／ワイド | 10000 | 0 | 30700 | 20700 |
| 12-26 18:05 | NAR nar-20261226-32-07 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎11 ミヤノクインリー 24.7% / ○8 フランシーヌ 22.8% / ▲1 テンノウズアイル 13.7% / △3 クリノゴッホ 9.2% / ★4 エイシンラーラ 7.7% | 1着:8番／2着:4番／3着:11番 | ワイド | 10000 | 0 | 21840 | 11840 |
| 12-26 18:05 | NAR nar-20261226-32-07 | race_relative_calibrated_v4 | S4_trio_leverage | ◎11 ミヤノクインリー 24.7% / ○8 フランシーヌ 22.8% / ▲1 テンノウズアイル 13.7% / △3 クリノゴッホ 9.2% / ★4 エイシンラーラ 7.7% | 1着:8番／2着:4番／3着:11番 | 複勝／ワイド | 10000 | 0 | 38600 | 28600 |
| 12-26 18:05 | NAR nar-20261226-32-07 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎11 ミヤノクインリー 24.7% / ○8 フランシーヌ 22.8% / ▲1 テンノウズアイル 13.7% / △3 クリノゴッホ 9.2% / ★4 エイシンラーラ 7.7% | 1着:8番／2着:4番／3着:11番 | ワイド | 10000 | 0 | 21840 | 11840 |
| 12-26 18:05 | NAR nar-20261226-32-07 | race_relative_calibrated_v4 | S6_equalized_win | ◎11 ミヤノクインリー 24.7% / ○8 フランシーヌ 22.8% / ▲1 テンノウズアイル 13.7% / △3 クリノゴッホ 9.2% / ★4 エイシンラーラ 7.7% | 1着:8番／2着:4番／3着:11番 | 単勝 | 10000 | 0 | 4500 | -5500 |
| 12-26 18:05 | NAR nar-20261226-32-07 | strong_logistic_c010_v2 | S1_equal_5types | ◎11 ミヤノクインリー 20.3% / ○3 クリノゴッホ 14.2% / ▲1 テンノウズアイル 10.5% / △5 リリーサンライズ 10.3% / ★4 エイシンラーラ 9.8% | 1着:8番／2着:4番／3着:11番 | 複勝 | 10000 | 0 | 11400 | 1400 |
| 12-26 18:05 | NAR nar-20261226-32-07 | strong_logistic_c010_v2 | S2_core_low_variance | ◎11 ミヤノクインリー 20.3% / ○3 クリノゴッホ 14.2% / ▲1 テンノウズアイル 10.5% / △5 リリーサンライズ 10.3% / ★4 エイシンラーラ 9.8% | 1着:8番／2着:4番／3着:11番 | 複勝 | 10000 | 0 | 19000 | 9000 |
| 12-26 18:05 | NAR nar-20261226-32-07 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎11 ミヤノクインリー 20.3% / ○3 クリノゴッホ 14.2% / ▲1 テンノウズアイル 10.5% / △5 リリーサンライズ 10.3% / ★4 エイシンラーラ 9.8% | 1着:8番／2着:4番／3着:11番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 18:05 | NAR nar-20261226-32-07 | strong_logistic_c010_v2 | S4_trio_leverage | ◎11 ミヤノクインリー 20.3% / ○3 クリノゴッホ 14.2% / ▲1 テンノウズアイル 10.5% / △5 リリーサンライズ 10.3% / ★4 エイシンラーラ 9.8% | 1着:8番／2着:4番／3着:11番 | 複勝 | 10000 | 0 | 15200 | 5200 |
| 12-26 18:05 | NAR nar-20261226-32-07 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎11 ミヤノクインリー 20.3% / ○3 クリノゴッホ 14.2% / ▲1 テンノウズアイル 10.5% / △5 リリーサンライズ 10.3% / ★4 エイシンラーラ 9.8% | 1着:8番／2着:4番／3着:11番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 18:05 | NAR nar-20261226-32-07 | strong_logistic_c010_v2 | S6_equalized_win | ◎11 ミヤノクインリー 20.3% / ○3 クリノゴッホ 14.2% / ▲1 テンノウズアイル 10.5% / △5 リリーサンライズ 10.3% / ★4 エイシンラーラ 9.8% | 1着:8番／2着:4番／3着:11番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 17:45 | NAR nar-20261226-31-06 | race_relative_calibrated_v4 | S1_equal_5types | ◎6 ホウオウサンデー 35.7% / ○2 カレンロマチェンコ 20.9% / ▲8 キーチデッドミラー 19.6% / △7 マイネルトレマーズ 12.6% / ★10 マイネルビジョン 4.9% | 1着:8番／2着:2番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 17:45 | NAR nar-20261226-31-06 | race_relative_calibrated_v4 | S2_core_low_variance | ◎6 ホウオウサンデー 35.7% / ○2 カレンロマチェンコ 20.9% / ▲8 キーチデッドミラー 19.6% / △7 マイネルトレマーズ 12.6% / ★10 マイネルビジョン 4.9% | 1着:8番／2着:2番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 17:45 | NAR nar-20261226-31-06 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎6 ホウオウサンデー 35.7% / ○2 カレンロマチェンコ 20.9% / ▲8 キーチデッドミラー 19.6% / △7 マイネルトレマーズ 12.6% / ★10 マイネルビジョン 4.9% | 1着:8番／2着:2番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 17:45 | NAR nar-20261226-31-06 | race_relative_calibrated_v4 | S4_trio_leverage | ◎6 ホウオウサンデー 35.7% / ○2 カレンロマチェンコ 20.9% / ▲8 キーチデッドミラー 19.6% / △7 マイネルトレマーズ 12.6% / ★10 マイネルビジョン 4.9% | 1着:8番／2着:2番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 17:45 | NAR nar-20261226-31-06 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎6 ホウオウサンデー 35.7% / ○2 カレンロマチェンコ 20.9% / ▲8 キーチデッドミラー 19.6% / △7 マイネルトレマーズ 12.6% / ★10 マイネルビジョン 4.9% | 1着:8番／2着:2番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 17:45 | NAR nar-20261226-31-06 | race_relative_calibrated_v4 | S6_equalized_win | ◎6 ホウオウサンデー 35.7% / ○2 カレンロマチェンコ 20.9% / ▲8 キーチデッドミラー 19.6% / △7 マイネルトレマーズ 12.6% / ★10 マイネルビジョン 4.9% | 1着:8番／2着:2番／3着:7番 | 単勝 | 10000 | 0 | 7000 | -3000 |
| 12-26 17:45 | NAR nar-20261226-31-06 | strong_logistic_c010_v2 | S1_equal_5types | ◎7 マイネルトレマーズ 21.0% / ○10 マイネルビジョン 17.4% / ▲2 カレンロマチェンコ 16.9% / △8 キーチデッドミラー 16.1% / ★6 ホウオウサンデー 10.8% | 1着:8番／2着:2番／3着:7番 | 複勝／ワイド | 10000 | 0 | 7050 | -2950 |
| 12-26 17:45 | NAR nar-20261226-31-06 | strong_logistic_c010_v2 | S2_core_low_variance | ◎7 マイネルトレマーズ 21.0% / ○10 マイネルビジョン 17.4% / ▲2 カレンロマチェンコ 16.9% / △8 キーチデッドミラー 16.1% / ★6 ホウオウサンデー 10.8% | 1着:8番／2着:2番／3着:7番 | 複勝／ワイド | 10000 | 0 | 9450 | -550 |
| 12-26 17:45 | NAR nar-20261226-31-06 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎7 マイネルトレマーズ 21.0% / ○10 マイネルビジョン 17.4% / ▲2 カレンロマチェンコ 16.9% / △8 キーチデッドミラー 16.1% / ★6 ホウオウサンデー 10.8% | 1着:8番／2着:2番／3着:7番 | ワイド | 10000 | 0 | 7450 | -2550 |
| 12-26 17:45 | NAR nar-20261226-31-06 | strong_logistic_c010_v2 | S4_trio_leverage | ◎7 マイネルトレマーズ 21.0% / ○10 マイネルビジョン 17.4% / ▲2 カレンロマチェンコ 16.9% / △8 キーチデッドミラー 16.1% / ★6 ホウオウサンデー 10.8% | 1着:8番／2着:2番／3着:7番 | 複勝／ワイド | 10000 | 0 | 7100 | -2900 |
| 12-26 17:45 | NAR nar-20261226-31-06 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎7 マイネルトレマーズ 21.0% / ○10 マイネルビジョン 17.4% / ▲2 カレンロマチェンコ 16.9% / △8 キーチデッドミラー 16.1% / ★6 ホウオウサンデー 10.8% | 1着:8番／2着:2番／3着:7番 | ワイド | 10000 | 0 | 7450 | -2550 |
| 12-26 17:45 | NAR nar-20261226-31-06 | strong_logistic_c010_v2 | S6_equalized_win | ◎7 マイネルトレマーズ 21.0% / ○10 マイネルビジョン 17.4% / ▲2 カレンロマチェンコ 16.9% / △8 キーチデッドミラー 16.1% / ★6 ホウオウサンデー 10.8% | 1着:8番／2着:2番／3着:7番 | 単勝 | 10000 | 0 | 7000 | -3000 |
| 12-26 17:35 | NAR nar-20261226-32-06 | race_relative_calibrated_v4 | S1_equal_5types | ◎6 ビサイレント 33.6% / ○3 ヴァンロゼ 21.4% / ▲11 パンツタイショウ 11.3% / △2 フェレスアダマス 11.0% / ★7 テイエムプレミラン 8.3% | 1着:6番／2着:8番／3着:9番 | 単勝／複勝 | 10000 | 0 | 6600 | -3400 |
| 12-26 17:35 | NAR nar-20261226-32-06 | race_relative_calibrated_v4 | S2_core_low_variance | ◎6 ビサイレント 33.6% / ○3 ヴァンロゼ 21.4% / ▲11 パンツタイショウ 11.3% / △2 フェレスアダマス 11.0% / ★7 テイエムプレミラン 8.3% | 1着:6番／2着:8番／3着:9番 | 複勝／単勝 | 10000 | 0 | 8600 | -1400 |
| 12-26 17:35 | NAR nar-20261226-32-06 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎6 ビサイレント 33.6% / ○3 ヴァンロゼ 21.4% / ▲11 パンツタイショウ 11.3% / △2 フェレスアダマス 11.0% / ★7 テイエムプレミラン 8.3% | 1着:6番／2着:8番／3着:9番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 17:35 | NAR nar-20261226-32-06 | race_relative_calibrated_v4 | S4_trio_leverage | ◎6 ビサイレント 33.6% / ○3 ヴァンロゼ 21.4% / ▲11 パンツタイショウ 11.3% / △2 フェレスアダマス 11.0% / ★7 テイエムプレミラン 8.3% | 1着:6番／2着:8番／3着:9番 | 単勝／複勝 | 10000 | 0 | 7600 | -2400 |
| 12-26 17:35 | NAR nar-20261226-32-06 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎6 ビサイレント 33.6% / ○3 ヴァンロゼ 21.4% / ▲11 パンツタイショウ 11.3% / △2 フェレスアダマス 11.0% / ★7 テイエムプレミラン 8.3% | 1着:6番／2着:8番／3着:9番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 17:35 | NAR nar-20261226-32-06 | race_relative_calibrated_v4 | S6_equalized_win | ◎6 ビサイレント 33.6% / ○3 ヴァンロゼ 21.4% / ▲11 パンツタイショウ 11.3% / △2 フェレスアダマス 11.0% / ★7 テイエムプレミラン 8.3% | 1着:6番／2着:8番／3着:9番 | 単勝 | 10000 | 0 | 9720 | -280 |
| 12-26 17:35 | NAR nar-20261226-32-06 | strong_logistic_c010_v2 | S1_equal_5types | ◎7 テイエムプレミラン 20.1% / ○9 マナスカイ 13.0% / ▲6 ビサイレント 12.8% / △2 フェレスアダマス 10.9% / ★1 ビヨンドザバラード 10.8% | 1着:6番／2着:8番／3着:9番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 17:35 | NAR nar-20261226-32-06 | strong_logistic_c010_v2 | S2_core_low_variance | ◎7 テイエムプレミラン 20.1% / ○9 マナスカイ 13.0% / ▲6 ビサイレント 12.8% / △2 フェレスアダマス 10.9% / ★1 ビヨンドザバラード 10.8% | 1着:6番／2着:8番／3着:9番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 17:35 | NAR nar-20261226-32-06 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎7 テイエムプレミラン 20.1% / ○9 マナスカイ 13.0% / ▲6 ビサイレント 12.8% / △2 フェレスアダマス 10.9% / ★1 ビヨンドザバラード 10.8% | 1着:6番／2着:8番／3着:9番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 17:35 | NAR nar-20261226-32-06 | strong_logistic_c010_v2 | S4_trio_leverage | ◎7 テイエムプレミラン 20.1% / ○9 マナスカイ 13.0% / ▲6 ビサイレント 12.8% / △2 フェレスアダマス 10.9% / ★1 ビヨンドザバラード 10.8% | 1着:6番／2着:8番／3着:9番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 17:35 | NAR nar-20261226-32-06 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎7 テイエムプレミラン 20.1% / ○9 マナスカイ 13.0% / ▲6 ビサイレント 12.8% / △2 フェレスアダマス 10.9% / ★1 ビヨンドザバラード 10.8% | 1着:6番／2着:8番／3着:9番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 17:35 | NAR nar-20261226-32-06 | strong_logistic_c010_v2 | S6_equalized_win | ◎7 テイエムプレミラン 20.1% / ○9 マナスカイ 13.0% / ▲6 ビサイレント 12.8% / △2 フェレスアダマス 10.9% / ★1 ビヨンドザバラード 10.8% | 1着:6番／2着:8番／3着:9番 | 単勝 | 10000 | 0 | 9540 | -460 |
| 12-26 17:15 | NAR nar-20261226-31-05 | race_relative_calibrated_v4 | S1_equal_5types | ◎2 シンメドリーム 27.8% / ○9 ドルチェフォルト 13.1% / ▲5 ハルガキタ 12.3% / △4 フユノライ 11.8% / ★1 ブラックカレント 10.7% | 1着:10番／2着:1番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 17:15 | NAR nar-20261226-31-05 | race_relative_calibrated_v4 | S2_core_low_variance | ◎2 シンメドリーム 27.8% / ○9 ドルチェフォルト 13.1% / ▲5 ハルガキタ 12.3% / △4 フユノライ 11.8% / ★1 ブラックカレント 10.7% | 1着:10番／2着:1番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 17:15 | NAR nar-20261226-31-05 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎2 シンメドリーム 27.8% / ○9 ドルチェフォルト 13.1% / ▲5 ハルガキタ 12.3% / △4 フユノライ 11.8% / ★1 ブラックカレント 10.7% | 1着:10番／2着:1番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 17:15 | NAR nar-20261226-31-05 | race_relative_calibrated_v4 | S4_trio_leverage | ◎2 シンメドリーム 27.8% / ○9 ドルチェフォルト 13.1% / ▲5 ハルガキタ 12.3% / △4 フユノライ 11.8% / ★1 ブラックカレント 10.7% | 1着:10番／2着:1番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 17:15 | NAR nar-20261226-31-05 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎2 シンメドリーム 27.8% / ○9 ドルチェフォルト 13.1% / ▲5 ハルガキタ 12.3% / △4 フユノライ 11.8% / ★1 ブラックカレント 10.7% | 1着:10番／2着:1番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 17:15 | NAR nar-20261226-31-05 | race_relative_calibrated_v4 | S6_equalized_win | ◎2 シンメドリーム 27.8% / ○9 ドルチェフォルト 13.1% / ▲5 ハルガキタ 12.3% / △4 フユノライ 11.8% / ★1 ブラックカレント 10.7% | 1着:10番／2着:1番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 17:15 | NAR nar-20261226-31-05 | strong_logistic_c010_v2 | S1_equal_5types | ◎3 ジャックアーサー 18.2% / ○2 シンメドリーム 16.6% / ▲10 ベアマグナム 13.3% / △9 ドルチェフォルト 10.2% / ★4 フユノライ 9.3% | 1着:10番／2着:1番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 17:15 | NAR nar-20261226-31-05 | strong_logistic_c010_v2 | S2_core_low_variance | ◎3 ジャックアーサー 18.2% / ○2 シンメドリーム 16.6% / ▲10 ベアマグナム 13.3% / △9 ドルチェフォルト 10.2% / ★4 フユノライ 9.3% | 1着:10番／2着:1番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 17:15 | NAR nar-20261226-31-05 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎3 ジャックアーサー 18.2% / ○2 シンメドリーム 16.6% / ▲10 ベアマグナム 13.3% / △9 ドルチェフォルト 10.2% / ★4 フユノライ 9.3% | 1着:10番／2着:1番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 17:15 | NAR nar-20261226-31-05 | strong_logistic_c010_v2 | S4_trio_leverage | ◎3 ジャックアーサー 18.2% / ○2 シンメドリーム 16.6% / ▲10 ベアマグナム 13.3% / △9 ドルチェフォルト 10.2% / ★4 フユノライ 9.3% | 1着:10番／2着:1番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 17:15 | NAR nar-20261226-31-05 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎3 ジャックアーサー 18.2% / ○2 シンメドリーム 16.6% / ▲10 ベアマグナム 13.3% / △9 ドルチェフォルト 10.2% / ★4 フユノライ 9.3% | 1着:10番／2着:1番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 17:15 | NAR nar-20261226-31-05 | strong_logistic_c010_v2 | S6_equalized_win | ◎3 ジャックアーサー 18.2% / ○2 シンメドリーム 16.6% / ▲10 ベアマグナム 13.3% / △9 ドルチェフォルト 10.2% / ★4 フユノライ 9.3% | 1着:10番／2着:1番／3着:4番 | 単勝 | 10000 | 0 | 10140 | 140 |
| 12-26 17:10 | NAR nar-20261226-11-12 | race_relative_calibrated_v4 | S1_equal_5types | ◎3 フォーエリーゼ 21.3% / ○1 サクラトップマンボ 17.2% / ▲5 モズユイユイ 15.3% / △12 ゴールドハーディス 11.5% / ★10 ヴィヴィッドムーン 10.6% | 1着:1番／2着:6番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 17:10 | NAR nar-20261226-11-12 | race_relative_calibrated_v4 | S2_core_low_variance | ◎3 フォーエリーゼ 21.3% / ○1 サクラトップマンボ 17.2% / ▲5 モズユイユイ 15.3% / △12 ゴールドハーディス 11.5% / ★10 ヴィヴィッドムーン 10.6% | 1着:1番／2着:6番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 17:10 | NAR nar-20261226-11-12 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎3 フォーエリーゼ 21.3% / ○1 サクラトップマンボ 17.2% / ▲5 モズユイユイ 15.3% / △12 ゴールドハーディス 11.5% / ★10 ヴィヴィッドムーン 10.6% | 1着:1番／2着:6番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 17:10 | NAR nar-20261226-11-12 | race_relative_calibrated_v4 | S4_trio_leverage | ◎3 フォーエリーゼ 21.3% / ○1 サクラトップマンボ 17.2% / ▲5 モズユイユイ 15.3% / △12 ゴールドハーディス 11.5% / ★10 ヴィヴィッドムーン 10.6% | 1着:1番／2着:6番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 17:10 | NAR nar-20261226-11-12 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎3 フォーエリーゼ 21.3% / ○1 サクラトップマンボ 17.2% / ▲5 モズユイユイ 15.3% / △12 ゴールドハーディス 11.5% / ★10 ヴィヴィッドムーン 10.6% | 1着:1番／2着:6番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 17:10 | NAR nar-20261226-11-12 | race_relative_calibrated_v4 | S6_equalized_win | ◎3 フォーエリーゼ 21.3% / ○1 サクラトップマンボ 17.2% / ▲5 モズユイユイ 15.3% / △12 ゴールドハーディス 11.5% / ★10 ヴィヴィッドムーン 10.6% | 1着:1番／2着:6番／3着:12番 | 単勝 | 10000 | 0 | 17670 | 7670 |
| 12-26 17:10 | NAR nar-20261226-11-12 | strong_logistic_c010_v2 | S1_equal_5types | ◎7 サトノバトラー 19.2% / ○3 フォーエリーゼ 13.2% / ▲5 モズユイユイ 11.1% / △6 オプティクス 10.9% / ★12 ゴールドハーディス 8.8% | 1着:1番／2着:6番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 17:10 | NAR nar-20261226-11-12 | strong_logistic_c010_v2 | S2_core_low_variance | ◎7 サトノバトラー 19.2% / ○3 フォーエリーゼ 13.2% / ▲5 モズユイユイ 11.1% / △6 オプティクス 10.9% / ★12 ゴールドハーディス 8.8% | 1着:1番／2着:6番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 17:10 | NAR nar-20261226-11-12 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎7 サトノバトラー 19.2% / ○3 フォーエリーゼ 13.2% / ▲5 モズユイユイ 11.1% / △6 オプティクス 10.9% / ★12 ゴールドハーディス 8.8% | 1着:1番／2着:6番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 17:10 | NAR nar-20261226-11-12 | strong_logistic_c010_v2 | S4_trio_leverage | ◎7 サトノバトラー 19.2% / ○3 フォーエリーゼ 13.2% / ▲5 モズユイユイ 11.1% / △6 オプティクス 10.9% / ★12 ゴールドハーディス 8.8% | 1着:1番／2着:6番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 17:10 | NAR nar-20261226-11-12 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎7 サトノバトラー 19.2% / ○3 フォーエリーゼ 13.2% / ▲5 モズユイユイ 11.1% / △6 オプティクス 10.9% / ★12 ゴールドハーディス 8.8% | 1着:1番／2着:6番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 17:10 | NAR nar-20261226-11-12 | strong_logistic_c010_v2 | S6_equalized_win | ◎7 サトノバトラー 19.2% / ○3 フォーエリーゼ 13.2% / ▲5 モズユイユイ 11.1% / △6 オプティクス 10.9% / ★12 ゴールドハーディス 8.8% | 1着:1番／2着:6番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 17:00 | NAR nar-20261226-32-05 | race_relative_calibrated_v4 | S1_equal_5types | ◎1 ツークフォーゲル 32.0% / ○6 エイシンテムジン 28.2% / ▲9 トルーマンテソーロ 20.5% / △8 スマートラプター 5.7% / ★3 ロードミッドナイト 4.9% | 1着:7番／2着:1番／3着:6番 | 複勝／ワイド | 10000 | 0 | 5250 | -4750 |
| 12-26 17:00 | NAR nar-20261226-32-05 | race_relative_calibrated_v4 | S2_core_low_variance | ◎1 ツークフォーゲル 32.0% / ○6 エイシンテムジン 28.2% / ▲9 トルーマンテソーロ 20.5% / △8 スマートラプター 5.7% / ★3 ロードミッドナイト 4.9% | 1着:7番／2着:1番／3着:6番 | 複勝／ワイド | 10000 | 0 | 7450 | -2550 |
| 12-26 17:00 | NAR nar-20261226-32-05 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎1 ツークフォーゲル 32.0% / ○6 エイシンテムジン 28.2% / ▲9 トルーマンテソーロ 20.5% / △8 スマートラプター 5.7% / ★3 ロードミッドナイト 4.9% | 1着:7番／2着:1番／3着:6番 | ワイド | 10000 | 0 | 3770 | -6230 |
| 12-26 17:00 | NAR nar-20261226-32-05 | race_relative_calibrated_v4 | S4_trio_leverage | ◎1 ツークフォーゲル 32.0% / ○6 エイシンテムジン 28.2% / ▲9 トルーマンテソーロ 20.5% / △8 スマートラプター 5.7% / ★3 ロードミッドナイト 4.9% | 1着:7番／2着:1番／3着:6番 | 複勝／ワイド | 10000 | 0 | 8300 | -1700 |
| 12-26 17:00 | NAR nar-20261226-32-05 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎1 ツークフォーゲル 32.0% / ○6 エイシンテムジン 28.2% / ▲9 トルーマンテソーロ 20.5% / △8 スマートラプター 5.7% / ★3 ロードミッドナイト 4.9% | 1着:7番／2着:1番／3着:6番 | ワイド | 10000 | 0 | 3770 | -6230 |
| 12-26 17:00 | NAR nar-20261226-32-05 | race_relative_calibrated_v4 | S6_equalized_win | ◎1 ツークフォーゲル 32.0% / ○6 エイシンテムジン 28.2% / ▲9 トルーマンテソーロ 20.5% / △8 スマートラプター 5.7% / ★3 ロードミッドナイト 4.9% | 1着:7番／2着:1番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 17:00 | NAR nar-20261226-32-05 | strong_logistic_c010_v2 | S1_equal_5types | ◎6 エイシンテムジン 18.2% / ○8 スマートラプター 17.5% / ▲1 ツークフォーゲル 16.9% / △9 トルーマンテソーロ 16.4% / ★4 テイエムタリスマ 7.9% | 1着:7番／2着:1番／3着:6番 | 複勝／ワイド | 10000 | 0 | 4950 | -5050 |
| 12-26 17:00 | NAR nar-20261226-32-05 | strong_logistic_c010_v2 | S2_core_low_variance | ◎6 エイシンテムジン 18.2% / ○8 スマートラプター 17.5% / ▲1 ツークフォーゲル 16.9% / △9 トルーマンテソーロ 16.4% / ★4 テイエムタリスマ 7.9% | 1着:7番／2着:1番／3着:6番 | 複勝／ワイド | 10000 | 0 | 6950 | -3050 |
| 12-26 17:00 | NAR nar-20261226-32-05 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎6 エイシンテムジン 18.2% / ○8 スマートラプター 17.5% / ▲1 ツークフォーゲル 16.9% / △9 トルーマンテソーロ 16.4% / ★4 テイエムタリスマ 7.9% | 1着:7番／2着:1番／3着:6番 | ワイド | 10000 | 0 | 2600 | -7400 |
| 12-26 17:00 | NAR nar-20261226-32-05 | strong_logistic_c010_v2 | S4_trio_leverage | ◎6 エイシンテムジン 18.2% / ○8 スマートラプター 17.5% / ▲1 ツークフォーゲル 16.9% / △9 トルーマンテソーロ 16.4% / ★4 テイエムタリスマ 7.9% | 1着:7番／2着:1番／3着:6番 | 複勝／ワイド | 10000 | 0 | 5300 | -4700 |
| 12-26 17:00 | NAR nar-20261226-32-05 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎6 エイシンテムジン 18.2% / ○8 スマートラプター 17.5% / ▲1 ツークフォーゲル 16.9% / △9 トルーマンテソーロ 16.4% / ★4 テイエムタリスマ 7.9% | 1着:7番／2着:1番／3着:6番 | ワイド | 10000 | 0 | 5070 | -4930 |
| 12-26 17:00 | NAR nar-20261226-32-05 | strong_logistic_c010_v2 | S6_equalized_win | ◎6 エイシンテムジン 18.2% / ○8 スマートラプター 17.5% / ▲1 ツークフォーゲル 16.9% / △9 トルーマンテソーロ 16.4% / ★4 テイエムタリスマ 7.9% | 1着:7番／2着:1番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 16:40 | NAR nar-20261226-31-04 | race_relative_calibrated_v4 | S1_equal_5types | ◎6 メイショウユズルハ 20.4% / ○1 バスターコール 14.0% / ▲8 ナイトオブバンド 13.9% / △5 クリュメノス 12.6% / ★3 タマモアマルフィ 11.1% | 1着:6番／2着:9番／3着:8番 | 単勝／複勝／ワイド | 10000 | 0 | 8450 | -1550 |
| 12-26 16:40 | NAR nar-20261226-31-04 | race_relative_calibrated_v4 | S2_core_low_variance | ◎6 メイショウユズルハ 20.4% / ○1 バスターコール 14.0% / ▲8 ナイトオブバンド 13.9% / △5 クリュメノス 12.6% / ★3 タマモアマルフィ 11.1% | 1着:6番／2着:9番／3着:8番 | 複勝／単勝／ワイド | 10000 | 0 | 10850 | 850 |
| 12-26 16:40 | NAR nar-20261226-31-04 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎6 メイショウユズルハ 20.4% / ○1 バスターコール 14.0% / ▲8 ナイトオブバンド 13.9% / △5 クリュメノス 12.6% / ★3 タマモアマルフィ 11.1% | 1着:6番／2着:9番／3着:8番 | ワイド | 10000 | 0 | 3000 | -7000 |
| 12-26 16:40 | NAR nar-20261226-31-04 | race_relative_calibrated_v4 | S4_trio_leverage | ◎6 メイショウユズルハ 20.4% / ○1 バスターコール 14.0% / ▲8 ナイトオブバンド 13.9% / △5 クリュメノス 12.6% / ★3 タマモアマルフィ 11.1% | 1着:6番／2着:9番／3着:8番 | 単勝／複勝／ワイド | 10000 | 0 | 8900 | -1100 |
| 12-26 16:40 | NAR nar-20261226-31-04 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎6 メイショウユズルハ 20.4% / ○1 バスターコール 14.0% / ▲8 ナイトオブバンド 13.9% / △5 クリュメノス 12.6% / ★3 タマモアマルフィ 11.1% | 1着:6番／2着:9番／3着:8番 | ワイド | 10000 | 0 | 6000 | -4000 |
| 12-26 16:40 | NAR nar-20261226-31-04 | race_relative_calibrated_v4 | S6_equalized_win | ◎6 メイショウユズルハ 20.4% / ○1 バスターコール 14.0% / ▲8 ナイトオブバンド 13.9% / △5 クリュメノス 12.6% / ★3 タマモアマルフィ 11.1% | 1着:6番／2着:9番／3着:8番 | 単勝 | 10000 | 0 | 8840 | -1160 |
| 12-26 16:40 | NAR nar-20261226-31-04 | strong_logistic_c010_v2 | S1_equal_5types | ◎6 メイショウユズルハ 16.7% / ○8 ナイトオブバンド 15.1% / ▲7 リアルパラダイス 13.4% / △9 プルメリアクヒオ 12.7% / ★1 バスターコール 10.5% | 1着:6番／2着:9番／3着:8番 | 単勝／複勝／馬連／ワイド | 10000 | 0 | 11510 | 1510 |
| 12-26 16:40 | NAR nar-20261226-31-04 | strong_logistic_c010_v2 | S2_core_low_variance | ◎6 メイショウユズルハ 16.7% / ○8 ナイトオブバンド 15.1% / ▲7 リアルパラダイス 13.4% / △9 プルメリアクヒオ 12.7% / ★1 バスターコール 10.5% | 1着:6番／2着:9番／3着:8番 | 複勝／単勝／ワイド | 10000 | 0 | 10850 | 850 |
| 12-26 16:40 | NAR nar-20261226-31-04 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎6 メイショウユズルハ 16.7% / ○8 ナイトオブバンド 15.1% / ▲7 リアルパラダイス 13.4% / △9 プルメリアクヒオ 12.7% / ★1 バスターコール 10.5% | 1着:6番／2着:9番／3着:8番 | 馬連／ワイド | 10000 | 0 | 13920 | 3920 |
| 12-26 16:40 | NAR nar-20261226-31-04 | strong_logistic_c010_v2 | S4_trio_leverage | ◎6 メイショウユズルハ 16.7% / ○8 ナイトオブバンド 15.1% / ▲7 リアルパラダイス 13.4% / △9 プルメリアクヒオ 12.7% / ★1 バスターコール 10.5% | 1着:6番／2着:9番／3着:8番 | 単勝／複勝／ワイド | 10000 | 0 | 11900 | 1900 |
| 12-26 16:40 | NAR nar-20261226-31-04 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎6 メイショウユズルハ 16.7% / ○8 ナイトオブバンド 15.1% / ▲7 リアルパラダイス 13.4% / △9 プルメリアクヒオ 12.7% / ★1 バスターコール 10.5% | 1着:6番／2着:9番／3着:8番 | 複勝／ワイド／単勝 | 10000 | 0 | 10900 | 900 |
| 12-26 16:40 | NAR nar-20261226-31-04 | strong_logistic_c010_v2 | S6_equalized_win | ◎6 メイショウユズルハ 16.7% / ○8 ナイトオブバンド 15.1% / ▲7 リアルパラダイス 13.4% / △9 プルメリアクヒオ 12.7% / ★1 バスターコール 10.5% | 1着:6番／2着:9番／3着:8番 | 単勝 | 10000 | 0 | 8320 | -1680 |
| 12-26 16:35 | NAR nar-20261226-11-11 | race_relative_calibrated_v4 | S1_equal_5types | ◎8 アーリーレッグ 46.0% / ○2 ツアーモデル 23.8% / ▲7 ラヴェイ 17.3% / △1 メイショウメイスイ 2.8% / ★9 キタノリューオー 2.1% | 1着:4番／2着:2番／3着:9番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 16:35 | NAR nar-20261226-11-11 | race_relative_calibrated_v4 | S2_core_low_variance | ◎8 アーリーレッグ 46.0% / ○2 ツアーモデル 23.8% / ▲7 ラヴェイ 17.3% / △1 メイショウメイスイ 2.8% / ★9 キタノリューオー 2.1% | 1着:4番／2着:2番／3着:9番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 16:35 | NAR nar-20261226-11-11 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎8 アーリーレッグ 46.0% / ○2 ツアーモデル 23.8% / ▲7 ラヴェイ 17.3% / △1 メイショウメイスイ 2.8% / ★9 キタノリューオー 2.1% | 1着:4番／2着:2番／3着:9番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 16:35 | NAR nar-20261226-11-11 | race_relative_calibrated_v4 | S4_trio_leverage | ◎8 アーリーレッグ 46.0% / ○2 ツアーモデル 23.8% / ▲7 ラヴェイ 17.3% / △1 メイショウメイスイ 2.8% / ★9 キタノリューオー 2.1% | 1着:4番／2着:2番／3着:9番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 16:35 | NAR nar-20261226-11-11 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎8 アーリーレッグ 46.0% / ○2 ツアーモデル 23.8% / ▲7 ラヴェイ 17.3% / △1 メイショウメイスイ 2.8% / ★9 キタノリューオー 2.1% | 1着:4番／2着:2番／3着:9番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 16:35 | NAR nar-20261226-11-11 | race_relative_calibrated_v4 | S6_equalized_win | ◎8 アーリーレッグ 46.0% / ○2 ツアーモデル 23.8% / ▲7 ラヴェイ 17.3% / △1 メイショウメイスイ 2.8% / ★9 キタノリューオー 2.1% | 1着:4番／2着:2番／3着:9番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 16:35 | NAR nar-20261226-11-11 | strong_logistic_c010_v2 | S1_equal_5types | ◎8 アーリーレッグ 20.7% / ○7 ラヴェイ 20.7% / ▲2 ツアーモデル 17.4% / △9 キタノリューオー 9.2% / ★11 ナムラヴンダー 6.8% | 1着:4番／2着:2番／3着:9番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 16:35 | NAR nar-20261226-11-11 | strong_logistic_c010_v2 | S2_core_low_variance | ◎8 アーリーレッグ 20.7% / ○7 ラヴェイ 20.7% / ▲2 ツアーモデル 17.4% / △9 キタノリューオー 9.2% / ★11 ナムラヴンダー 6.8% | 1着:4番／2着:2番／3着:9番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 16:35 | NAR nar-20261226-11-11 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎8 アーリーレッグ 20.7% / ○7 ラヴェイ 20.7% / ▲2 ツアーモデル 17.4% / △9 キタノリューオー 9.2% / ★11 ナムラヴンダー 6.8% | 1着:4番／2着:2番／3着:9番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 16:35 | NAR nar-20261226-11-11 | strong_logistic_c010_v2 | S4_trio_leverage | ◎8 アーリーレッグ 20.7% / ○7 ラヴェイ 20.7% / ▲2 ツアーモデル 17.4% / △9 キタノリューオー 9.2% / ★11 ナムラヴンダー 6.8% | 1着:4番／2着:2番／3着:9番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 16:35 | NAR nar-20261226-11-11 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎8 アーリーレッグ 20.7% / ○7 ラヴェイ 20.7% / ▲2 ツアーモデル 17.4% / △9 キタノリューオー 9.2% / ★11 ナムラヴンダー 6.8% | 1着:4番／2着:2番／3着:9番 | ― | 10000 | 0 | 0 | -10000 |
| 12-26 16:35 | NAR nar-20261226-11-11 | strong_logistic_c010_v2 | S6_equalized_win | ◎8 アーリーレッグ 20.7% / ○7 ラヴェイ 20.7% / ▲2 ツアーモデル 17.4% / △9 キタノリューオー 9.2% / ★11 ナムラヴンダー 6.8% | 1着:4番／2着:2番／3着:9番 | ― | 10000 | 0 | 0 | -10000 |


## 事後の定量診断研究（Layer A/B）
独立した事後診断。事前封印された昇格用レースを除外し、本番判定や配分を書き換えません。
診断入力コミット: dc998e4ef9ea8c128717600ed40bfdc8b197ab22。候補取得 179 R、封印済み除外 704 R。
定量診断データSHA: cab8443a17dba8688a30cf3c1852f2955fa4d4240c69cbfaefd152c48768f85b
JRA: 適格精算 20 R、採点 0 R / 0 開催日。判定なし（標本不足または未計測）。
NAR: 適格精算 159 R、採点 102 R / 14 開催日。診断あり。
仮説 6 件、PR候補 0 件。


[統合研究モニターへ戻る](UNIFIED_MONITOR.md)
