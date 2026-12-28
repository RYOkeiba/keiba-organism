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
NAR: 稼働モデル race_relative_calibrated_v4。適格学習 849件（学習済み）、候補 なし、比較 0件。新候補なし。
前の試験: race_relative_calibrated_v4 対 非公開の研究対照、300件。
昇格後監視: 標本不足（384件）。自動切戻しなし。前版の保存済み証跡と再現結果の照合が必要。

## 当日・今後の予想（JST）
| 発走 | 場コード・レース | 状態 | モデル | 印・馬名・勝率 | S5の仮想配分・理由／S1の対照 |
|---|---|---|---|---|---|
| 12-28 10:30 | NAR 23 / 1R | 精算済 | race_relative_calibrated_v4 / S1_equal_5types | ◎8 サンマルオブウォー 56.2% / ○3 アルミーラ 18.9% / ▲1 シファル 7.3% / △2 ハナノクロコ 4.5% / ★6 スマイリングキング 3.4% | 単勝 8 ¥2,000 / 複勝 8 ¥3,000 / 馬連 3-8 ¥700 / 馬連 1-8 ¥700 / 馬連 2-8 ¥600 / ワイド 3-8 ¥1,500 / ワイド 1-8 ¥1,500。未投資 ¥0。三連複を外し、単勝2,000円・複勝3,000円・馬連2,000円・ワイド3,000円。 |
| 12-28 10:30 | NAR 23 / 1R | 精算済 | race_relative_calibrated_v4 / S5_adaptive_allocator | ◎8 サンマルオブウォー 56.2% / ○3 アルミーラ 18.9% / ▲1 シファル 7.3% / △2 ハナノクロコ 4.5% / ★6 スマイリングキング 3.4% | 単勝 8 ¥5,000 / 馬連 3-8 ¥1,900 / 馬連 1-8 ¥700 / 馬連 2-8 ¥400 / 複勝 8 ¥2,000。未投資 ¥0。首位優勢なので、単勝5,000円・馬連3,000円・◎複勝2,000円。 p1=0.562、上位差=0.373、エントロピー=0.682。 |
| 12-28 10:30 | NAR 23 / 1R | 精算済 | strong_logistic_c010_v2 / S1_equal_5types | ◎8 サンマルオブウォー 30.0% / ○3 アルミーラ 17.4% / ▲1 シファル 12.7% / △6 スマイリングキング 12.7% / ★7 スティルアイライズ 8.9% | 単勝 8 ¥2,000 / 複勝 8 ¥3,000 / 馬連 3-8 ¥700 / 馬連 1-8 ¥700 / 馬連 6-8 ¥600 / ワイド 3-8 ¥1,500 / ワイド 1-8 ¥1,500。未投資 ¥0。三連複を外し、単勝2,000円・複勝3,000円・馬連2,000円・ワイド3,000円。 |
| 12-28 10:30 | NAR 23 / 1R | 精算済 | strong_logistic_c010_v2 / S5_adaptive_allocator | ◎8 サンマルオブウォー 30.0% / ○3 アルミーラ 17.4% / ▲1 シファル 12.7% / △6 スマイリングキング 12.7% / ★7 スティルアイライズ 8.9% | ワイド 3-8 ¥4,500 / ワイド 1-8 ¥3,500 / 馬連 3-8 ¥800 / 馬連 1-8 ¥600 / 馬連 6-8 ¥600。未投資 ¥0。予測が分散しているため、ワイド8,000円・馬連2,000円を仮想配分。 p1=0.300、上位差=0.125、エントロピー=0.920。 |
| 12-28 11:00 | NAR 23 / 2R | 発走前ロック | race_relative_calibrated_v4 / S1_equal_5types | ◎5 デコニミカヅキ 60.7% / ○6 マネーマネー 22.3% / ▲4 シンプウミホノ 4.5% / △3 スタールル 3.7% / ★7 フジノアルファ 3.5% | 単勝 5 ¥2,000 / 複勝 5 ¥3,000 / 馬連 5-6 ¥700 / 馬連 4-5 ¥700 / 馬連 3-5 ¥600 / ワイド 5-6 ¥1,500 / ワイド 4-5 ¥1,500。未投資 ¥0。三連複を外し、単勝2,000円・複勝3,000円・馬連2,000円・ワイド3,000円。 |
| 12-28 11:00 | NAR 23 / 2R | 発走前ロック | race_relative_calibrated_v4 / S5_adaptive_allocator | ◎5 デコニミカヅキ 60.7% / ○6 マネーマネー 22.3% / ▲4 シンプウミホノ 4.5% / △3 スタールル 3.7% / ★7 フジノアルファ 3.5% | 単勝 5 ¥5,000 / 馬連 5-6 ¥2,200 / 馬連 4-5 ¥400 / 馬連 3-5 ¥400 / 複勝 5 ¥2,000。未投資 ¥0。首位優勢なので、単勝5,000円・馬連3,000円・◎複勝2,000円。 p1=0.607、上位差=0.384、エントロピー=0.590。 |
| 12-28 11:00 | NAR 23 / 2R | 発走前ロック | strong_logistic_c010_v2 / S1_equal_5types | ◎6 マネーマネー 36.9% / ○8 ダンストンチアーズ 11.4% / ▲5 デコニミカヅキ 11.0% / △4 シンプウミホノ 10.9% / ★2 フォセットジェンヌ 10.8% | 単勝 6 ¥2,000 / 複勝 6 ¥3,000 / 馬連 6-8 ¥700 / 馬連 5-6 ¥700 / 馬連 4-6 ¥600 / ワイド 6-8 ¥1,500 / ワイド 5-6 ¥1,500。未投資 ¥0。三連複を外し、単勝2,000円・複勝3,000円・馬連2,000円・ワイド3,000円。 |
| 12-28 11:00 | NAR 23 / 2R | 発走前ロック | strong_logistic_c010_v2 / S5_adaptive_allocator | ◎6 マネーマネー 36.9% / ○8 ダンストンチアーズ 11.4% / ▲5 デコニミカヅキ 11.0% / △4 シンプウミホノ 10.9% / ★2 フォセットジェンヌ 10.8% | ワイド 6-8 ¥2,000 / ワイド 5-6 ¥2,000 / ワイド 4-6 ¥2,000 / 馬連 6-8 ¥1,400 / 馬連 5-6 ¥1,300 / 馬連 4-6 ¥1,300。未投資 ¥0。上位が競るためワイド・馬連へ配分。 p1=0.369、上位差=0.256、エントロピー=0.892。 |
| 12-28 11:30 | NAR 23 / 3R | 発走前ロック | race_relative_calibrated_v4 / S1_equal_5types | ◎5 キタノマテンロウ 55.0% / ○1 エムワンワークス 20.9% / ▲3 サコクノクインビー 9.0% / △7 タマモシルエット 4.6% / ★2 エイシンキンザザ 4.3% | 単勝 5 ¥2,000 / 複勝 5 ¥3,000 / 馬連 1-5 ¥700 / 馬連 3-5 ¥700 / 馬連 5-7 ¥600 / ワイド 1-5 ¥1,500 / ワイド 3-5 ¥1,500。未投資 ¥0。三連複を外し、単勝2,000円・複勝3,000円・馬連2,000円・ワイド3,000円。 |
| 12-28 11:30 | NAR 23 / 3R | 発走前ロック | race_relative_calibrated_v4 / S5_adaptive_allocator | ◎5 キタノマテンロウ 55.0% / ○1 エムワンワークス 20.9% / ▲3 サコクノクインビー 9.0% / △7 タマモシルエット 4.6% / ★2 エイシンキンザザ 4.3% | 単勝 5 ¥5,000 / 馬連 1-5 ¥1,800 / 馬連 3-5 ¥800 / 馬連 5-7 ¥400 / 複勝 5 ¥2,000。未投資 ¥0。首位優勢なので、単勝5,000円・馬連3,000円・◎複勝2,000円。 p1=0.550、上位差=0.342、エントロピー=0.663。 |
| 12-28 11:30 | NAR 23 / 3R | 発走前ロック | strong_logistic_c010_v2 / S1_equal_5types | ◎3 サコクノクインビー 24.4% / ○5 キタノマテンロウ 19.3% / ▲7 タマモシルエット 17.4% / △2 エイシンキンザザ 13.9% / ★1 エムワンワークス 10.1% | 単勝 3 ¥2,000 / 複勝 3 ¥3,000 / 馬連 3-5 ¥700 / 馬連 3-7 ¥700 / 馬連 2-3 ¥600 / ワイド 3-5 ¥1,500 / ワイド 3-7 ¥1,500。未投資 ¥0。三連複を外し、単勝2,000円・複勝3,000円・馬連2,000円・ワイド3,000円。 |
| 12-28 11:30 | NAR 23 / 3R | 発走前ロック | strong_logistic_c010_v2 / S5_adaptive_allocator | ◎3 サコクノクインビー 24.4% / ○5 キタノマテンロウ 19.3% / ▲7 タマモシルエット 17.4% / △2 エイシンキンザザ 13.9% / ★1 エムワンワークス 10.1% | ワイド 3-5 ¥4,200 / ワイド 3-7 ¥3,800 / 馬連 3-5 ¥800 / 馬連 3-7 ¥700 / 馬連 2-3 ¥500。未投資 ¥0。予測が分散しているため、ワイド8,000円・馬連2,000円を仮想配分。 p1=0.244、上位差=0.051、エントロピー=0.918。 |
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
| 12-29 10:35 | NAR 11 / 1R | 未ロック | ― | ― | ― |
| 12-29 10:40 | NAR 27 / 1R | 未ロック | ― | ― | ― |
| 12-29 10:45 | NAR 23 / 1R | 未ロック | ― | ― | ― |
| 12-29 10:50 | NAR 20 / 1R | 未ロック | ― | ― | ― |
| 12-29 11:10 | NAR 27 / 2R | 未ロック | ― | ― | ― |
| 12-29 11:15 | NAR 11 / 2R | 未ロック | ― | ― | ― |
| 12-29 11:20 | NAR 23 / 2R | 未ロック | ― | ― | ― |
| 12-29 11:25 | NAR 20 / 2R | 未ロック | ― | ― | ― |
| 12-29 11:40 | NAR 27 / 3R | 未ロック | ― | ― | ― |
| 12-29 11:50 | NAR 11 / 3R | 未ロック | ― | ― | ― |
| 12-29 11:50 | NAR 23 / 3R | 未ロック | ― | ― | ― |
| 12-29 12:00 | NAR 20 / 3R | 未ロック | ― | ― | ― |
| 12-29 12:10 | NAR 27 / 4R | 未ロック | ― | ― | ― |
| 12-29 12:25 | NAR 23 / 4R | 未ロック | ― | ― | ― |
| 12-29 12:30 | NAR 11 / 4R | 未ロック | ― | ― | ― |
| 12-29 12:35 | NAR 20 / 4R | 未ロック | ― | ― | ― |
| 12-29 12:40 | NAR 27 / 5R | 未ロック | ― | ― | ― |
| 12-29 12:55 | NAR 23 / 5R | 未ロック | ― | ― | ― |
| 12-29 13:05 | NAR 11 / 5R | 未ロック | ― | ― | ― |
| 12-29 13:10 | NAR 20 / 5R | 未ロック | ― | ― | ― |
| 12-29 13:10 | NAR 27 / 6R | 未ロック | ― | ― | ― |
| 12-29 13:25 | NAR 23 / 6R | 未ロック | ― | ― | ― |
| 12-29 13:35 | NAR 11 / 6R | 未ロック | ― | ― | ― |
| 12-29 13:40 | NAR 27 / 7R | 未ロック | ― | ― | ― |
| 12-29 13:45 | NAR 20 / 6R | 未ロック | ― | ― | ― |
| 12-29 13:55 | NAR 23 / 7R | 未ロック | ― | ― | ― |
| 12-29 14:10 | NAR 11 / 7R | 未ロック | ― | ― | ― |
| 12-29 14:15 | NAR 27 / 8R | 未ロック | ― | ― | ― |
| 12-29 14:20 | NAR 20 / 7R | 未ロック | ― | ― | ― |
| 12-29 14:30 | NAR 23 / 8R | 未ロック | ― | ― | ― |
| 12-29 14:45 | NAR 27 / 9R | 未ロック | ― | ― | ― |
| 12-29 14:50 | NAR 11 / 8R | 未ロック | ― | ― | ― |
| 12-29 14:55 | NAR 20 / 8R | 未ロック | ― | ― | ― |
| 12-29 15:00 | NAR 31 / 1R | 未ロック | ― | ― | ― |
| 12-29 15:05 | NAR 23 / 9R | 未ロック | ― | ― | ― |
| 12-29 15:20 | NAR 27 / 10R | 未ロック | ― | ― | ― |
| 12-29 15:25 | NAR 11 / 9R | 未ロック | ― | ― | ― |
| 12-29 15:30 | NAR 31 / 2R | 未ロック | ― | ― | ― |
| 12-29 15:35 | NAR 23 / 10R | 未ロック | ― | ― | ― |
| 12-29 15:40 | NAR 20 / 9R | 未ロック | ― | ― | ― |
| 12-29 15:55 | NAR 27 / 11R | 未ロック | ― | ― | ― |
| 12-29 16:00 | NAR 31 / 3R | 未ロック | ― | ― | ― |
| 12-29 16:05 | NAR 11 / 10R | 未ロック | ― | ― | ― |
| 12-29 16:10 | NAR 23 / 11R | 未ロック | ― | ― | ― |
| 12-29 16:25 | NAR 20 / 10R | 未ロック | ― | ― | ― |
| 12-29 16:30 | NAR 31 / 4R | 未ロック | ― | ― | ― |
| 12-29 16:35 | NAR 27 / 12R | 未ロック | ― | ― | ― |
| 12-29 16:40 | NAR 11 / 11R | 未ロック | ― | ― | ― |
| 12-29 17:00 | NAR 31 / 5R | 未ロック | ― | ― | ― |
| 12-29 17:05 | NAR 20 / 11R | 未ロック | ― | ― | ― |
| 12-29 17:10 | NAR 11 / 12R | 未ロック | ― | ― | ― |
| 12-29 17:35 | NAR 31 / 6R | 未ロック | ― | ― | ― |
| 12-29 17:45 | NAR 20 / 12R | 未ロック | ― | ― | ― |
| 12-29 18:10 | NAR 31 / 7R | 未ロック | ― | ― | ― |
| 12-29 18:40 | NAR 31 / 8R | 未ロック | ― | ― | ― |
| 12-29 19:15 | NAR 31 / 9R | 未ロック | ― | ― | ― |
| 12-29 19:45 | NAR 31 / 10R | 未ロック | ― | ― | ― |
| 12-29 20:20 | NAR 31 / 11R | 未ロック | ― | ― | ― |
| 12-29 20:50 | NAR 31 / 12R | 未ロック | ― | ― | ― |
| 12-30 10:25 | NAR 23 / 1R | 未ロック | ― | ― | ― |
| 12-30 10:30 | NAR 11 / 1R | 未ロック | ― | ― | ― |
| 12-30 10:40 | NAR 27 / 1R | 未ロック | ― | ― | ― |
| 12-30 10:55 | NAR 23 / 2R | 未ロック | ― | ― | ― |
| 12-30 11:00 | NAR 20 / 1R | 未ロック | ― | ― | ― |
| 12-30 11:05 | NAR 11 / 2R | 未ロック | ― | ― | ― |
| 12-30 11:10 | NAR 27 / 2R | 未ロック | ― | ― | ― |
| 12-30 11:25 | NAR 23 / 3R | 未ロック | ― | ― | ― |
| 12-30 11:35 | NAR 20 / 2R | 未ロック | ― | ― | ― |
| 12-30 11:40 | NAR 27 / 3R | 未ロック | ― | ― | ― |
| 12-30 11:45 | NAR 11 / 3R | 未ロック | ― | ― | ― |
| 12-30 11:55 | NAR 23 / 4R | 未ロック | ― | ― | ― |
| 12-30 12:10 | NAR 20 / 3R | 未ロック | ― | ― | ― |
| 12-30 12:10 | NAR 27 / 4R | 未ロック | ― | ― | ― |
| 12-30 12:20 | NAR 11 / 4R | 未ロック | ― | ― | ― |
| 12-30 12:25 | NAR 23 / 5R | 未ロック | ― | ― | ― |
| 12-30 12:40 | NAR 27 / 5R | 未ロック | ― | ― | ― |
| 12-30 12:45 | NAR 20 / 4R | 未ロック | ― | ― | ― |
| 12-30 12:55 | NAR 11 / 5R | 未ロック | ― | ― | ― |
| 12-30 13:00 | NAR 23 / 6R | 未ロック | ― | ― | ― |
| 12-30 13:10 | NAR 27 / 6R | 未ロック | ― | ― | ― |
| 12-30 13:20 | NAR 20 / 5R | 未ロック | ― | ― | ― |
| 12-30 13:30 | NAR 11 / 6R | 未ロック | ― | ― | ― |
| 12-30 13:35 | NAR 23 / 7R | 未ロック | ― | ― | ― |
| 12-30 13:45 | NAR 27 / 7R | 未ロック | ― | ― | ― |
| 12-30 13:55 | NAR 20 / 6R | 未ロック | ― | ― | ― |
| 12-30 14:05 | NAR 11 / 7R | 未ロック | ― | ― | ― |
| 12-30 14:10 | NAR 23 / 8R | 未ロック | ― | ― | ― |
| 12-30 14:20 | NAR 27 / 8R | 未ロック | ― | ― | ― |
| 12-30 14:30 | NAR 20 / 7R | 未ロック | ― | ― | ― |
| 12-30 14:40 | NAR 11 / 8R | 未ロック | ― | ― | ― |
| 12-30 14:45 | NAR 23 / 9R | 未ロック | ― | ― | ― |
| 12-30 14:55 | NAR 27 / 9R | 未ロック | ― | ― | ― |
| 12-30 15:05 | NAR 20 / 8R | 未ロック | ― | ― | ― |
| 12-30 15:15 | NAR 11 / 9R | 未ロック | ― | ― | ― |
| 12-30 15:20 | NAR 23 / 10R | 未ロック | ― | ― | ― |
| 12-30 15:30 | NAR 27 / 10R | 未ロック | ― | ― | ― |
| 12-30 15:45 | NAR 20 / 9R | 未ロック | ― | ― | ― |
| 12-30 15:50 | NAR 11 / 10R | 未ロック | ― | ― | ― |
| 12-30 15:55 | NAR 23 / 11R | 未ロック | ― | ― | ― |
| 12-30 16:05 | NAR 27 / 11R | 未ロック | ― | ― | ― |
| 12-30 16:25 | NAR 11 / 11R | 未ロック | ― | ― | ― |
| 12-30 16:30 | NAR 20 / 10R | 未ロック | ― | ― | ― |
| 12-30 16:40 | NAR 27 / 12R | 未ロック | ― | ― | ― |
| 12-30 17:00 | NAR 11 / 12R | 未ロック | ― | ― | ― |
| 12-30 17:10 | NAR 20 / 11R | 未ロック | ― | ― | ― |
| 12-30 17:50 | NAR 20 / 12R | 未ロック | ― | ― | ― |
| 12-31 10:40 | NAR 27 / 1R | 未ロック | ― | ― | ― |
| 12-31 11:10 | NAR 27 / 2R | 未ロック | ― | ― | ― |
| 12-31 11:40 | NAR 27 / 3R | 未ロック | ― | ― | ― |
| 12-31 12:10 | NAR 27 / 4R | 未ロック | ― | ― | ― |
| 12-31 12:40 | NAR 27 / 5R | 未ロック | ― | ― | ― |
| 12-31 13:10 | NAR 27 / 6R | 未ロック | ― | ― | ― |
| 12-31 13:45 | NAR 27 / 7R | 未ロック | ― | ― | ― |
| 12-31 13:45 | NAR 31 / 1R | 未ロック | ― | ― | ― |
| 12-31 14:15 | NAR 31 / 2R | 未ロック | ― | ― | ― |
| 12-31 14:20 | NAR 27 / 8R | 未ロック | ― | ― | ― |
| 12-31 14:45 | NAR 31 / 3R | 未ロック | ― | ― | ― |
| 12-31 14:55 | NAR 27 / 9R | 未ロック | ― | ― | ― |
| 12-31 15:15 | NAR 31 / 4R | 未ロック | ― | ― | ― |
| 12-31 15:30 | NAR 27 / 10R | 未ロック | ― | ― | ― |
| 12-31 15:50 | NAR 31 / 5R | 未ロック | ― | ― | ― |
| 12-31 16:05 | NAR 27 / 11R | 未ロック | ― | ― | ― |
| 12-31 16:20 | NAR 31 / 6R | 未ロック | ― | ― | ― |
| 12-31 16:42 | NAR 27 / 12R | 未ロック | ― | ― | ― |
| 12-31 16:55 | NAR 31 / 7R | 未ロック | ― | ― | ― |
| 12-31 17:30 | NAR 31 / 8R | 未ロック | ― | ― | ― |
| 12-31 18:10 | NAR 31 / 9R | 未ロック | ― | ― | ― |
| 12-31 18:40 | NAR 31 / 10R | 未ロック | ― | ― | ― |
| 12-31 19:15 | NAR 31 / 11R | 未ロック | ― | ― | ― |
| 12-31 19:50 | NAR 31 / 12R | 未ロック | ― | ― | ― |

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
| NAR | baseline | S1_equal_5types | 478 | 0.0% | 62.6% | 33.5% | 4780000 | 10200 | 3649660 | -1120140 | -23.5%（版混在・区間なし） | 1155700 | 100.34 | -0.234 |
| NAR | baseline | S2_core_low_variance | 478 | 0.0% | 62.6% | 28.5% | 4780000 | 4500 | 3635050 | -1140450 | -23.9%（版混在・区間なし） | 1160300 | 81.26 | -0.294 |
| NAR | baseline | S3_quinella_wide_focus | 478 | 0.0% | 55.0% | 26.6% | 4780000 | 25300 | 3719070 | -1035630 | -21.8%（版混在・区間なし） | 1106670 | 154.84 | -0.142 |
| NAR | baseline | S4_trio_leverage | 478 | 0.0% | 62.6% | 29.1% | 4780000 | 5000 | 3718900 | -1056100 | -22.1%（版混在・区間なし） | 1080800 | 101.01 | -0.219 |
| NAR | baseline | S5_adaptive_allocator | 478 | 0.0% | 57.5% | 29.1% | 4780000 | 20500 | 3836620 | -922880 | -19.4%（版混在・区間なし） | 983370 | 165.43 | -0.118 |
| NAR | shadow | S1_equal_5types | 847 | 0.0% | 57.8% | 35.2% | 8470000 | 131200 | 6140730 | -2198070 | -26.4%（版混在・区間なし） | 2215730 | 137.85 | -0.191 |
| NAR | shadow | S2_core_low_variance | 847 | 0.0% | 57.8% | 28.7% | 8470000 | 126000 | 6386850 | -1957150 | -23.5%（版混在・区間なし） | 2013950 | 114.66 | -0.205 |
| NAR | shadow | S3_quinella_wide_focus | 847 | 0.0% | 46.9% | 26.0% | 8470000 | 144200 | 6167320 | -2158480 | -25.9%（版混在・区間なし） | 2232590 | 211.18 | -0.122 |
| NAR | shadow | S4_trio_leverage | 847 | 0.0% | 57.8% | 29.3% | 8470000 | 124000 | 6540540 | -1805460 | -21.6%（版混在・区間なし） | 2025500 | 142.97 | -0.151 |
| NAR | shadow | S5_adaptive_allocator | 847 | 0.0% | 47.8% | 23.1% | 8470000 | 135600 | 6162880 | -2171520 | -26.1%（版混在・区間なし） | 2273440 | 165.63 | -0.155 |
| TOTAL | baseline | S1_equal_5types | 478 | 0.0% | 62.6% | 33.5% | 4780000 | 10200 | 3649660 | -1120140 | -23.5%（版混在・区間なし） | 1155700 | 100.34 | -0.234 |
| TOTAL | baseline | S2_core_low_variance | 478 | 0.0% | 62.6% | 28.5% | 4780000 | 4500 | 3635050 | -1140450 | -23.9%（版混在・区間なし） | 1160300 | 81.26 | -0.294 |
| TOTAL | baseline | S3_quinella_wide_focus | 478 | 0.0% | 55.0% | 26.6% | 4780000 | 25300 | 3719070 | -1035630 | -21.8%（版混在・区間なし） | 1106670 | 154.84 | -0.142 |
| TOTAL | baseline | S4_trio_leverage | 478 | 0.0% | 62.6% | 29.1% | 4780000 | 5000 | 3718900 | -1056100 | -22.1%（版混在・区間なし） | 1080800 | 101.01 | -0.219 |
| TOTAL | baseline | S5_adaptive_allocator | 478 | 0.0% | 57.5% | 29.1% | 4780000 | 20500 | 3836620 | -922880 | -19.4%（版混在・区間なし） | 983370 | 165.43 | -0.118 |
| TOTAL | shadow | S1_equal_5types | 883 | 0.0% | 57.2% | 34.2% | 8830000 | 131200 | 6464460 | -2234340 | -25.7%（版混在・区間なし） | 2272830 | 140.60 | -0.183 |
| TOTAL | shadow | S2_core_low_variance | 883 | 0.0% | 57.2% | 27.9% | 8830000 | 126000 | 6730650 | -1973350 | -22.7%（版混在・区間なし） | 2013950 | 116.21 | -0.195 |
| TOTAL | shadow | S3_quinella_wide_focus | 883 | 0.0% | 46.4% | 25.1% | 8830000 | 144200 | 6681980 | -2003820 | -23.1%（版混在・区間なし） | 2242350 | 223.28 | -0.103 |
| TOTAL | shadow | S4_trio_leverage | 883 | 0.0% | 56.1% | 28.5% | 8830000 | 124000 | 6596740 | -2109260 | -24.2%（版混在・区間なし） | 2129660 | 140.75 | -0.172 |
| TOTAL | shadow | S5_adaptive_allocator | 883 | 0.0% | 47.2% | 22.4% | 8830000 | 135600 | 6559620 | -2134780 | -24.6%（版混在・区間なし） | 2293510 | 171.38 | -0.141 |
| JRA | shadow | S6_equalized_win | 23 | 0.0% | 52.2% | 17.4% | 230000 | 0 | 238650 | 8650 | 3.8%（標本不足） | 70240 | 176.74 | 0.021 |
| NAR | baseline | S6_equalized_win | 432 | 0.0% | 81.5% | 59.0% | 4320000 | 4100 | 3123920 | -1191980 | -27.6%（-31.9%〜-22.6%） | 1196260 | 51.10 | -0.540 |
| NAR | shadow | S6_equalized_win | 748 | 0.0% | 77.1% | 51.4% | 7480000 | 62400 | 5661990 | -1755610 | -23.7%（版混在・区間なし） | 1832290 | 74.50 | -0.319 |
| TOTAL | baseline | S6_equalized_win | 432 | 0.0% | 81.5% | 59.0% | 4320000 | 4100 | 3123920 | -1191980 | -27.6%（-31.9%〜-22.6%） | 1196260 | 51.10 | -0.540 |
| TOTAL | shadow | S6_equalized_win | 771 | 0.0% | 76.4% | 50.4% | 7710000 | 62400 | 5900640 | -1746960 | -22.8%（版混在・区間なし） | 1832290 | 79.40 | -0.289 |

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
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v2 | S2_core_low_variance | 478 | 0.0% | 62.6% | 28.5% | 4780000 | 4500 | 3635050 | -1140450 | -23.9%（-30.0%〜-16.9%） | 1160300 | 81.26 | -0.294 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v2 | S3_quinella_wide_focus | 478 | 0.0% | 55.0% | 26.6% | 4780000 | 25300 | 3719070 | -1035630 | -21.8%（-33.6%〜-5.6%） | 1106670 | 154.84 | -0.142 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v2 | S4_trio_leverage | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v2 | S5_adaptive_allocator | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v3 | S1_equal_5types | 478 | 0.0% | 62.6% | 33.5% | 4780000 | 10200 | 3649660 | -1120140 | -23.5%（-31.9%〜-13.8%） | 1155700 | 100.34 | -0.234 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v3 | S2_core_low_variance | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v3 | S3_quinella_wide_focus | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v3 | S4_trio_leverage | 478 | 0.0% | 62.6% | 29.1% | 4780000 | 5000 | 3718900 | -1056100 | -22.1%（-29.2%〜-14.1%） | 1080800 | 101.01 | -0.219 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v3 | S5_adaptive_allocator | 478 | 0.0% | 57.5% | 29.1% | 4780000 | 20500 | 3836620 | -922880 | -19.4%（-33.6%〜-2.0%） | 983370 | 165.43 | -0.118 |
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
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v2 | S2_core_low_variance | 478 | 0.0% | 56.2% | 28.1% | 4780000 | 14500 | 3726750 | -1038750 | -21.8%（-34.6%〜-9.6%） | 1038750 | 128.70 | -0.169 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v2 | S3_quinella_wide_focus | 478 | 0.0% | 43.8% | 24.7% | 4780000 | 28000 | 3764840 | -987160 | -20.8%（-43.8%〜10.2%） | 988440 | 262.52 | -0.078 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v2 | S4_trio_leverage | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v2 | S5_adaptive_allocator | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v3 | S1_equal_5types | 478 | 0.0% | 56.2% | 35.4% | 4780000 | 18400 | 3674190 | -1087410 | -22.8%（-38.2%〜-4.1%） | 1087410 | 164.79 | -0.138 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v3 | S2_core_low_variance | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v3 | S3_quinella_wide_focus | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v3 | S4_trio_leverage | 478 | 0.0% | 56.2% | 29.8% | 4780000 | 13000 | 3779700 | -987300 | -20.7%（-35.9%〜-3.9%） | 1007700 | 151.73 | -0.136 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v3 | S5_adaptive_allocator | 478 | 0.0% | 45.5% | 22.0% | 4780000 | 20700 | 3814560 | -944740 | -19.9%（-39.5%〜2.1%） | 1012010 | 199.39 | -0.096 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v2 | S1_equal_5types | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v2 | S2_core_low_variance | 478 | 0.0% | 62.6% | 28.5% | 4780000 | 4500 | 3635050 | -1140450 | -23.9%（-30.0%〜-16.9%） | 1160300 | 81.26 | -0.294 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v2 | S3_quinella_wide_focus | 478 | 0.0% | 55.0% | 26.6% | 4780000 | 25300 | 3719070 | -1035630 | -21.8%（-33.6%〜-5.6%） | 1106670 | 154.84 | -0.142 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v2 | S4_trio_leverage | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v2 | S5_adaptive_allocator | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v3 | S1_equal_5types | 478 | 0.0% | 62.6% | 33.5% | 4780000 | 10200 | 3649660 | -1120140 | -23.5%（-31.9%〜-13.8%） | 1155700 | 100.34 | -0.234 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v3 | S2_core_low_variance | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v3 | S3_quinella_wide_focus | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v3 | S4_trio_leverage | 478 | 0.0% | 62.6% | 29.1% | 4780000 | 5000 | 3718900 | -1056100 | -22.1%（-29.2%〜-14.1%） | 1080800 | 101.01 | -0.219 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v3 | S5_adaptive_allocator | 478 | 0.0% | 57.5% | 29.1% | 4780000 | 20500 | 3836620 | -922880 | -19.4%（-33.6%〜-2.0%） | 983370 | 165.43 | -0.118 |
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
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v2 | S2_core_low_variance | 478 | 0.0% | 56.2% | 28.1% | 4780000 | 14500 | 3726750 | -1038750 | -21.8%（-34.6%〜-9.6%） | 1038750 | 128.70 | -0.169 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v2 | S3_quinella_wide_focus | 478 | 0.0% | 43.8% | 24.7% | 4780000 | 28000 | 3764840 | -987160 | -20.8%（-43.8%〜10.2%） | 988440 | 262.52 | -0.078 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v2 | S4_trio_leverage | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v2 | S5_adaptive_allocator | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v3 | S1_equal_5types | 478 | 0.0% | 56.2% | 35.4% | 4780000 | 18400 | 3674190 | -1087410 | -22.8%（-38.2%〜-4.1%） | 1087410 | 164.79 | -0.138 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v3 | S2_core_low_variance | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v3 | S3_quinella_wide_focus | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v3 | S4_trio_leverage | 478 | 0.0% | 56.2% | 29.8% | 4780000 | 13000 | 3779700 | -987300 | -20.7%（-35.9%〜-3.9%） | 1007700 | 151.73 | -0.136 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v3 | S5_adaptive_allocator | 478 | 0.0% | 45.5% | 22.0% | 4780000 | 20700 | 3814560 | -944740 | -19.9%（-39.5%〜2.1%） | 1012010 | 199.39 | -0.096 |
| JRA | shadow | race_relative_calibrated_v4 | win_odds_equalized_v1 | S6_equalized_win | 23 | 0.0% | 52.2% | 17.4% | 230000 | 0 | 238650 | 8650 | 3.8%（標本不足） | 70240 | 176.74 | 0.021 |
| NAR | baseline | race_relative_calibrated_v4 | win_odds_equalized_v1 | S6_equalized_win | 432 | 0.0% | 81.5% | 59.0% | 4320000 | 4100 | 3123920 | -1191980 | -27.6%（-31.9%〜-22.6%） | 1196260 | 51.10 | -0.540 |
| NAR | shadow | race_relative_calibrated_v4 | win_odds_equalized_v1 | S6_equalized_win | 316 | 0.0% | 82.3% | 59.5% | 3160000 | 55200 | 2478050 | -626750 | -20.2%（-29.4%〜-9.6%） | 722020 | 84.72 | -0.240 |
| NAR | shadow | strong_logistic_c010_v2 | win_odds_equalized_v1 | S6_equalized_win | 432 | 0.0% | 73.4% | 45.6% | 4320000 | 7200 | 3183940 | -1128860 | -26.2%（-31.6%〜-20.3%） | 1135610 | 66.16 | -0.396 |
| TOTAL | baseline | race_relative_calibrated_v4 | win_odds_equalized_v1 | S6_equalized_win | 432 | 0.0% | 81.5% | 59.0% | 4320000 | 4100 | 3123920 | -1191980 | -27.6%（-31.9%〜-22.6%） | 1196260 | 51.10 | -0.540 |
| TOTAL | shadow | race_relative_calibrated_v4 | win_odds_equalized_v1 | S6_equalized_win | 339 | 0.0% | 80.2% | 56.6% | 3390000 | 55200 | 2716700 | -618100 | -18.5%（-28.0%〜-8.0%） | 722020 | 93.72 | -0.199 |
| TOTAL | shadow | strong_logistic_c010_v2 | win_odds_equalized_v1 | S6_equalized_win | 432 | 0.0% | 73.4% | 45.6% | 4320000 | 7200 | 3183940 | -1128860 | -26.2%（-31.6%〜-20.3%） | 1135610 | 66.16 | -0.396 |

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
| NAR | baseline | race_relative_calibrated_v4 | 複勝 | 478 | 297 | 62.1% | 47800 | 0 | 38740 | -9060 | -19.0% | 9340 |
| NAR | baseline | race_relative_calibrated_v4 | 馬連 | 478 | 173 | 36.2% | 143400 | 900 | 118650 | -23850 | -16.7% | 32630 |
| NAR | baseline | race_relative_calibrated_v4 | 三連複 | 478 | 104 | 21.8% | 143400 | 1600 | 87460 | -54340 | -38.3% | 59430 |
| NAR | baseline | race_relative_calibrated_v4 | ワイド | 478 | 229 | 47.9% | 95600 | 300 | 70830 | -24470 | -25.7% | 24990 |
| NAR | baseline | race_relative_calibrated_v4 | 単勝 | 478 | 143 | 29.9% | 47800 | 0 | 31780 | -16020 | -33.5% | 16800 |
| NAR | shadow | race_relative_calibrated_v4 | 複勝 | 369 | 213 | 59.5% | 36900 | 1100 | 29180 | -6620 | -18.5% | 7560 |
| NAR | shadow | race_relative_calibrated_v4 | 馬連 | 369 | 101 | 28.2% | 110700 | 3500 | 59990 | -47210 | -44.0% | 50860 |
| NAR | shadow | race_relative_calibrated_v4 | 三連複 | 369 | 65 | 18.2% | 110700 | 3800 | 61390 | -45510 | -42.6% | 45510 |
| NAR | shadow | race_relative_calibrated_v4 | ワイド | 369 | 146 | 40.8% | 73800 | 2300 | 52300 | -19200 | -26.9% | 22510 |
| NAR | shadow | race_relative_calibrated_v4 | 単勝 | 369 | 108 | 30.2% | 36900 | 1100 | 20830 | -14970 | -41.8% | 15140 |
| NAR | shadow | strong_logistic_c010_v2 | 複勝 | 478 | 265 | 55.6% | 47800 | 100 | 40460 | -7240 | -15.2% | 7250 |
| NAR | shadow | strong_logistic_c010_v2 | 馬連 | 478 | 116 | 24.3% | 143400 | 900 | 112020 | -30480 | -21.4% | 34790 |
| NAR | shadow | strong_logistic_c010_v2 | 三連複 | 478 | 69 | 14.5% | 143400 | 1400 | 87470 | -54530 | -38.4% | 54690 |
| NAR | shadow | strong_logistic_c010_v2 | ワイド | 478 | 172 | 36.1% | 95600 | 500 | 74730 | -20370 | -21.4% | 23030 |
| NAR | shadow | strong_logistic_c010_v2 | 単勝 | 478 | 99 | 20.8% | 47800 | 100 | 29140 | -18560 | -38.9% | 18560 |
| TOTAL | baseline | race_relative_calibrated_v4 | 複勝 | 478 | 297 | 62.1% | 47800 | 0 | 38740 | -9060 | -19.0% | 9340 |
| TOTAL | baseline | race_relative_calibrated_v4 | 馬連 | 478 | 173 | 36.2% | 143400 | 900 | 118650 | -23850 | -16.7% | 32630 |
| TOTAL | baseline | race_relative_calibrated_v4 | 三連複 | 478 | 104 | 21.8% | 143400 | 1600 | 87460 | -54340 | -38.3% | 59430 |
| TOTAL | baseline | race_relative_calibrated_v4 | ワイド | 478 | 229 | 47.9% | 95600 | 300 | 70830 | -24470 | -25.7% | 24990 |
| TOTAL | baseline | race_relative_calibrated_v4 | 単勝 | 478 | 143 | 29.9% | 47800 | 0 | 31780 | -16020 | -33.5% | 16800 |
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
| TOTAL | shadow | strong_logistic_c010_v2 | 複勝 | 478 | 265 | 55.6% | 47800 | 100 | 40460 | -7240 | -15.2% | 7250 |
| TOTAL | shadow | strong_logistic_c010_v2 | 馬連 | 478 | 116 | 24.3% | 143400 | 900 | 112020 | -30480 | -21.4% | 34790 |
| TOTAL | shadow | strong_logistic_c010_v2 | 三連複 | 478 | 69 | 14.5% | 143400 | 1400 | 87470 | -54530 | -38.4% | 54690 |
| TOTAL | shadow | strong_logistic_c010_v2 | ワイド | 478 | 172 | 36.1% | 95600 | 500 | 74730 | -20370 | -21.4% | 23030 |
| TOTAL | shadow | strong_logistic_c010_v2 | 単勝 | 478 | 99 | 20.8% | 47800 | 100 | 29140 | -18560 | -38.9% | 18560 |

## 直近の精算（20レースまで）

| 発走 | レース | モデル | 戦略 | 印 | 確定上位 | 的中券種 | 投資 | 返還 | 払戻 | 純損益 |
|---|---|---|---|---|---|---|---|---|---|---|
| 12-28 10:30 | NAR nar-20261228-23-01 | race_relative_calibrated_v4 | S1_equal_5types | ◎8 サンマルオブウォー 56.2% / ○3 アルミーラ 18.9% / ▲1 シファル 7.3% / △2 ハナノクロコ 4.5% / ★6 スマイリングキング 3.4% | 1着:3番／2着:8番／3着:7番 | 複勝／馬連／ワイド | 10000 | 0 | 9090 | -910 |
| 12-28 10:30 | NAR nar-20261228-23-01 | race_relative_calibrated_v4 | S2_core_low_variance | ◎8 サンマルオブウォー 56.2% / ○3 アルミーラ 18.9% / ▲1 シファル 7.3% / △2 ハナノクロコ 4.5% / ★6 スマイリングキング 3.4% | 1着:3番／2着:8番／3着:7番 | 複勝／ワイド | 10000 | 0 | 8350 | -1650 |
| 12-28 10:30 | NAR nar-20261228-23-01 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎8 サンマルオブウォー 56.2% / ○3 アルミーラ 18.9% / ▲1 シファル 7.3% / △2 ハナノクロコ 4.5% / ★6 スマイリングキング 3.4% | 1着:3番／2着:8番／3着:7番 | 馬連／ワイド | 10000 | 0 | 16580 | 6580 |
| 12-28 10:30 | NAR nar-20261228-23-01 | race_relative_calibrated_v4 | S4_trio_leverage | ◎8 サンマルオブウォー 56.2% / ○3 アルミーラ 18.9% / ▲1 シファル 7.3% / △2 ハナノクロコ 4.5% / ★6 スマイリングキング 3.4% | 1着:3番／2着:8番／3着:7番 | 複勝／ワイド | 10000 | 0 | 10100 | 100 |
| 12-28 10:30 | NAR nar-20261228-23-01 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎8 サンマルオブウォー 56.2% / ○3 アルミーラ 18.9% / ▲1 シファル 7.3% / △2 ハナノクロコ 4.5% / ★6 スマイリングキング 3.4% | 1着:3番／2着:8番／3着:7番 | 馬連／複勝 | 10000 | 0 | 10180 | 180 |
| 12-28 10:30 | NAR nar-20261228-23-01 | strong_logistic_c010_v2 | S1_equal_5types | ◎8 サンマルオブウォー 30.0% / ○3 アルミーラ 17.4% / ▲1 シファル 12.7% / △6 スマイリングキング 12.7% / ★7 スティルアイライズ 8.9% | 1着:3番／2着:8番／3着:7番 | 複勝／馬連／ワイド | 10000 | 0 | 9090 | -910 |
| 12-28 10:30 | NAR nar-20261228-23-01 | strong_logistic_c010_v2 | S2_core_low_variance | ◎8 サンマルオブウォー 30.0% / ○3 アルミーラ 17.4% / ▲1 シファル 12.7% / △6 スマイリングキング 12.7% / ★7 スティルアイライズ 8.9% | 1着:3番／2着:8番／3着:7番 | 複勝／ワイド | 10000 | 0 | 8350 | -1650 |
| 12-28 10:30 | NAR nar-20261228-23-01 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎8 サンマルオブウォー 30.0% / ○3 アルミーラ 17.4% / ▲1 シファル 12.7% / △6 スマイリングキング 12.7% / ★7 スティルアイライズ 8.9% | 1着:3番／2着:8番／3着:7番 | 馬連／ワイド | 10000 | 0 | 11280 | 1280 |
| 12-28 10:30 | NAR nar-20261228-23-01 | strong_logistic_c010_v2 | S4_trio_leverage | ◎8 サンマルオブウォー 30.0% / ○3 アルミーラ 17.4% / ▲1 シファル 12.7% / △6 スマイリングキング 12.7% / ★7 スティルアイライズ 8.9% | 1着:3番／2着:8番／3着:7番 | 複勝／ワイド | 10000 | 0 | 10100 | 100 |
| 12-28 10:30 | NAR nar-20261228-23-01 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎8 サンマルオブウォー 30.0% / ○3 アルミーラ 17.4% / ▲1 シファル 12.7% / △6 スマイリングキング 12.7% / ★7 スティルアイライズ 8.9% | 1着:3番／2着:8番／3着:7番 | ワイド／馬連 | 10000 | 0 | 11910 | 1910 |
| 12-27 20:50 | NAR nar-20261227-32-11 | race_relative_calibrated_v4 | S1_equal_5types | ◎2 ホイッスルベイト 12.7% / ○6 アデリーヌ 8.7% / ▲10 リネンドライブ 8.3% / △5 オスマン 8.1% / ★4 ダイユウハミルトン 7.8% | 1着:12番／2着:10番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 20:50 | NAR nar-20261227-32-11 | race_relative_calibrated_v4 | S2_core_low_variance | ◎2 ホイッスルベイト 12.7% / ○6 アデリーヌ 8.7% / ▲10 リネンドライブ 8.3% / △5 オスマン 8.1% / ★4 ダイユウハミルトン 7.8% | 1着:12番／2着:10番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 20:50 | NAR nar-20261227-32-11 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎2 ホイッスルベイト 12.7% / ○6 アデリーヌ 8.7% / ▲10 リネンドライブ 8.3% / △5 オスマン 8.1% / ★4 ダイユウハミルトン 7.8% | 1着:12番／2着:10番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 20:50 | NAR nar-20261227-32-11 | race_relative_calibrated_v4 | S4_trio_leverage | ◎2 ホイッスルベイト 12.7% / ○6 アデリーヌ 8.7% / ▲10 リネンドライブ 8.3% / △5 オスマン 8.1% / ★4 ダイユウハミルトン 7.8% | 1着:12番／2着:10番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 20:50 | NAR nar-20261227-32-11 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎2 ホイッスルベイト 12.7% / ○6 アデリーヌ 8.7% / ▲10 リネンドライブ 8.3% / △5 オスマン 8.1% / ★4 ダイユウハミルトン 7.8% | 1着:12番／2着:10番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 20:50 | NAR nar-20261227-32-11 | race_relative_calibrated_v4 | S6_equalized_win | ◎2 ホイッスルベイト 12.7% / ○6 アデリーヌ 8.7% / ▲10 リネンドライブ 8.3% / △5 オスマン 8.1% / ★4 ダイユウハミルトン 7.8% | 1着:12番／2着:10番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 20:50 | NAR nar-20261227-32-11 | strong_logistic_c010_v2 | S1_equal_5types | ◎14 ソルトミラクル 9.7% / ○5 オスマン 9.5% / ▲2 ホイッスルベイト 8.7% / △10 リネンドライブ 8.4% / ★1 アイズオンミー 8.2% | 1着:12番／2着:10番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 20:50 | NAR nar-20261227-32-11 | strong_logistic_c010_v2 | S2_core_low_variance | ◎14 ソルトミラクル 9.7% / ○5 オスマン 9.5% / ▲2 ホイッスルベイト 8.7% / △10 リネンドライブ 8.4% / ★1 アイズオンミー 8.2% | 1着:12番／2着:10番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 20:50 | NAR nar-20261227-32-11 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎14 ソルトミラクル 9.7% / ○5 オスマン 9.5% / ▲2 ホイッスルベイト 8.7% / △10 リネンドライブ 8.4% / ★1 アイズオンミー 8.2% | 1着:12番／2着:10番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 20:50 | NAR nar-20261227-32-11 | strong_logistic_c010_v2 | S4_trio_leverage | ◎14 ソルトミラクル 9.7% / ○5 オスマン 9.5% / ▲2 ホイッスルベイト 8.7% / △10 リネンドライブ 8.4% / ★1 アイズオンミー 8.2% | 1着:12番／2着:10番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 20:50 | NAR nar-20261227-32-11 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎14 ソルトミラクル 9.7% / ○5 オスマン 9.5% / ▲2 ホイッスルベイト 8.7% / △10 リネンドライブ 8.4% / ★1 アイズオンミー 8.2% | 1着:12番／2着:10番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 20:50 | NAR nar-20261227-32-11 | strong_logistic_c010_v2 | S6_equalized_win | ◎14 ソルトミラクル 9.7% / ○5 オスマン 9.5% / ▲2 ホイッスルベイト 8.7% / △10 リネンドライブ 8.4% / ★1 アイズオンミー 8.2% | 1着:12番／2着:10番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 20:20 | NAR nar-20261227-32-10 | race_relative_calibrated_v4 | S1_equal_5types | ◎6 シエルブリエ 47.4% / ○8 ダイメイアイ 16.8% / ▲7 オグリマックイーン 10.3% / △2 フユノダイサンカク 7.5% / ★1 フォレストターキン 6.5% | 1着:6番／2着:5番／3着:4番 | 単勝／複勝 | 10000 | 0 | 7300 | -2700 |
| 12-27 20:20 | NAR nar-20261227-32-10 | race_relative_calibrated_v4 | S2_core_low_variance | ◎6 シエルブリエ 47.4% / ○8 ダイメイアイ 16.8% / ▲7 オグリマックイーン 10.3% / △2 フユノダイサンカク 7.5% / ★1 フォレストターキン 6.5% | 1着:6番／2着:5番／3着:4番 | 複勝／単勝 | 10000 | 0 | 9900 | -100 |
| 12-27 20:20 | NAR nar-20261227-32-10 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎6 シエルブリエ 47.4% / ○8 ダイメイアイ 16.8% / ▲7 オグリマックイーン 10.3% / △2 フユノダイサンカク 7.5% / ★1 フォレストターキン 6.5% | 1着:6番／2着:5番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 20:20 | NAR nar-20261227-32-10 | race_relative_calibrated_v4 | S4_trio_leverage | ◎6 シエルブリエ 47.4% / ○8 ダイメイアイ 16.8% / ▲7 オグリマックイーン 10.3% / △2 フユノダイサンカク 7.5% / ★1 フォレストターキン 6.5% | 1着:6番／2着:5番／3着:4番 | 単勝／複勝 | 10000 | 0 | 8600 | -1400 |
| 12-27 20:20 | NAR nar-20261227-32-10 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎6 シエルブリエ 47.4% / ○8 ダイメイアイ 16.8% / ▲7 オグリマックイーン 10.3% / △2 フユノダイサンカク 7.5% / ★1 フォレストターキン 6.5% | 1着:6番／2着:5番／3着:4番 | 単勝／複勝 | 10000 | 0 | 11100 | 1100 |
| 12-27 20:20 | NAR nar-20261227-32-10 | race_relative_calibrated_v4 | S6_equalized_win | ◎6 シエルブリエ 47.4% / ○8 ダイメイアイ 16.8% / ▲7 オグリマックイーン 10.3% / △2 フユノダイサンカク 7.5% / ★1 フォレストターキン 6.5% | 1着:6番／2着:5番／3着:4番 | 単勝 | 10000 | 0 | 11220 | 1220 |
| 12-27 20:20 | NAR nar-20261227-32-10 | strong_logistic_c010_v2 | S1_equal_5types | ◎6 シエルブリエ 28.9% / ○8 ダイメイアイ 16.8% / ▲5 オセアハートマン 14.8% / △7 オグリマックイーン 8.2% / ★10 ショウナンアワード 7.8% | 1着:6番／2着:5番／3着:4番 | 単勝／複勝／馬連／ワイド | 10000 | 0 | 15170 | 5170 |
| 12-27 20:20 | NAR nar-20261227-32-10 | strong_logistic_c010_v2 | S2_core_low_variance | ◎6 シエルブリエ 28.9% / ○8 ダイメイアイ 16.8% / ▲5 オセアハートマン 14.8% / △7 オグリマックイーン 8.2% / ★10 ショウナンアワード 7.8% | 1着:6番／2着:5番／3着:4番 | 複勝／単勝／ワイド | 10000 | 0 | 14550 | 4550 |
| 12-27 20:20 | NAR nar-20261227-32-10 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎6 シエルブリエ 28.9% / ○8 ダイメイアイ 16.8% / ▲5 オセアハートマン 14.8% / △7 オグリマックイーン 8.2% / ★10 ショウナンアワード 7.8% | 1着:6番／2着:5番／3着:4番 | 馬連／ワイド | 10000 | 0 | 13720 | 3720 |
| 12-27 20:20 | NAR nar-20261227-32-10 | strong_logistic_c010_v2 | S4_trio_leverage | ◎6 シエルブリエ 28.9% / ○8 ダイメイアイ 16.8% / ▲5 オセアハートマン 14.8% / △7 オグリマックイーン 8.2% / ★10 ショウナンアワード 7.8% | 1着:6番／2着:5番／3着:4番 | 単勝／複勝／ワイド | 10000 | 0 | 11700 | 1700 |
| 12-27 20:20 | NAR nar-20261227-32-10 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎6 シエルブリエ 28.9% / ○8 ダイメイアイ 16.8% / ▲5 オセアハートマン 14.8% / △7 オグリマックイーン 8.2% / ★10 ショウナンアワード 7.8% | 1着:6番／2着:5番／3着:4番 | ワイド／馬連 | 10000 | 0 | 13720 | 3720 |
| 12-27 20:20 | NAR nar-20261227-32-10 | strong_logistic_c010_v2 | S6_equalized_win | ◎6 シエルブリエ 28.9% / ○8 ダイメイアイ 16.8% / ▲5 オセアハートマン 14.8% / △7 オグリマックイーン 8.2% / ★10 ショウナンアワード 7.8% | 1着:6番／2着:5番／3着:4番 | 単勝 | 10000 | 0 | 11050 | 1050 |
| 12-27 19:50 | NAR nar-20261227-32-09 | race_relative_calibrated_v4 | S1_equal_5types | ◎8 トール 32.3% / ○3 ワイドヴィンクルム 29.0% / ▲10 ミコノオンガエシ 15.6% / △5 ヴァシーオ 8.5% / ★4 タイプフェイス 4.5% | 1着:8番／2着:4番／3着:10番 | 単勝／複勝／ワイド | 10000 | 0 | 22350 | 12350 |
| 12-27 19:50 | NAR nar-20261227-32-09 | race_relative_calibrated_v4 | S2_core_low_variance | ◎8 トール 32.3% / ○3 ワイドヴィンクルム 29.0% / ▲10 ミコノオンガエシ 15.6% / △5 ヴァシーオ 8.5% / ★4 タイプフェイス 4.5% | 1着:8番／2着:4番／3着:10番 | 複勝／単勝／ワイド | 10000 | 0 | 25350 | 15350 |
| 12-27 19:50 | NAR nar-20261227-32-09 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎8 トール 32.3% / ○3 ワイドヴィンクルム 29.0% / ▲10 ミコノオンガエシ 15.6% / △5 ヴァシーオ 8.5% / ★4 タイプフェイス 4.5% | 1着:8番／2着:4番／3着:10番 | ワイド | 10000 | 0 | 9400 | -600 |
| 12-27 19:50 | NAR nar-20261227-32-09 | race_relative_calibrated_v4 | S4_trio_leverage | ◎8 トール 32.3% / ○3 ワイドヴィンクルム 29.0% / ▲10 ミコノオンガエシ 15.6% / △5 ヴァシーオ 8.5% / ★4 タイプフェイス 4.5% | 1着:8番／2着:4番／3着:10番 | 単勝／複勝／ワイド | 10000 | 0 | 21500 | 11500 |
| 12-27 19:50 | NAR nar-20261227-32-09 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎8 トール 32.3% / ○3 ワイドヴィンクルム 29.0% / ▲10 ミコノオンガエシ 15.6% / △5 ヴァシーオ 8.5% / ★4 タイプフェイス 4.5% | 1着:8番／2着:4番／3着:10番 | ワイド | 10000 | 0 | 9400 | -600 |
| 12-27 19:50 | NAR nar-20261227-32-09 | race_relative_calibrated_v4 | S6_equalized_win | ◎8 トール 32.3% / ○3 ワイドヴィンクルム 29.0% / ▲10 ミコノオンガエシ 15.6% / △5 ヴァシーオ 8.5% / ★4 タイプフェイス 4.5% | 1着:8番／2着:4番／3着:10番 | 単勝 | 10000 | 0 | 4320 | -5680 |
| 12-27 19:50 | NAR nar-20261227-32-09 | strong_logistic_c010_v2 | S1_equal_5types | ◎3 ワイドヴィンクルム 19.0% / ○8 トール 17.3% / ▲10 ミコノオンガエシ 11.1% / △2 メニー 10.2% / ★4 タイプフェイス 9.4% | 1着:8番／2着:4番／3着:10番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 19:50 | NAR nar-20261227-32-09 | strong_logistic_c010_v2 | S2_core_low_variance | ◎3 ワイドヴィンクルム 19.0% / ○8 トール 17.3% / ▲10 ミコノオンガエシ 11.1% / △2 メニー 10.2% / ★4 タイプフェイス 9.4% | 1着:8番／2着:4番／3着:10番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 19:50 | NAR nar-20261227-32-09 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎3 ワイドヴィンクルム 19.0% / ○8 トール 17.3% / ▲10 ミコノオンガエシ 11.1% / △2 メニー 10.2% / ★4 タイプフェイス 9.4% | 1着:8番／2着:4番／3着:10番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 19:50 | NAR nar-20261227-32-09 | strong_logistic_c010_v2 | S4_trio_leverage | ◎3 ワイドヴィンクルム 19.0% / ○8 トール 17.3% / ▲10 ミコノオンガエシ 11.1% / △2 メニー 10.2% / ★4 タイプフェイス 9.4% | 1着:8番／2着:4番／3着:10番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 19:50 | NAR nar-20261227-32-09 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎3 ワイドヴィンクルム 19.0% / ○8 トール 17.3% / ▲10 ミコノオンガエシ 11.1% / △2 メニー 10.2% / ★4 タイプフェイス 9.4% | 1着:8番／2着:4番／3着:10番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 19:50 | NAR nar-20261227-32-09 | strong_logistic_c010_v2 | S6_equalized_win | ◎3 ワイドヴィンクルム 19.0% / ○8 トール 17.3% / ▲10 ミコノオンガエシ 11.1% / △2 メニー 10.2% / ★4 タイプフェイス 9.4% | 1着:8番／2着:4番／3着:10番 | 単勝 | 10000 | 0 | 3780 | -6220 |
| 12-27 19:20 | NAR nar-20261227-32-08 | race_relative_calibrated_v4 | S1_equal_5types | ◎2 サンライズグレート 34.5% / ○1 ギンガエクスプレス 27.4% / ▲7 フリージングフォグ 18.7% / △6 ブリージョドラード 9.0% / ★8 シンゼンマルノスケ 3.3% | 1着:7番／2着:6番／3着:2番 | 複勝／ワイド | 10000 | 0 | 7800 | -2200 |
| 12-27 19:20 | NAR nar-20261227-32-08 | race_relative_calibrated_v4 | S2_core_low_variance | ◎2 サンライズグレート 34.5% / ○1 ギンガエクスプレス 27.4% / ▲7 フリージングフォグ 18.7% / △6 ブリージョドラード 9.0% / ★8 シンゼンマルノスケ 3.3% | 1着:7番／2着:6番／3着:2番 | 複勝／ワイド | 10000 | 0 | 10800 | 800 |
| 12-27 19:20 | NAR nar-20261227-32-08 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎2 サンライズグレート 34.5% / ○1 ギンガエクスプレス 27.4% / ▲7 フリージングフォグ 18.7% / △6 ブリージョドラード 9.0% / ★8 シンゼンマルノスケ 3.3% | 1着:7番／2着:6番／3着:2番 | ワイド | 10000 | 0 | 9130 | -870 |
| 12-27 19:20 | NAR nar-20261227-32-08 | race_relative_calibrated_v4 | S4_trio_leverage | ◎2 サンライズグレート 34.5% / ○1 ギンガエクスプレス 27.4% / ▲7 フリージングフォグ 18.7% / △6 ブリージョドラード 9.0% / ★8 シンゼンマルノスケ 3.3% | 1着:7番／2着:6番／3着:2番 | 複勝／ワイド | 10000 | 0 | 8200 | -1800 |
| 12-27 19:20 | NAR nar-20261227-32-08 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎2 サンライズグレート 34.5% / ○1 ギンガエクスプレス 27.4% / ▲7 フリージングフォグ 18.7% / △6 ブリージョドラード 9.0% / ★8 シンゼンマルノスケ 3.3% | 1着:7番／2着:6番／3着:2番 | ワイド | 10000 | 0 | 9130 | -870 |
| 12-27 19:20 | NAR nar-20261227-32-08 | race_relative_calibrated_v4 | S6_equalized_win | ◎2 サンライズグレート 34.5% / ○1 ギンガエクスプレス 27.4% / ▲7 フリージングフォグ 18.7% / △6 ブリージョドラード 9.0% / ★8 シンゼンマルノスケ 3.3% | 1着:7番／2着:6番／3着:2番 | 単勝 | 10000 | 0 | 4080 | -5920 |
| 12-27 19:20 | NAR nar-20261227-32-08 | strong_logistic_c010_v2 | S1_equal_5types | ◎1 ギンガエクスプレス 20.9% / ○2 サンライズグレート 18.9% / ▲7 フリージングフォグ 16.8% / △8 シンゼンマルノスケ 13.4% / ★4 ヘキレキイッセン 9.3% | 1着:7番／2着:6番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 19:20 | NAR nar-20261227-32-08 | strong_logistic_c010_v2 | S2_core_low_variance | ◎1 ギンガエクスプレス 20.9% / ○2 サンライズグレート 18.9% / ▲7 フリージングフォグ 16.8% / △8 シンゼンマルノスケ 13.4% / ★4 ヘキレキイッセン 9.3% | 1着:7番／2着:6番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 19:20 | NAR nar-20261227-32-08 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎1 ギンガエクスプレス 20.9% / ○2 サンライズグレート 18.9% / ▲7 フリージングフォグ 16.8% / △8 シンゼンマルノスケ 13.4% / ★4 ヘキレキイッセン 9.3% | 1着:7番／2着:6番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 19:20 | NAR nar-20261227-32-08 | strong_logistic_c010_v2 | S4_trio_leverage | ◎1 ギンガエクスプレス 20.9% / ○2 サンライズグレート 18.9% / ▲7 フリージングフォグ 16.8% / △8 シンゼンマルノスケ 13.4% / ★4 ヘキレキイッセン 9.3% | 1着:7番／2着:6番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 19:20 | NAR nar-20261227-32-08 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎1 ギンガエクスプレス 20.9% / ○2 サンライズグレート 18.9% / ▲7 フリージングフォグ 16.8% / △8 シンゼンマルノスケ 13.4% / ★4 ヘキレキイッセン 9.3% | 1着:7番／2着:6番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 19:20 | NAR nar-20261227-32-08 | strong_logistic_c010_v2 | S6_equalized_win | ◎1 ギンガエクスプレス 20.9% / ○2 サンライズグレート 18.9% / ▲7 フリージングフォグ 16.8% / △8 シンゼンマルノスケ 13.4% / ★4 ヘキレキイッセン 9.3% | 1着:7番／2着:6番／3着:2番 | 単勝 | 10000 | 0 | 4250 | -5750 |
| 12-27 18:50 | NAR nar-20261227-32-07 | race_relative_calibrated_v4 | S1_equal_5types | ◎6 ムーンオブザエース 40.0% / ○2 デッドフレイ 25.7% / ▲8 セプトラム 16.0% / △1 ビービーベジェサ 8.3% / ★4 ゲットザフェイム 3.6% | 1着:6番／2着:2番／3着:1番 | 単勝／複勝／馬連／ワイド | 10000 | 0 | 10700 | 700 |
| 12-27 18:50 | NAR nar-20261227-32-07 | race_relative_calibrated_v4 | S2_core_low_variance | ◎6 ムーンオブザエース 40.0% / ○2 デッドフレイ 25.7% / ▲8 セプトラム 16.0% / △1 ビービーベジェサ 8.3% / ★4 ゲットザフェイム 3.6% | 1着:6番／2着:2番／3着:1番 | 複勝／単勝／ワイド | 10000 | 0 | 11350 | 1350 |
| 12-27 18:50 | NAR nar-20261227-32-07 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎6 ムーンオブザエース 40.0% / ○2 デッドフレイ 25.7% / ▲8 セプトラム 16.0% / △1 ビービーベジェサ 8.3% / ★4 ゲットザフェイム 3.6% | 1着:6番／2着:2番／3着:1番 | 馬連／ワイド | 10000 | 0 | 15360 | 5360 |
| 12-27 18:50 | NAR nar-20261227-32-07 | race_relative_calibrated_v4 | S4_trio_leverage | ◎6 ムーンオブザエース 40.0% / ○2 デッドフレイ 25.7% / ▲8 セプトラム 16.0% / △1 ビービーベジェサ 8.3% / ★4 ゲットザフェイム 3.6% | 1着:6番／2着:2番／3着:1番 | 単勝／複勝／ワイド | 10000 | 0 | 12700 | 2700 |
| 12-27 18:50 | NAR nar-20261227-32-07 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎6 ムーンオブザエース 40.0% / ○2 デッドフレイ 25.7% / ▲8 セプトラム 16.0% / △1 ビービーベジェサ 8.3% / ★4 ゲットザフェイム 3.6% | 1着:6番／2着:2番／3着:1番 | ワイド／馬連 | 10000 | 0 | 15360 | 5360 |
| 12-27 18:50 | NAR nar-20261227-32-07 | race_relative_calibrated_v4 | S6_equalized_win | ◎6 ムーンオブザエース 40.0% / ○2 デッドフレイ 25.7% / ▲8 セプトラム 16.0% / △1 ビービーベジェサ 8.3% / ★4 ゲットザフェイム 3.6% | 1着:6番／2着:2番／3着:1番 | 単勝 | 10000 | 0 | 4760 | -5240 |
| 12-27 18:50 | NAR nar-20261227-32-07 | strong_logistic_c010_v2 | S1_equal_5types | ◎2 デッドフレイ 21.6% / ○6 ムーンオブザエース 16.8% / ▲7 ミフネ 14.4% / △1 ビービーベジェサ 13.3% / ★8 セプトラム 10.9% | 1着:6番／2着:2番／3着:1番 | 複勝／馬連／ワイド | 10000 | 0 | 8800 | -1200 |
| 12-27 18:50 | NAR nar-20261227-32-07 | strong_logistic_c010_v2 | S2_core_low_variance | ◎2 デッドフレイ 21.6% / ○6 ムーンオブザエース 16.8% / ▲7 ミフネ 14.4% / △1 ビービーベジェサ 13.3% / ★8 セプトラム 10.9% | 1着:6番／2着:2番／3着:1番 | 複勝／ワイド | 10000 | 0 | 10050 | 50 |
| 12-27 18:50 | NAR nar-20261227-32-07 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎2 デッドフレイ 21.6% / ○6 ムーンオブザエース 16.8% / ▲7 ミフネ 14.4% / △1 ビービーベジェサ 13.3% / ★8 セプトラム 10.9% | 1着:6番／2着:2番／3着:1番 | 馬連／ワイド | 10000 | 0 | 22070 | 12070 |
| 12-27 18:50 | NAR nar-20261227-32-07 | strong_logistic_c010_v2 | S4_trio_leverage | ◎2 デッドフレイ 21.6% / ○6 ムーンオブザエース 16.8% / ▲7 ミフネ 14.4% / △1 ビービーベジェサ 13.3% / ★8 セプトラム 10.9% | 1着:6番／2着:2番／3着:1番 | 複勝／ワイド | 10000 | 0 | 11100 | 1100 |
| 12-27 18:50 | NAR nar-20261227-32-07 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎2 デッドフレイ 21.6% / ○6 ムーンオブザエース 16.8% / ▲7 ミフネ 14.4% / △1 ビービーベジェサ 13.3% / ★8 セプトラム 10.9% | 1着:6番／2着:2番／3着:1番 | ワイド／馬連 | 10000 | 0 | 9310 | -690 |
| 12-27 18:50 | NAR nar-20261227-32-07 | strong_logistic_c010_v2 | S6_equalized_win | ◎2 デッドフレイ 21.6% / ○6 ムーンオブザエース 16.8% / ▲7 ミフネ 14.4% / △1 ビービーベジェサ 13.3% / ★8 セプトラム 10.9% | 1着:6番／2着:2番／3着:1番 | 単勝 | 10000 | 0 | 4480 | -5520 |
| 12-27 18:15 | NAR nar-20261227-32-06 | race_relative_calibrated_v4 | S1_equal_5types | ◎6 テイエムサンレーヴ 24.0% / ○4 ミッキークレスト 22.3% / ▲10 アックアヴィリーレ 16.9% / △3 フォードテソーロ 16.9% / ★8 コスモジンバック 5.6% | 1着:4番／2着:6番／3着:12番 | 複勝／馬連／ワイド | 10000 | 0 | 5920 | -4080 |
| 12-27 18:15 | NAR nar-20261227-32-06 | race_relative_calibrated_v4 | S2_core_low_variance | ◎6 テイエムサンレーヴ 24.0% / ○4 ミッキークレスト 22.3% / ▲10 アックアヴィリーレ 16.9% / △3 フォードテソーロ 16.9% / ★8 コスモジンバック 5.6% | 1着:4番／2着:6番／3着:12番 | 複勝／ワイド | 10000 | 0 | 6800 | -3200 |
| 12-27 18:15 | NAR nar-20261227-32-06 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎6 テイエムサンレーヴ 24.0% / ○4 ミッキークレスト 22.3% / ▲10 アックアヴィリーレ 16.9% / △3 フォードテソーロ 16.9% / ★8 コスモジンバック 5.6% | 1着:4番／2着:6番／3着:12番 | 馬連／ワイド | 10000 | 0 | 5320 | -4680 |
| 12-27 18:15 | NAR nar-20261227-32-06 | race_relative_calibrated_v4 | S4_trio_leverage | ◎6 テイエムサンレーヴ 24.0% / ○4 ミッキークレスト 22.3% / ▲10 アックアヴィリーレ 16.9% / △3 フォードテソーロ 16.9% / ★8 コスモジンバック 5.6% | 1着:4番／2着:6番／3着:12番 | 複勝／ワイド | 10000 | 0 | 7600 | -2400 |
| 12-27 18:15 | NAR nar-20261227-32-06 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎6 テイエムサンレーヴ 24.0% / ○4 ミッキークレスト 22.3% / ▲10 アックアヴィリーレ 16.9% / △3 フォードテソーロ 16.9% / ★8 コスモジンバック 5.6% | 1着:4番／2着:6番／3着:12番 | ワイド／馬連 | 10000 | 0 | 5320 | -4680 |
| 12-27 18:15 | NAR nar-20261227-32-06 | race_relative_calibrated_v4 | S6_equalized_win | ◎6 テイエムサンレーヴ 24.0% / ○4 ミッキークレスト 22.3% / ▲10 アックアヴィリーレ 16.9% / △3 フォードテソーロ 16.9% / ★8 コスモジンバック 5.6% | 1着:4番／2着:6番／3着:12番 | 単勝 | 10000 | 0 | 9200 | -800 |
| 12-27 18:15 | NAR nar-20261227-32-06 | strong_logistic_c010_v2 | S1_equal_5types | ◎3 フォードテソーロ 18.1% / ○4 ミッキークレスト 16.5% / ▲9 コスモファルネーゼ 14.5% / △6 テイエムサンレーヴ 9.1% / ★8 コスモジンバック 8.0% | 1着:4番／2着:6番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 18:15 | NAR nar-20261227-32-06 | strong_logistic_c010_v2 | S2_core_low_variance | ◎3 フォードテソーロ 18.1% / ○4 ミッキークレスト 16.5% / ▲9 コスモファルネーゼ 14.5% / △6 テイエムサンレーヴ 9.1% / ★8 コスモジンバック 8.0% | 1着:4番／2着:6番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 18:15 | NAR nar-20261227-32-06 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎3 フォードテソーロ 18.1% / ○4 ミッキークレスト 16.5% / ▲9 コスモファルネーゼ 14.5% / △6 テイエムサンレーヴ 9.1% / ★8 コスモジンバック 8.0% | 1着:4番／2着:6番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 18:15 | NAR nar-20261227-32-06 | strong_logistic_c010_v2 | S4_trio_leverage | ◎3 フォードテソーロ 18.1% / ○4 ミッキークレスト 16.5% / ▲9 コスモファルネーゼ 14.5% / △6 テイエムサンレーヴ 9.1% / ★8 コスモジンバック 8.0% | 1着:4番／2着:6番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 18:15 | NAR nar-20261227-32-06 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎3 フォードテソーロ 18.1% / ○4 ミッキークレスト 16.5% / ▲9 コスモファルネーゼ 14.5% / △6 テイエムサンレーヴ 9.1% / ★8 コスモジンバック 8.0% | 1着:4番／2着:6番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 18:15 | NAR nar-20261227-32-06 | strong_logistic_c010_v2 | S6_equalized_win | ◎3 フォードテソーロ 18.1% / ○4 ミッキークレスト 16.5% / ▲9 コスモファルネーゼ 14.5% / △6 テイエムサンレーヴ 9.1% / ★8 コスモジンバック 8.0% | 1着:4番／2着:6番／3着:12番 | 単勝 | 10000 | 0 | 9600 | -400 |
| 12-27 18:05 | NAR nar-20261227-22-09 | race_relative_calibrated_v4 | S1_equal_5types | ◎8 シンリミテス 27.1% / ○6 シシュフォス 22.9% / ▲9 ナミダノキス 15.4% / △4 エムティジーク 10.2% / ★5 コスモメイゲツ 8.6% | 1着:3番／2着:9番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 18:05 | NAR nar-20261227-22-09 | race_relative_calibrated_v4 | S2_core_low_variance | ◎8 シンリミテス 27.1% / ○6 シシュフォス 22.9% / ▲9 ナミダノキス 15.4% / △4 エムティジーク 10.2% / ★5 コスモメイゲツ 8.6% | 1着:3番／2着:9番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 18:05 | NAR nar-20261227-22-09 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎8 シンリミテス 27.1% / ○6 シシュフォス 22.9% / ▲9 ナミダノキス 15.4% / △4 エムティジーク 10.2% / ★5 コスモメイゲツ 8.6% | 1着:3番／2着:9番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 18:05 | NAR nar-20261227-22-09 | race_relative_calibrated_v4 | S4_trio_leverage | ◎8 シンリミテス 27.1% / ○6 シシュフォス 22.9% / ▲9 ナミダノキス 15.4% / △4 エムティジーク 10.2% / ★5 コスモメイゲツ 8.6% | 1着:3番／2着:9番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 18:05 | NAR nar-20261227-22-09 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎8 シンリミテス 27.1% / ○6 シシュフォス 22.9% / ▲9 ナミダノキス 15.4% / △4 エムティジーク 10.2% / ★5 コスモメイゲツ 8.6% | 1着:3番／2着:9番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 18:05 | NAR nar-20261227-22-09 | race_relative_calibrated_v4 | S6_equalized_win | ◎8 シンリミテス 27.1% / ○6 シシュフォス 22.9% / ▲9 ナミダノキス 15.4% / △4 エムティジーク 10.2% / ★5 コスモメイゲツ 8.6% | 1着:3番／2着:9番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 18:05 | NAR nar-20261227-22-09 | strong_logistic_c010_v2 | S1_equal_5types | ◎9 ナミダノキス 18.6% / ○8 シンリミテス 16.4% / ▲6 シシュフォス 15.6% / △4 エムティジーク 13.0% / ★11 オヌシナニモノ 7.1% | 1着:3番／2着:9番／3着:6番 | 複勝／ワイド | 10000 | 0 | 13950 | 3950 |
| 12-27 18:05 | NAR nar-20261227-22-09 | strong_logistic_c010_v2 | S2_core_low_variance | ◎9 ナミダノキス 18.6% / ○8 シンリミテス 16.4% / ▲6 シシュフォス 15.6% / △4 エムティジーク 13.0% / ★11 オヌシナニモノ 7.1% | 1着:3番／2着:9番／3着:6番 | 複勝／ワイド | 10000 | 0 | 17350 | 7350 |
| 12-27 18:05 | NAR nar-20261227-22-09 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎9 ナミダノキス 18.6% / ○8 シンリミテス 16.4% / ▲6 シシュフォス 15.6% / △4 エムティジーク 13.0% / ★11 オヌシナニモノ 7.1% | 1着:3番／2着:9番／3着:6番 | ワイド | 10000 | 0 | 12390 | 2390 |
| 12-27 18:05 | NAR nar-20261227-22-09 | strong_logistic_c010_v2 | S4_trio_leverage | ◎9 ナミダノキス 18.6% / ○8 シンリミテス 16.4% / ▲6 シシュフォス 15.6% / △4 エムティジーク 13.0% / ★11 オヌシナニモノ 7.1% | 1着:3番／2着:9番／3着:6番 | 複勝／ワイド | 10000 | 0 | 12700 | 2700 |
| 12-27 18:05 | NAR nar-20261227-22-09 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎9 ナミダノキス 18.6% / ○8 シンリミテス 16.4% / ▲6 シシュフォス 15.6% / △4 エムティジーク 13.0% / ★11 オヌシナニモノ 7.1% | 1着:3番／2着:9番／3着:6番 | ワイド | 10000 | 0 | 23010 | 13010 |
| 12-27 18:05 | NAR nar-20261227-22-09 | strong_logistic_c010_v2 | S6_equalized_win | ◎9 ナミダノキス 18.6% / ○8 シンリミテス 16.4% / ▲6 シシュフォス 15.6% / △4 エムティジーク 13.0% / ★11 オヌシナニモノ 7.1% | 1着:3番／2着:9番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 17:40 | NAR nar-20261227-32-05 | race_relative_calibrated_v4 | S1_equal_5types | ◎11 マイネルアイフェル 39.7% / ○7 ダリアフレイバー 35.3% / ▲1 ピースフルゴールド 9.9% / △3 ラスエル 2.9% / ★10 レネガード 2.7% | 1着:7番／2着:3番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 17:40 | NAR nar-20261227-32-05 | race_relative_calibrated_v4 | S2_core_low_variance | ◎11 マイネルアイフェル 39.7% / ○7 ダリアフレイバー 35.3% / ▲1 ピースフルゴールド 9.9% / △3 ラスエル 2.9% / ★10 レネガード 2.7% | 1着:7番／2着:3番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 17:40 | NAR nar-20261227-32-05 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎11 マイネルアイフェル 39.7% / ○7 ダリアフレイバー 35.3% / ▲1 ピースフルゴールド 9.9% / △3 ラスエル 2.9% / ★10 レネガード 2.7% | 1着:7番／2着:3番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 17:40 | NAR nar-20261227-32-05 | race_relative_calibrated_v4 | S4_trio_leverage | ◎11 マイネルアイフェル 39.7% / ○7 ダリアフレイバー 35.3% / ▲1 ピースフルゴールド 9.9% / △3 ラスエル 2.9% / ★10 レネガード 2.7% | 1着:7番／2着:3番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 17:40 | NAR nar-20261227-32-05 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎11 マイネルアイフェル 39.7% / ○7 ダリアフレイバー 35.3% / ▲1 ピースフルゴールド 9.9% / △3 ラスエル 2.9% / ★10 レネガード 2.7% | 1着:7番／2着:3番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 17:40 | NAR nar-20261227-32-05 | race_relative_calibrated_v4 | S6_equalized_win | ◎11 マイネルアイフェル 39.7% / ○7 ダリアフレイバー 35.3% / ▲1 ピースフルゴールド 9.9% / △3 ラスエル 2.9% / ★10 レネガード 2.7% | 1着:7番／2着:3番／3着:12番 | 単勝 | 10000 | 0 | 5460 | -4540 |
| 12-27 17:40 | NAR nar-20261227-32-05 | strong_logistic_c010_v2 | S1_equal_5types | ◎11 マイネルアイフェル 26.0% / ○7 ダリアフレイバー 14.3% / ▲1 ピースフルゴールド 11.8% / △3 ラスエル 10.5% / ★12 ニシノメイホウ 8.2% | 1着:7番／2着:3番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 17:40 | NAR nar-20261227-32-05 | strong_logistic_c010_v2 | S2_core_low_variance | ◎11 マイネルアイフェル 26.0% / ○7 ダリアフレイバー 14.3% / ▲1 ピースフルゴールド 11.8% / △3 ラスエル 10.5% / ★12 ニシノメイホウ 8.2% | 1着:7番／2着:3番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 17:40 | NAR nar-20261227-32-05 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎11 マイネルアイフェル 26.0% / ○7 ダリアフレイバー 14.3% / ▲1 ピースフルゴールド 11.8% / △3 ラスエル 10.5% / ★12 ニシノメイホウ 8.2% | 1着:7番／2着:3番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 17:40 | NAR nar-20261227-32-05 | strong_logistic_c010_v2 | S4_trio_leverage | ◎11 マイネルアイフェル 26.0% / ○7 ダリアフレイバー 14.3% / ▲1 ピースフルゴールド 11.8% / △3 ラスエル 10.5% / ★12 ニシノメイホウ 8.2% | 1着:7番／2着:3番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 17:40 | NAR nar-20261227-32-05 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎11 マイネルアイフェル 26.0% / ○7 ダリアフレイバー 14.3% / ▲1 ピースフルゴールド 11.8% / △3 ラスエル 10.5% / ★12 ニシノメイホウ 8.2% | 1着:7番／2着:3番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 17:40 | NAR nar-20261227-32-05 | strong_logistic_c010_v2 | S6_equalized_win | ◎11 マイネルアイフェル 26.0% / ○7 ダリアフレイバー 14.3% / ▲1 ピースフルゴールド 11.8% / △3 ラスエル 10.5% / ★12 ニシノメイホウ 8.2% | 1着:7番／2着:3番／3着:12番 | 単勝 | 10000 | 0 | 5460 | -4540 |
| 12-27 17:30 | NAR nar-20261227-22-08 | race_relative_calibrated_v4 | S1_equal_5types | ◎12 ハングローズ 57.9% / ○5 ウイングスオブラヴ 16.7% / ▲7 ピカピカピロコ 12.1% / △1 ミラコロエクラ 2.7% / ★3 ソウルユニバンス 1.7% | 1着:12番／2着:1番／3着:3番 | 単勝／複勝／馬連 | 10000 | 0 | 17120 | 7120 |
| 12-27 17:30 | NAR nar-20261227-22-08 | race_relative_calibrated_v4 | S2_core_low_variance | ◎12 ハングローズ 57.9% / ○5 ウイングスオブラヴ 16.7% / ▲7 ピカピカピロコ 12.1% / △1 ミラコロエクラ 2.7% / ★3 ソウルユニバンス 1.7% | 1着:12番／2着:1番／3着:3番 | 複勝／単勝 | 10000 | 0 | 9200 | -800 |
| 12-27 17:30 | NAR nar-20261227-22-08 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎12 ハングローズ 57.9% / ○5 ウイングスオブラヴ 16.7% / ▲7 ピカピカピロコ 12.1% / △1 ミラコロエクラ 2.7% / ★3 ソウルユニバンス 1.7% | 1着:12番／2着:1番／3着:3番 | 馬連／ワイド | 10000 | 0 | 7980 | -2020 |
| 12-27 17:30 | NAR nar-20261227-22-08 | race_relative_calibrated_v4 | S4_trio_leverage | ◎12 ハングローズ 57.9% / ○5 ウイングスオブラヴ 16.7% / ▲7 ピカピカピロコ 12.1% / △1 ミラコロエクラ 2.7% / ★3 ソウルユニバンス 1.7% | 1着:12番／2着:1番／3着:3番 | 単勝／複勝 | 10000 | 0 | 8000 | -2000 |
| 12-27 17:30 | NAR nar-20261227-22-08 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎12 ハングローズ 57.9% / ○5 ウイングスオブラヴ 16.7% / ▲7 ピカピカピロコ 12.1% / △1 ミラコロエクラ 2.7% / ★3 ソウルユニバンス 1.7% | 1着:12番／2着:1番／3着:3番 | 単勝／馬連／複勝 | 10000 | 0 | 15560 | 5560 |
| 12-27 17:30 | NAR nar-20261227-22-08 | race_relative_calibrated_v4 | S6_equalized_win | ◎12 ハングローズ 57.9% / ○5 ウイングスオブラヴ 16.7% / ▲7 ピカピカピロコ 12.1% / △1 ミラコロエクラ 2.7% / ★3 ソウルユニバンス 1.7% | 1着:12番／2着:1番／3着:3番 | 単勝 | 10000 | 0 | 5920 | -4080 |
| 12-27 17:30 | NAR nar-20261227-22-08 | strong_logistic_c010_v2 | S1_equal_5types | ◎5 ウイングスオブラヴ 23.1% / ○12 ハングローズ 17.2% / ▲7 ピカピカピロコ 12.1% / △8 セブンメイクハピー 8.6% / ★6 ユイノコキュウ 7.7% | 1着:12番／2着:1番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 17:30 | NAR nar-20261227-22-08 | strong_logistic_c010_v2 | S2_core_low_variance | ◎5 ウイングスオブラヴ 23.1% / ○12 ハングローズ 17.2% / ▲7 ピカピカピロコ 12.1% / △8 セブンメイクハピー 8.6% / ★6 ユイノコキュウ 7.7% | 1着:12番／2着:1番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 17:30 | NAR nar-20261227-22-08 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎5 ウイングスオブラヴ 23.1% / ○12 ハングローズ 17.2% / ▲7 ピカピカピロコ 12.1% / △8 セブンメイクハピー 8.6% / ★6 ユイノコキュウ 7.7% | 1着:12番／2着:1番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 17:30 | NAR nar-20261227-22-08 | strong_logistic_c010_v2 | S4_trio_leverage | ◎5 ウイングスオブラヴ 23.1% / ○12 ハングローズ 17.2% / ▲7 ピカピカピロコ 12.1% / △8 セブンメイクハピー 8.6% / ★6 ユイノコキュウ 7.7% | 1着:12番／2着:1番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 17:30 | NAR nar-20261227-22-08 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎5 ウイングスオブラヴ 23.1% / ○12 ハングローズ 17.2% / ▲7 ピカピカピロコ 12.1% / △8 セブンメイクハピー 8.6% / ★6 ユイノコキュウ 7.7% | 1着:12番／2着:1番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 17:30 | NAR nar-20261227-22-08 | strong_logistic_c010_v2 | S6_equalized_win | ◎5 ウイングスオブラヴ 23.1% / ○12 ハングローズ 17.2% / ▲7 ピカピカピロコ 12.1% / △8 セブンメイクハピー 8.6% / ★6 ユイノコキュウ 7.7% | 1着:12番／2着:1番／3着:3番 | 単勝 | 10000 | 0 | 6080 | -3920 |
| 12-27 17:10 | NAR nar-20261227-32-04 | race_relative_calibrated_v4 | S1_equal_5types | ◎4 エッグハント 44.3% / ○2 セイブルーアイ 20.4% / ▲7 カイリクイーン 19.0% / △3 ミッジーチャンプ 6.7% / ★6 イリスアスール 3.0% | 1着:3番／2着:8番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 17:10 | NAR nar-20261227-32-04 | race_relative_calibrated_v4 | S2_core_low_variance | ◎4 エッグハント 44.3% / ○2 セイブルーアイ 20.4% / ▲7 カイリクイーン 19.0% / △3 ミッジーチャンプ 6.7% / ★6 イリスアスール 3.0% | 1着:3番／2着:8番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 17:10 | NAR nar-20261227-32-04 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎4 エッグハント 44.3% / ○2 セイブルーアイ 20.4% / ▲7 カイリクイーン 19.0% / △3 ミッジーチャンプ 6.7% / ★6 イリスアスール 3.0% | 1着:3番／2着:8番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 17:10 | NAR nar-20261227-32-04 | race_relative_calibrated_v4 | S4_trio_leverage | ◎4 エッグハント 44.3% / ○2 セイブルーアイ 20.4% / ▲7 カイリクイーン 19.0% / △3 ミッジーチャンプ 6.7% / ★6 イリスアスール 3.0% | 1着:3番／2着:8番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 17:10 | NAR nar-20261227-32-04 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎4 エッグハント 44.3% / ○2 セイブルーアイ 20.4% / ▲7 カイリクイーン 19.0% / △3 ミッジーチャンプ 6.7% / ★6 イリスアスール 3.0% | 1着:3番／2着:8番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 17:10 | NAR nar-20261227-32-04 | race_relative_calibrated_v4 | S6_equalized_win | ◎4 エッグハント 44.3% / ○2 セイブルーアイ 20.4% / ▲7 カイリクイーン 19.0% / △3 ミッジーチャンプ 6.7% / ★6 イリスアスール 3.0% | 1着:3番／2着:8番／3着:2番 | 単勝 | 10000 | 0 | 8100 | -1900 |
| 12-27 17:10 | NAR nar-20261227-32-04 | strong_logistic_c010_v2 | S1_equal_5types | ◎4 エッグハント 20.4% / ○2 セイブルーアイ 16.9% / ▲3 ミッジーチャンプ 13.6% / △7 カイリクイーン 12.4% / ★6 イリスアスール 8.4% | 1着:3番／2着:8番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 17:10 | NAR nar-20261227-32-04 | strong_logistic_c010_v2 | S2_core_low_variance | ◎4 エッグハント 20.4% / ○2 セイブルーアイ 16.9% / ▲3 ミッジーチャンプ 13.6% / △7 カイリクイーン 12.4% / ★6 イリスアスール 8.4% | 1着:3番／2着:8番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 17:10 | NAR nar-20261227-32-04 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎4 エッグハント 20.4% / ○2 セイブルーアイ 16.9% / ▲3 ミッジーチャンプ 13.6% / △7 カイリクイーン 12.4% / ★6 イリスアスール 8.4% | 1着:3番／2着:8番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 17:10 | NAR nar-20261227-32-04 | strong_logistic_c010_v2 | S4_trio_leverage | ◎4 エッグハント 20.4% / ○2 セイブルーアイ 16.9% / ▲3 ミッジーチャンプ 13.6% / △7 カイリクイーン 12.4% / ★6 イリスアスール 8.4% | 1着:3番／2着:8番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 17:10 | NAR nar-20261227-32-04 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎4 エッグハント 20.4% / ○2 セイブルーアイ 16.9% / ▲3 ミッジーチャンプ 13.6% / △7 カイリクイーン 12.4% / ★6 イリスアスール 8.4% | 1着:3番／2着:8番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 17:10 | NAR nar-20261227-32-04 | strong_logistic_c010_v2 | S6_equalized_win | ◎4 エッグハント 20.4% / ○2 セイブルーアイ 16.9% / ▲3 ミッジーチャンプ 13.6% / △7 カイリクイーン 12.4% / ★6 イリスアスール 8.4% | 1着:3番／2着:8番／3着:2番 | 単勝 | 10000 | 0 | 8100 | -1900 |
| 12-27 17:05 | NAR nar-20261227-11-12 | race_relative_calibrated_v4 | S1_equal_5types | ◎2 クリムゾンダリア 37.3% / ○8 リケアサンバ 21.2% / ▲4 セイカールトン 15.2% / △3 リュウノマッスル 6.3% / ★5 ロイヤルハート 5.9% | 1着:4番／2着:3番／3着:2番 | 複勝／ワイド | 10000 | 0 | 9750 | -250 |
| 12-27 17:05 | NAR nar-20261227-11-12 | race_relative_calibrated_v4 | S2_core_low_variance | ◎2 クリムゾンダリア 37.3% / ○8 リケアサンバ 21.2% / ▲4 セイカールトン 15.2% / △3 リュウノマッスル 6.3% / ★5 ロイヤルハート 5.9% | 1着:4番／2着:3番／3着:2番 | 複勝／ワイド | 10000 | 0 | 12750 | 2750 |
| 12-27 17:05 | NAR nar-20261227-11-12 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎2 クリムゾンダリア 37.3% / ○8 リケアサンバ 21.2% / ▲4 セイカールトン 15.2% / △3 リュウノマッスル 6.3% / ★5 ロイヤルハート 5.9% | 1着:4番／2着:3番／3着:2番 | ワイド | 10000 | 0 | 12600 | 2600 |
| 12-27 17:05 | NAR nar-20261227-11-12 | race_relative_calibrated_v4 | S4_trio_leverage | ◎2 クリムゾンダリア 37.3% / ○8 リケアサンバ 21.2% / ▲4 セイカールトン 15.2% / △3 リュウノマッスル 6.3% / ★5 ロイヤルハート 5.9% | 1着:4番／2着:3番／3着:2番 | 複勝／ワイド | 10000 | 0 | 9500 | -500 |
| 12-27 17:05 | NAR nar-20261227-11-12 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎2 クリムゾンダリア 37.3% / ○8 リケアサンバ 21.2% / ▲4 セイカールトン 15.2% / △3 リュウノマッスル 6.3% / ★5 ロイヤルハート 5.9% | 1着:4番／2着:3番／3着:2番 | ワイド | 10000 | 0 | 12600 | 2600 |
| 12-27 17:05 | NAR nar-20261227-11-12 | race_relative_calibrated_v4 | S6_equalized_win | ◎2 クリムゾンダリア 37.3% / ○8 リケアサンバ 21.2% / ▲4 セイカールトン 15.2% / △3 リュウノマッスル 6.3% / ★5 ロイヤルハート 5.9% | 1着:4番／2着:3番／3着:2番 | 単勝 | 10000 | 0 | 6050 | -3950 |
| 12-27 17:05 | NAR nar-20261227-11-12 | strong_logistic_c010_v2 | S1_equal_5types | ◎8 リケアサンバ 17.8% / ○2 クリムゾンダリア 14.9% / ▲12 ファイトレーヴ 11.5% / △7 ヒアウィーゴー 9.6% / ★4 セイカールトン 9.5% | 1着:4番／2着:3番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 17:05 | NAR nar-20261227-11-12 | strong_logistic_c010_v2 | S2_core_low_variance | ◎8 リケアサンバ 17.8% / ○2 クリムゾンダリア 14.9% / ▲12 ファイトレーヴ 11.5% / △7 ヒアウィーゴー 9.6% / ★4 セイカールトン 9.5% | 1着:4番／2着:3番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 17:05 | NAR nar-20261227-11-12 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎8 リケアサンバ 17.8% / ○2 クリムゾンダリア 14.9% / ▲12 ファイトレーヴ 11.5% / △7 ヒアウィーゴー 9.6% / ★4 セイカールトン 9.5% | 1着:4番／2着:3番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 17:05 | NAR nar-20261227-11-12 | strong_logistic_c010_v2 | S4_trio_leverage | ◎8 リケアサンバ 17.8% / ○2 クリムゾンダリア 14.9% / ▲12 ファイトレーヴ 11.5% / △7 ヒアウィーゴー 9.6% / ★4 セイカールトン 9.5% | 1着:4番／2着:3番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 17:05 | NAR nar-20261227-11-12 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎8 リケアサンバ 17.8% / ○2 クリムゾンダリア 14.9% / ▲12 ファイトレーヴ 11.5% / △7 ヒアウィーゴー 9.6% / ★4 セイカールトン 9.5% | 1着:4番／2着:3番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 17:05 | NAR nar-20261227-11-12 | strong_logistic_c010_v2 | S6_equalized_win | ◎8 リケアサンバ 17.8% / ○2 クリムゾンダリア 14.9% / ▲12 ファイトレーヴ 11.5% / △7 ヒアウィーゴー 9.6% / ★4 セイカールトン 9.5% | 1着:4番／2着:3番／3着:2番 | 単勝 | 10000 | 0 | 6600 | -3400 |
| 12-27 16:55 | NAR nar-20261227-22-07 | race_relative_calibrated_v4 | S1_equal_5types | ◎7 ハクサンサクヤヒメ 30.0% / ○4 マサハヤヴォス 27.6% / ▲10 ロット 15.4% / △2 ノーブルジェネシス 12.9% / ★5 プレストバローズ 4.3% | 1着:5番／2着:4番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 16:55 | NAR nar-20261227-22-07 | race_relative_calibrated_v4 | S2_core_low_variance | ◎7 ハクサンサクヤヒメ 30.0% / ○4 マサハヤヴォス 27.6% / ▲10 ロット 15.4% / △2 ノーブルジェネシス 12.9% / ★5 プレストバローズ 4.3% | 1着:5番／2着:4番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 16:55 | NAR nar-20261227-22-07 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎7 ハクサンサクヤヒメ 30.0% / ○4 マサハヤヴォス 27.6% / ▲10 ロット 15.4% / △2 ノーブルジェネシス 12.9% / ★5 プレストバローズ 4.3% | 1着:5番／2着:4番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 16:55 | NAR nar-20261227-22-07 | race_relative_calibrated_v4 | S4_trio_leverage | ◎7 ハクサンサクヤヒメ 30.0% / ○4 マサハヤヴォス 27.6% / ▲10 ロット 15.4% / △2 ノーブルジェネシス 12.9% / ★5 プレストバローズ 4.3% | 1着:5番／2着:4番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 16:55 | NAR nar-20261227-22-07 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎7 ハクサンサクヤヒメ 30.0% / ○4 マサハヤヴォス 27.6% / ▲10 ロット 15.4% / △2 ノーブルジェネシス 12.9% / ★5 プレストバローズ 4.3% | 1着:5番／2着:4番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 16:55 | NAR nar-20261227-22-07 | race_relative_calibrated_v4 | S6_equalized_win | ◎7 ハクサンサクヤヒメ 30.0% / ○4 マサハヤヴォス 27.6% / ▲10 ロット 15.4% / △2 ノーブルジェネシス 12.9% / ★5 プレストバローズ 4.3% | 1着:5番／2着:4番／3着:2番 | 単勝 | 10000 | 0 | 20520 | 10520 |
| 12-27 16:55 | NAR nar-20261227-22-07 | strong_logistic_c010_v2 | S1_equal_5types | ◎7 ハクサンサクヤヒメ 18.0% / ○4 マサハヤヴォス 14.8% / ▲10 ロット 14.1% / △5 プレストバローズ 13.1% / ★2 ノーブルジェネシス 10.7% | 1着:5番／2着:4番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 16:55 | NAR nar-20261227-22-07 | strong_logistic_c010_v2 | S2_core_low_variance | ◎7 ハクサンサクヤヒメ 18.0% / ○4 マサハヤヴォス 14.8% / ▲10 ロット 14.1% / △5 プレストバローズ 13.1% / ★2 ノーブルジェネシス 10.7% | 1着:5番／2着:4番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 16:55 | NAR nar-20261227-22-07 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎7 ハクサンサクヤヒメ 18.0% / ○4 マサハヤヴォス 14.8% / ▲10 ロット 14.1% / △5 プレストバローズ 13.1% / ★2 ノーブルジェネシス 10.7% | 1着:5番／2着:4番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 16:55 | NAR nar-20261227-22-07 | strong_logistic_c010_v2 | S4_trio_leverage | ◎7 ハクサンサクヤヒメ 18.0% / ○4 マサハヤヴォス 14.8% / ▲10 ロット 14.1% / △5 プレストバローズ 13.1% / ★2 ノーブルジェネシス 10.7% | 1着:5番／2着:4番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 16:55 | NAR nar-20261227-22-07 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎7 ハクサンサクヤヒメ 18.0% / ○4 マサハヤヴォス 14.8% / ▲10 ロット 14.1% / △5 プレストバローズ 13.1% / ★2 ノーブルジェネシス 10.7% | 1着:5番／2着:4番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 16:55 | NAR nar-20261227-22-07 | strong_logistic_c010_v2 | S6_equalized_win | ◎7 ハクサンサクヤヒメ 18.0% / ○4 マサハヤヴォス 14.8% / ▲10 ロット 14.1% / △5 プレストバローズ 13.1% / ★2 ノーブルジェネシス 10.7% | 1着:5番／2着:4番／3着:2番 | 単勝 | 10000 | 0 | 20520 | 10520 |
| 12-27 16:40 | NAR nar-20261227-32-03 | race_relative_calibrated_v4 | S1_equal_5types | ◎9 ヘクトルテソーロ 48.3% / ○10 レッドインタクト 21.8% / ▲4 フルオブエナジー 11.3% / △11 アレキサンダーサン 10.8% / ★1 ナムラロビン 1.6% | 1着:4番／2着:10番／3着:9番 | 複勝／ワイド | 10000 | 0 | 8100 | -1900 |
| 12-27 16:40 | NAR nar-20261227-32-03 | race_relative_calibrated_v4 | S2_core_low_variance | ◎9 ヘクトルテソーロ 48.3% / ○10 レッドインタクト 21.8% / ▲4 フルオブエナジー 11.3% / △11 アレキサンダーサン 10.8% / ★1 ナムラロビン 1.6% | 1着:4番／2着:10番／3着:9番 | 複勝／ワイド | 10000 | 0 | 10100 | 100 |
| 12-27 16:40 | NAR nar-20261227-32-03 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎9 ヘクトルテソーロ 48.3% / ○10 レッドインタクト 21.8% / ▲4 フルオブエナジー 11.3% / △11 アレキサンダーサン 10.8% / ★1 ナムラロビン 1.6% | 1着:4番／2着:10番／3着:9番 | ワイド | 10000 | 0 | 7490 | -2510 |
| 12-27 16:40 | NAR nar-20261227-32-03 | race_relative_calibrated_v4 | S4_trio_leverage | ◎9 ヘクトルテソーロ 48.3% / ○10 レッドインタクト 21.8% / ▲4 フルオブエナジー 11.3% / △11 アレキサンダーサン 10.8% / ★1 ナムラロビン 1.6% | 1着:4番／2着:10番／3着:9番 | 複勝／ワイド | 10000 | 0 | 11200 | 1200 |
| 12-27 16:40 | NAR nar-20261227-32-03 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎9 ヘクトルテソーロ 48.3% / ○10 レッドインタクト 21.8% / ▲4 フルオブエナジー 11.3% / △11 アレキサンダーサン 10.8% / ★1 ナムラロビン 1.6% | 1着:4番／2着:10番／3着:9番 | 複勝 | 10000 | 0 | 2000 | -8000 |
| 12-27 16:40 | NAR nar-20261227-32-03 | race_relative_calibrated_v4 | S6_equalized_win | ◎9 ヘクトルテソーロ 48.3% / ○10 レッドインタクト 21.8% / ▲4 フルオブエナジー 11.3% / △11 アレキサンダーサン 10.8% / ★1 ナムラロビン 1.6% | 1着:4番／2着:10番／3着:9番 | 単勝 | 10000 | 0 | 3010 | -6990 |
| 12-27 16:40 | NAR nar-20261227-32-03 | strong_logistic_c010_v2 | S1_equal_5types | ◎9 ヘクトルテソーロ 19.3% / ○10 レッドインタクト 19.1% / ▲11 アレキサンダーサン 13.7% / △4 フルオブエナジー 9.7% / ★7 マヘアラニ 8.1% | 1着:4番／2着:10番／3着:9番 | 複勝／ワイド | 10000 | 0 | 5850 | -4150 |
| 12-27 16:40 | NAR nar-20261227-32-03 | strong_logistic_c010_v2 | S2_core_low_variance | ◎9 ヘクトルテソーロ 19.3% / ○10 レッドインタクト 19.1% / ▲11 アレキサンダーサン 13.7% / △4 フルオブエナジー 9.7% / ★7 マヘアラニ 8.1% | 1着:4番／2着:10番／3着:9番 | 複勝／ワイド | 10000 | 0 | 7850 | -2150 |
| 12-27 16:40 | NAR nar-20261227-32-03 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎9 ヘクトルテソーロ 19.3% / ○10 レッドインタクト 19.1% / ▲11 アレキサンダーサン 13.7% / △4 フルオブエナジー 9.7% / ★7 マヘアラニ 8.1% | 1着:4番／2着:10番／3着:9番 | ワイド | 10000 | 0 | 7040 | -2960 |
| 12-27 16:40 | NAR nar-20261227-32-03 | strong_logistic_c010_v2 | S4_trio_leverage | ◎9 ヘクトルテソーロ 19.3% / ○10 レッドインタクト 19.1% / ▲11 アレキサンダーサン 13.7% / △4 フルオブエナジー 9.7% / ★7 マヘアラニ 8.1% | 1着:4番／2着:10番／3着:9番 | 複勝／ワイド | 10000 | 0 | 9700 | -300 |
| 12-27 16:40 | NAR nar-20261227-32-03 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎9 ヘクトルテソーロ 19.3% / ○10 レッドインタクト 19.1% / ▲11 アレキサンダーサン 13.7% / △4 フルオブエナジー 9.7% / ★7 マヘアラニ 8.1% | 1着:4番／2着:10番／3着:9番 | ワイド | 10000 | 0 | 8740 | -1260 |
| 12-27 16:40 | NAR nar-20261227-32-03 | strong_logistic_c010_v2 | S6_equalized_win | ◎9 ヘクトルテソーロ 19.3% / ○10 レッドインタクト 19.1% / ▲11 アレキサンダーサン 13.7% / △4 フルオブエナジー 9.7% / ★7 マヘアラニ 8.1% | 1着:4番／2着:10番／3着:9番 | 単勝 | 10000 | 0 | 3870 | -6130 |
| 12-27 16:30 | NAR nar-20261227-11-11 | race_relative_calibrated_v4 | S1_equal_5types | ◎9 ブラックトルネード 39.2% / ○11 ダミエ 16.5% / ▲8 テンフェリーチェ 15.9% / △1 マルーントリック 9.7% / ★6 ヘクトプリンセス 7.2% | 1着:6番／2着:11番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 16:30 | NAR nar-20261227-11-11 | race_relative_calibrated_v4 | S2_core_low_variance | ◎9 ブラックトルネード 39.2% / ○11 ダミエ 16.5% / ▲8 テンフェリーチェ 15.9% / △1 マルーントリック 9.7% / ★6 ヘクトプリンセス 7.2% | 1着:6番／2着:11番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 16:30 | NAR nar-20261227-11-11 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎9 ブラックトルネード 39.2% / ○11 ダミエ 16.5% / ▲8 テンフェリーチェ 15.9% / △1 マルーントリック 9.7% / ★6 ヘクトプリンセス 7.2% | 1着:6番／2着:11番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 16:30 | NAR nar-20261227-11-11 | race_relative_calibrated_v4 | S4_trio_leverage | ◎9 ブラックトルネード 39.2% / ○11 ダミエ 16.5% / ▲8 テンフェリーチェ 15.9% / △1 マルーントリック 9.7% / ★6 ヘクトプリンセス 7.2% | 1着:6番／2着:11番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 16:30 | NAR nar-20261227-11-11 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎9 ブラックトルネード 39.2% / ○11 ダミエ 16.5% / ▲8 テンフェリーチェ 15.9% / △1 マルーントリック 9.7% / ★6 ヘクトプリンセス 7.2% | 1着:6番／2着:11番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 16:30 | NAR nar-20261227-11-11 | race_relative_calibrated_v4 | S6_equalized_win | ◎9 ブラックトルネード 39.2% / ○11 ダミエ 16.5% / ▲8 テンフェリーチェ 15.9% / △1 マルーントリック 9.7% / ★6 ヘクトプリンセス 7.2% | 1着:6番／2着:11番／3着:5番 | 単勝 | 10000 | 0 | 16100 | 6100 |
| 12-27 16:30 | NAR nar-20261227-11-11 | strong_logistic_c010_v2 | S1_equal_5types | ◎11 ダミエ 22.9% / ○9 ブラックトルネード 16.4% / ▲8 テンフェリーチェ 13.0% / △4 アメイジングスター 9.1% / ★6 ヘクトプリンセス 7.9% | 1着:6番／2着:11番／3着:5番 | 複勝 | 10000 | 0 | 6300 | -3700 |
| 12-27 16:30 | NAR nar-20261227-11-11 | strong_logistic_c010_v2 | S2_core_low_variance | ◎11 ダミエ 22.9% / ○9 ブラックトルネード 16.4% / ▲8 テンフェリーチェ 13.0% / △4 アメイジングスター 9.1% / ★6 ヘクトプリンセス 7.9% | 1着:6番／2着:11番／3着:5番 | 複勝 | 10000 | 0 | 10500 | 500 |
| 12-27 16:30 | NAR nar-20261227-11-11 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎11 ダミエ 22.9% / ○9 ブラックトルネード 16.4% / ▲8 テンフェリーチェ 13.0% / △4 アメイジングスター 9.1% / ★6 ヘクトプリンセス 7.9% | 1着:6番／2着:11番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 16:30 | NAR nar-20261227-11-11 | strong_logistic_c010_v2 | S4_trio_leverage | ◎11 ダミエ 22.9% / ○9 ブラックトルネード 16.4% / ▲8 テンフェリーチェ 13.0% / △4 アメイジングスター 9.1% / ★6 ヘクトプリンセス 7.9% | 1着:6番／2着:11番／3着:5番 | 複勝 | 10000 | 0 | 8400 | -1600 |
| 12-27 16:30 | NAR nar-20261227-11-11 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎11 ダミエ 22.9% / ○9 ブラックトルネード 16.4% / ▲8 テンフェリーチェ 13.0% / △4 アメイジングスター 9.1% / ★6 ヘクトプリンセス 7.9% | 1着:6番／2着:11番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 16:30 | NAR nar-20261227-11-11 | strong_logistic_c010_v2 | S6_equalized_win | ◎11 ダミエ 22.9% / ○9 ブラックトルネード 16.4% / ▲8 テンフェリーチェ 13.0% / △4 アメイジングスター 9.1% / ★6 ヘクトプリンセス 7.9% | 1着:6番／2着:11番／3着:5番 | 単勝 | 10000 | 0 | 14490 | 4490 |
| 12-27 16:20 | NAR nar-20261227-22-06 | race_relative_calibrated_v4 | S1_equal_5types | ◎8 ワカムシャ 47.0% / ○11 ベアフォースワン 30.9% / ▲9 カドバンソコヂカラ 7.5% / △6 ウレシイゴサン 5.4% / ★3 ハートロック 2.8% | 1着:11番／2着:12番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 16:20 | NAR nar-20261227-22-06 | race_relative_calibrated_v4 | S2_core_low_variance | ◎8 ワカムシャ 47.0% / ○11 ベアフォースワン 30.9% / ▲9 カドバンソコヂカラ 7.5% / △6 ウレシイゴサン 5.4% / ★3 ハートロック 2.8% | 1着:11番／2着:12番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 16:20 | NAR nar-20261227-22-06 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎8 ワカムシャ 47.0% / ○11 ベアフォースワン 30.9% / ▲9 カドバンソコヂカラ 7.5% / △6 ウレシイゴサン 5.4% / ★3 ハートロック 2.8% | 1着:11番／2着:12番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 16:20 | NAR nar-20261227-22-06 | race_relative_calibrated_v4 | S4_trio_leverage | ◎8 ワカムシャ 47.0% / ○11 ベアフォースワン 30.9% / ▲9 カドバンソコヂカラ 7.5% / △6 ウレシイゴサン 5.4% / ★3 ハートロック 2.8% | 1着:11番／2着:12番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 16:20 | NAR nar-20261227-22-06 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎8 ワカムシャ 47.0% / ○11 ベアフォースワン 30.9% / ▲9 カドバンソコヂカラ 7.5% / △6 ウレシイゴサン 5.4% / ★3 ハートロック 2.8% | 1着:11番／2着:12番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 16:20 | NAR nar-20261227-22-06 | race_relative_calibrated_v4 | S6_equalized_win | ◎8 ワカムシャ 47.0% / ○11 ベアフォースワン 30.9% / ▲9 カドバンソコヂカラ 7.5% / △6 ウレシイゴサン 5.4% / ★3 ハートロック 2.8% | 1着:11番／2着:12番／3着:3番 | 単勝 | 10000 | 0 | 15200 | 5200 |
| 12-27 16:20 | NAR nar-20261227-22-06 | strong_logistic_c010_v2 | S1_equal_5types | ◎8 ワカムシャ 27.8% / ○11 ベアフォースワン 23.4% / ▲6 ウレシイゴサン 10.5% / △9 カドバンソコヂカラ 9.2% / ★3 ハートロック 6.2% | 1着:11番／2着:12番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 16:20 | NAR nar-20261227-22-06 | strong_logistic_c010_v2 | S2_core_low_variance | ◎8 ワカムシャ 27.8% / ○11 ベアフォースワン 23.4% / ▲6 ウレシイゴサン 10.5% / △9 カドバンソコヂカラ 9.2% / ★3 ハートロック 6.2% | 1着:11番／2着:12番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 16:20 | NAR nar-20261227-22-06 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎8 ワカムシャ 27.8% / ○11 ベアフォースワン 23.4% / ▲6 ウレシイゴサン 10.5% / △9 カドバンソコヂカラ 9.2% / ★3 ハートロック 6.2% | 1着:11番／2着:12番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 16:20 | NAR nar-20261227-22-06 | strong_logistic_c010_v2 | S4_trio_leverage | ◎8 ワカムシャ 27.8% / ○11 ベアフォースワン 23.4% / ▲6 ウレシイゴサン 10.5% / △9 カドバンソコヂカラ 9.2% / ★3 ハートロック 6.2% | 1着:11番／2着:12番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 16:20 | NAR nar-20261227-22-06 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎8 ワカムシャ 27.8% / ○11 ベアフォースワン 23.4% / ▲6 ウレシイゴサン 10.5% / △9 カドバンソコヂカラ 9.2% / ★3 ハートロック 6.2% | 1着:11番／2着:12番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 16:20 | NAR nar-20261227-22-06 | strong_logistic_c010_v2 | S6_equalized_win | ◎8 ワカムシャ 27.8% / ○11 ベアフォースワン 23.4% / ▲6 ウレシイゴサン 10.5% / △9 カドバンソコヂカラ 9.2% / ★3 ハートロック 6.2% | 1着:11番／2着:12番／3着:3番 | 単勝 | 10000 | 0 | 15200 | 5200 |
| 12-27 16:10 | NAR nar-20261227-32-02 | race_relative_calibrated_v4 | S1_equal_5types | ◎2 ナムラウルフ 48.7% / ○6 アオゾラツネミ 13.7% / ▲4 ダイヴ 12.1% / △1 モズノンノン 5.0% / ★8 ココニイルヨ 4.5% | 1着:2番／2着:6番／3着:11番 | 単勝／複勝／馬連／ワイド | 10000 | 0 | 44930 | 34930 |
| 12-27 16:10 | NAR nar-20261227-32-02 | race_relative_calibrated_v4 | S2_core_low_variance | ◎2 ナムラウルフ 48.7% / ○6 アオゾラツネミ 13.7% / ▲4 ダイヴ 12.1% / △1 モズノンノン 5.0% / ★8 ココニイルヨ 4.5% | 1着:2番／2着:6番／3着:11番 | 複勝／単勝／ワイド | 10000 | 0 | 29850 | 19850 |
| 12-27 16:10 | NAR nar-20261227-32-02 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎2 ナムラウルフ 48.7% / ○6 アオゾラツネミ 13.7% / ▲4 ダイヴ 12.1% / △1 モズノンノン 5.0% / ★8 ココニイルヨ 4.5% | 1着:2番／2着:6番／3着:11番 | 馬連／ワイド | 10000 | 0 | 72740 | 62740 |
| 12-27 16:10 | NAR nar-20261227-32-02 | race_relative_calibrated_v4 | S4_trio_leverage | ◎2 ナムラウルフ 48.7% / ○6 アオゾラツネミ 13.7% / ▲4 ダイヴ 12.1% / △1 モズノンノン 5.0% / ★8 ココニイルヨ 4.5% | 1着:2番／2着:6番／3着:11番 | 単勝／複勝／ワイド | 10000 | 0 | 42700 | 32700 |
| 12-27 16:10 | NAR nar-20261227-32-02 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎2 ナムラウルフ 48.7% / ○6 アオゾラツネミ 13.7% / ▲4 ダイヴ 12.1% / △1 モズノンノン 5.0% / ★8 ココニイルヨ 4.5% | 1着:2番／2着:6番／3着:11番 | 単勝／馬連／複勝 | 10000 | 0 | 54720 | 44720 |
| 12-27 16:10 | NAR nar-20261227-32-02 | race_relative_calibrated_v4 | S6_equalized_win | ◎2 ナムラウルフ 48.7% / ○6 アオゾラツネミ 13.7% / ▲4 ダイヴ 12.1% / △1 モズノンノン 5.0% / ★8 ココニイルヨ 4.5% | 1着:2番／2着:6番／3着:11番 | 単勝 | 10000 | 0 | 9180 | -820 |
| 12-27 16:10 | NAR nar-20261227-32-02 | strong_logistic_c010_v2 | S1_equal_5types | ◎2 ナムラウルフ 15.1% / ○4 ダイヴ 13.7% / ▲9 ウルトラマックス 13.6% / △6 アオゾラツネミ 12.9% / ★1 モズノンノン 12.2% | 1着:2番／2着:6番／3着:11番 | 単勝／複勝／馬連 | 10000 | 0 | 27740 | 17740 |
| 12-27 16:10 | NAR nar-20261227-32-02 | strong_logistic_c010_v2 | S2_core_low_variance | ◎2 ナムラウルフ 15.1% / ○4 ダイヴ 13.7% / ▲9 ウルトラマックス 13.6% / △6 アオゾラツネミ 12.9% / ★1 モズノンノン 12.2% | 1着:2番／2着:6番／3着:11番 | 複勝／単勝 | 10000 | 0 | 15300 | 5300 |
| 12-27 16:10 | NAR nar-20261227-32-02 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎2 ナムラウルフ 15.1% / ○4 ダイヴ 13.7% / ▲9 ウルトラマックス 13.6% / △6 アオゾラツネミ 12.9% / ★1 モズノンノン 12.2% | 1着:2番／2着:6番／3着:11番 | 馬連／ワイド | 10000 | 0 | 52750 | 42750 |
| 12-27 16:10 | NAR nar-20261227-32-02 | strong_logistic_c010_v2 | S4_trio_leverage | ◎2 ナムラウルフ 15.1% / ○4 ダイヴ 13.7% / ▲9 ウルトラマックス 13.6% / △6 アオゾラツネミ 12.9% / ★1 モズノンノン 12.2% | 1着:2番／2着:6番／3着:11番 | 単勝／複勝 | 10000 | 0 | 13600 | 3600 |
| 12-27 16:10 | NAR nar-20261227-32-02 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎2 ナムラウルフ 15.1% / ○4 ダイヴ 13.7% / ▲9 ウルトラマックス 13.6% / △6 アオゾラツネミ 12.9% / ★1 モズノンノン 12.2% | 1着:2番／2着:6番／3着:11番 | 馬連 | 10000 | 0 | 15840 | 5840 |
| 12-27 16:10 | NAR nar-20261227-32-02 | strong_logistic_c010_v2 | S6_equalized_win | ◎2 ナムラウルフ 15.1% / ○4 ダイヴ 13.7% / ▲9 ウルトラマックス 13.6% / △6 アオゾラツネミ 12.9% / ★1 モズノンノン 12.2% | 1着:2番／2着:6番／3着:11番 | 単勝 | 10000 | 0 | 10540 | 540 |
| 12-27 15:55 | NAR nar-20261227-11-10 | race_relative_calibrated_v4 | S1_equal_5types | ◎3 アステローペ 40.4% / ○4 プリンセスナイト 18.8% / ▲6 ミヤギシリウス 15.9% / △2 リコーブルーアイ 9.7% / ★12 アルシャンティ 6.2% | 1着:3番／2着:2番／3着:12番 | 単勝／複勝／馬連 | 10000 | 0 | 13320 | 3320 |
| 12-27 15:55 | NAR nar-20261227-11-10 | race_relative_calibrated_v4 | S2_core_low_variance | ◎3 アステローペ 40.4% / ○4 プリンセスナイト 18.8% / ▲6 ミヤギシリウス 15.9% / △2 リコーブルーアイ 9.7% / ★12 アルシャンティ 6.2% | 1着:3番／2着:2番／3着:12番 | 複勝／単勝 | 10000 | 0 | 10400 | 400 |
| 12-27 15:55 | NAR nar-20261227-11-10 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎3 アステローペ 40.4% / ○4 プリンセスナイト 18.8% / ▲6 ミヤギシリウス 15.9% / △2 リコーブルーアイ 9.7% / ★12 アルシャンティ 6.2% | 1着:3番／2着:2番／3着:12番 | 馬連／ワイド | 10000 | 0 | 11020 | 1020 |
| 12-27 15:55 | NAR nar-20261227-11-10 | race_relative_calibrated_v4 | S4_trio_leverage | ◎3 アステローペ 40.4% / ○4 プリンセスナイト 18.8% / ▲6 ミヤギシリウス 15.9% / △2 リコーブルーアイ 9.7% / ★12 アルシャンティ 6.2% | 1着:3番／2着:2番／3着:12番 | 単勝／複勝 | 10000 | 0 | 9400 | -600 |
| 12-27 15:55 | NAR nar-20261227-11-10 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎3 アステローペ 40.4% / ○4 プリンセスナイト 18.8% / ▲6 ミヤギシリウス 15.9% / △2 リコーブルーアイ 9.7% / ★12 アルシャンティ 6.2% | 1着:3番／2着:2番／3着:12番 | 単勝／馬連／複勝 | 10000 | 0 | 20420 | 10420 |
| 12-27 15:55 | NAR nar-20261227-11-10 | race_relative_calibrated_v4 | S6_equalized_win | ◎3 アステローペ 40.4% / ○4 プリンセスナイト 18.8% / ▲6 ミヤギシリウス 15.9% / △2 リコーブルーアイ 9.7% / ★12 アルシャンティ 6.2% | 1着:3番／2着:2番／3着:12番 | 単勝 | 10000 | 0 | 7020 | -2980 |
| 12-27 15:55 | NAR nar-20261227-11-10 | strong_logistic_c010_v2 | S1_equal_5types | ◎12 アルシャンティ 15.6% / ○9 ナイスカプチーノ 14.9% / ▲4 プリンセスナイト 12.8% / △3 アステローペ 12.4% / ★2 リコーブルーアイ 9.2% | 1着:3番／2着:2番／3着:12番 | 複勝 | 10000 | 0 | 3900 | -6100 |
| 12-27 15:55 | NAR nar-20261227-11-10 | strong_logistic_c010_v2 | S2_core_low_variance | ◎12 アルシャンティ 15.6% / ○9 ナイスカプチーノ 14.9% / ▲4 プリンセスナイト 12.8% / △3 アステローペ 12.4% / ★2 リコーブルーアイ 9.2% | 1着:3番／2着:2番／3着:12番 | 複勝 | 10000 | 0 | 6500 | -3500 |
| 12-27 15:55 | NAR nar-20261227-11-10 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎12 アルシャンティ 15.6% / ○9 ナイスカプチーノ 14.9% / ▲4 プリンセスナイト 12.8% / △3 アステローペ 12.4% / ★2 リコーブルーアイ 9.2% | 1着:3番／2着:2番／3着:12番 | ワイド | 10000 | 0 | 4180 | -5820 |
| 12-27 15:55 | NAR nar-20261227-11-10 | strong_logistic_c010_v2 | S4_trio_leverage | ◎12 アルシャンティ 15.6% / ○9 ナイスカプチーノ 14.9% / ▲4 プリンセスナイト 12.8% / △3 アステローペ 12.4% / ★2 リコーブルーアイ 9.2% | 1着:3番／2着:2番／3着:12番 | 複勝 | 10000 | 0 | 5200 | -4800 |
| 12-27 15:55 | NAR nar-20261227-11-10 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎12 アルシャンティ 15.6% / ○9 ナイスカプチーノ 14.9% / ▲4 プリンセスナイト 12.8% / △3 アステローペ 12.4% / ★2 リコーブルーアイ 9.2% | 1着:3番／2着:2番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 15:55 | NAR nar-20261227-11-10 | strong_logistic_c010_v2 | S6_equalized_win | ◎12 アルシャンティ 15.6% / ○9 ナイスカプチーノ 14.9% / ▲4 プリンセスナイト 12.8% / △3 アステローペ 12.4% / ★2 リコーブルーアイ 9.2% | 1着:3番／2着:2番／3着:12番 | 単勝 | 10000 | 0 | 6750 | -3250 |
| 12-27 15:30 | NAR nar-20261227-32-01 | race_relative_calibrated_v4 | S1_equal_5types | ◎1 イクシオンテソーロ 38.7% / ○2 リリカルドール 29.2% / ▲4 ハオツー 17.7% / △7 シルバービーナス 5.2% / ★8 カシノスアレス 2.0% | 1着:7番／2着:12番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 15:30 | NAR nar-20261227-32-01 | race_relative_calibrated_v4 | S2_core_low_variance | ◎1 イクシオンテソーロ 38.7% / ○2 リリカルドール 29.2% / ▲4 ハオツー 17.7% / △7 シルバービーナス 5.2% / ★8 カシノスアレス 2.0% | 1着:7番／2着:12番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 15:30 | NAR nar-20261227-32-01 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎1 イクシオンテソーロ 38.7% / ○2 リリカルドール 29.2% / ▲4 ハオツー 17.7% / △7 シルバービーナス 5.2% / ★8 カシノスアレス 2.0% | 1着:7番／2着:12番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 15:30 | NAR nar-20261227-32-01 | race_relative_calibrated_v4 | S4_trio_leverage | ◎1 イクシオンテソーロ 38.7% / ○2 リリカルドール 29.2% / ▲4 ハオツー 17.7% / △7 シルバービーナス 5.2% / ★8 カシノスアレス 2.0% | 1着:7番／2着:12番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 15:30 | NAR nar-20261227-32-01 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎1 イクシオンテソーロ 38.7% / ○2 リリカルドール 29.2% / ▲4 ハオツー 17.7% / △7 シルバービーナス 5.2% / ★8 カシノスアレス 2.0% | 1着:7番／2着:12番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 15:30 | NAR nar-20261227-32-01 | race_relative_calibrated_v4 | S6_equalized_win | ◎1 イクシオンテソーロ 38.7% / ○2 リリカルドール 29.2% / ▲4 ハオツー 17.7% / △7 シルバービーナス 5.2% / ★8 カシノスアレス 2.0% | 1着:7番／2着:12番／3着:8番 | 単勝 | 10000 | 0 | 8580 | -1420 |
| 12-27 15:30 | NAR nar-20261227-32-01 | strong_logistic_c010_v2 | S1_equal_5types | ◎1 イクシオンテソーロ 21.8% / ○2 リリカルドール 12.9% / ▲11 シシキバーレ 10.9% / △4 ハオツー 8.8% / ★8 カシノスアレス 8.8% | 1着:7番／2着:12番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 15:30 | NAR nar-20261227-32-01 | strong_logistic_c010_v2 | S2_core_low_variance | ◎1 イクシオンテソーロ 21.8% / ○2 リリカルドール 12.9% / ▲11 シシキバーレ 10.9% / △4 ハオツー 8.8% / ★8 カシノスアレス 8.8% | 1着:7番／2着:12番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 15:30 | NAR nar-20261227-32-01 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎1 イクシオンテソーロ 21.8% / ○2 リリカルドール 12.9% / ▲11 シシキバーレ 10.9% / △4 ハオツー 8.8% / ★8 カシノスアレス 8.8% | 1着:7番／2着:12番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 15:30 | NAR nar-20261227-32-01 | strong_logistic_c010_v2 | S4_trio_leverage | ◎1 イクシオンテソーロ 21.8% / ○2 リリカルドール 12.9% / ▲11 シシキバーレ 10.9% / △4 ハオツー 8.8% / ★8 カシノスアレス 8.8% | 1着:7番／2着:12番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 15:30 | NAR nar-20261227-32-01 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎1 イクシオンテソーロ 21.8% / ○2 リリカルドール 12.9% / ▲11 シシキバーレ 10.9% / △4 ハオツー 8.8% / ★8 カシノスアレス 8.8% | 1着:7番／2着:12番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 15:30 | NAR nar-20261227-32-01 | strong_logistic_c010_v2 | S6_equalized_win | ◎1 イクシオンテソーロ 21.8% / ○2 リリカルドール 12.9% / ▲11 シシキバーレ 10.9% / △4 ハオツー 8.8% / ★8 カシノスアレス 8.8% | 1着:7番／2着:12番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 15:20 | NAR nar-20261227-11-09 | race_relative_calibrated_v4 | S1_equal_5types | ◎9 エクササイズ 17.1% / ○4 キッスミーアイ 16.0% / ▲3 フタイテンホイール 12.5% / △7 エイシントゥラン 10.8% / ★1 オーロラアーク 9.9% | 1着:9番／2着:7番／3着:11番 | 単勝／複勝／馬連 | 10000 | 0 | 17400 | 7400 |
| 12-27 15:20 | NAR nar-20261227-11-09 | race_relative_calibrated_v4 | S2_core_low_variance | ◎9 エクササイズ 17.1% / ○4 キッスミーアイ 16.0% / ▲3 フタイテンホイール 12.5% / △7 エイシントゥラン 10.8% / ★1 オーロラアーク 9.9% | 1着:9番／2着:7番／3着:11番 | 複勝／単勝 | 10000 | 0 | 12000 | 2000 |
| 12-27 15:20 | NAR nar-20261227-11-09 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎9 エクササイズ 17.1% / ○4 キッスミーアイ 16.0% / ▲3 フタイテンホイール 12.5% / △7 エイシントゥラン 10.8% / ★1 オーロラアーク 9.9% | 1着:9番／2着:7番／3着:11番 | 馬連／ワイド | 10000 | 0 | 23650 | 13650 |
| 12-27 15:20 | NAR nar-20261227-11-09 | race_relative_calibrated_v4 | S4_trio_leverage | ◎9 エクササイズ 17.1% / ○4 キッスミーアイ 16.0% / ▲3 フタイテンホイール 12.5% / △7 エイシントゥラン 10.8% / ★1 オーロラアーク 9.9% | 1着:9番／2着:7番／3着:11番 | 単勝／複勝 | 10000 | 0 | 10800 | 800 |
| 12-27 15:20 | NAR nar-20261227-11-09 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎9 エクササイズ 17.1% / ○4 キッスミーアイ 16.0% / ▲3 フタイテンホイール 12.5% / △7 エイシントゥラン 10.8% / ★1 オーロラアーク 9.9% | 1着:9番／2着:7番／3着:11番 | 馬連 | 10000 | 0 | 7800 | -2200 |
| 12-27 15:20 | NAR nar-20261227-11-09 | race_relative_calibrated_v4 | S6_equalized_win | ◎9 エクササイズ 17.1% / ○4 キッスミーアイ 16.0% / ▲3 フタイテンホイール 12.5% / △7 エイシントゥラン 10.8% / ★1 オーロラアーク 9.9% | 1着:9番／2着:7番／3着:11番 | 単勝 | 10000 | 0 | 7200 | -2800 |
| 12-27 15:20 | NAR nar-20261227-11-09 | strong_logistic_c010_v2 | S1_equal_5types | ◎1 オーロラアーク 14.8% / ○9 エクササイズ 12.9% / ▲5 セローム 10.6% / △2 マイダスタッチ 9.3% / ★4 キッスミーアイ 9.1% | 1着:9番／2着:7番／3着:11番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 15:20 | NAR nar-20261227-11-09 | strong_logistic_c010_v2 | S2_core_low_variance | ◎1 オーロラアーク 14.8% / ○9 エクササイズ 12.9% / ▲5 セローム 10.6% / △2 マイダスタッチ 9.3% / ★4 キッスミーアイ 9.1% | 1着:9番／2着:7番／3着:11番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 15:20 | NAR nar-20261227-11-09 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎1 オーロラアーク 14.8% / ○9 エクササイズ 12.9% / ▲5 セローム 10.6% / △2 マイダスタッチ 9.3% / ★4 キッスミーアイ 9.1% | 1着:9番／2着:7番／3着:11番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 15:20 | NAR nar-20261227-11-09 | strong_logistic_c010_v2 | S4_trio_leverage | ◎1 オーロラアーク 14.8% / ○9 エクササイズ 12.9% / ▲5 セローム 10.6% / △2 マイダスタッチ 9.3% / ★4 キッスミーアイ 9.1% | 1着:9番／2着:7番／3着:11番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 15:20 | NAR nar-20261227-11-09 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎1 オーロラアーク 14.8% / ○9 エクササイズ 12.9% / ▲5 セローム 10.6% / △2 マイダスタッチ 9.3% / ★4 キッスミーアイ 9.1% | 1着:9番／2着:7番／3着:11番 | ― | 10000 | 0 | 0 | -10000 |
| 12-27 15:20 | NAR nar-20261227-11-09 | strong_logistic_c010_v2 | S6_equalized_win | ◎1 オーロラアーク 14.8% / ○9 エクササイズ 12.9% / ▲5 セローム 10.6% / △2 マイダスタッチ 9.3% / ★4 キッスミーアイ 9.1% | 1着:9番／2着:7番／3着:11番 | 単勝 | 10000 | 0 | 10200 | 200 |


## 事後の定量診断研究（Layer A/B）
独立した事後診断。事前封印された昇格用レースを除外し、本番判定や配分を書き換えません。
診断入力コミット: 8efcfda2152400f6bc128fda1168d4645371b5b5。候補取得 183 R、封印済み除外 724 R。
定量診断データSHA: 94ab2d725013ae4a114ad86bbd96db66e6fe557a88dbde81774a90b3190d3f37
JRA: 適格精算 20 R、採点 0 R / 0 開催日。判定なし（標本不足または未計測）。
NAR: 適格精算 163 R、採点 106 R / 14 開催日。診断あり。
仮説 6 件、PR候補 0 件。


[統合研究モニターへ戻る](UNIFIED_MONITOR.md)
