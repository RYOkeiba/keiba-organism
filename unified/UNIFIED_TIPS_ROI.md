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
NAR: 稼働モデル race_relative_calibrated_v4。適格学習 784件（学習済み）、候補 なし、比較 0件。新候補なし。
前の試験: race_relative_calibrated_v4 対 非公開の研究対照、300件。
昇格後監視: 標本不足（333件）。自動切戻しなし。前版の保存済み証跡と再現結果の照合が必要。

## 当日・今後の予想（JST）
| 発走 | 場コード・レース | 状態 | モデル | 印・馬名・勝率 | S5の仮想配分・理由／S1の対照 |
|---|---|---|---|---|---|
| 12-26 09:45 | JRA 09 / 1R | 窓を逃した | ― | ― | ― |
| 12-26 10:00 | JRA 06 / 1R | 窓を逃した | ― | ― | ― |
| 12-26 10:15 | JRA 09 / 2R | 窓を逃した | ― | ― | ― |
| 12-26 10:30 | JRA 06 / 2R | 窓を逃した | ― | ― | ― |
| 12-26 10:40 | NAR 11 / 1R | 発走前ロック | race_relative_calibrated_v4 / S1_equal_5types | ◎7 ジュエルレジーナ 27.8% / ○3 クロノレガリス 26.4% / ▲1 コンバットベラ 19.3% / △4 キタノボニータ 11.3% / ★9 ティアラティアレ 3.3% | 単勝 7 ¥2,000 / 複勝 7 ¥3,000 / 馬連 3-7 ¥700 / 馬連 1-7 ¥700 / 馬連 4-7 ¥600 / ワイド 3-7 ¥1,500 / ワイド 1-7 ¥1,500。未投資 ¥0。三連複を外し、単勝2,000円・複勝3,000円・馬連2,000円・ワイド3,000円。 |
| 12-26 10:40 | NAR 11 / 1R | 発走前ロック | race_relative_calibrated_v4 / S5_adaptive_allocator | ◎7 ジュエルレジーナ 27.8% / ○3 クロノレガリス 26.4% / ▲1 コンバットベラ 19.3% / △4 キタノボニータ 11.3% / ★9 ティアラティアレ 3.3% | ワイド 3-7 ¥2,600 / ワイド 1-7 ¥2,100 / ワイド 4-7 ¥1,300 / 馬連 3-7 ¥1,900 / 馬連 1-7 ¥1,300 / 馬連 4-7 ¥800。未投資 ¥0。上位が競るためワイド・馬連へ配分。 p1=0.278、上位差=0.015、エントロピー=0.795。 |
| 12-26 10:40 | NAR 11 / 1R | 発走前ロック | strong_logistic_c010_v2 / S1_equal_5types | ◎3 クロノレガリス 26.4% / ○4 キタノボニータ 10.5% / ▲1 コンバットベラ 9.6% / △9 ティアラティアレ 9.4% / ★7 ジュエルレジーナ 9.1% | 単勝 3 ¥2,000 / 複勝 3 ¥3,000 / 馬連 3-4 ¥700 / 馬連 1-3 ¥700 / 馬連 3-9 ¥600 / ワイド 3-4 ¥1,500 / ワイド 1-3 ¥1,500。未投資 ¥0。三連複を外し、単勝2,000円・複勝3,000円・馬連2,000円・ワイド3,000円。 |
| 12-26 10:40 | NAR 11 / 1R | 発走前ロック | strong_logistic_c010_v2 / S5_adaptive_allocator | ◎3 クロノレガリス 26.4% / ○4 キタノボニータ 10.5% / ▲1 コンバットベラ 9.6% / △9 ティアラティアレ 9.4% / ★7 ジュエルレジーナ 9.1% | ワイド 3-4 ¥4,200 / ワイド 1-3 ¥3,800 / 馬連 3-4 ¥700 / 馬連 1-3 ¥700 / 馬連 3-9 ¥600。未投資 ¥0。予測が分散しているため、ワイド8,000円・馬連2,000円を仮想配分。 p1=0.264、上位差=0.159、エントロピー=0.946。 |
| 12-26 10:45 | JRA 09 / 3R | 窓を逃した | ― | ― | ― |
| 12-26 11:00 | JRA 06 / 3R | 窓を逃した | ― | ― | ― |
| 12-26 11:15 | JRA 09 / 4R | 窓を逃した | ― | ― | ― |
| 12-26 11:15 | NAR 11 / 2R | 発走前ロック | race_relative_calibrated_v4 / S1_equal_5types | ◎6 フクノハリファ 42.9% / ○10 ティーライトニング 20.9% / ▲2 ロジタイガー 11.5% / △3 ブラウオリゾン 7.2% / ★7 ナナセショー 4.5% | 単勝 6 ¥2,000 / 複勝 6 ¥3,000 / 馬連 6-10 ¥700 / 馬連 2-6 ¥700 / 馬連 3-6 ¥600 / ワイド 6-10 ¥1,500 / ワイド 2-6 ¥1,500。未投資 ¥0。三連複を外し、単勝2,000円・複勝3,000円・馬連2,000円・ワイド3,000円。 |
| 12-26 11:15 | NAR 11 / 2R | 発走前ロック | race_relative_calibrated_v4 / S5_adaptive_allocator | ◎6 フクノハリファ 42.9% / ○10 ティーライトニング 20.9% / ▲2 ロジタイガー 11.5% / △3 ブラウオリゾン 7.2% / ★7 ナナセショー 4.5% | 単勝 6 ¥5,000 / 馬連 6-10 ¥1,600 / 馬連 2-6 ¥900 / 馬連 3-6 ¥500 / 複勝 6 ¥2,000。未投資 ¥0。首位優勢なので、単勝5,000円・馬連3,000円・◎複勝2,000円。 p1=0.429、上位差=0.220、エントロピー=0.754。 |
| 12-26 11:15 | NAR 11 / 2R | 発走前ロック | strong_logistic_c010_v2 / S1_equal_5types | ◎10 ティーライトニング 34.7% / ○6 フクノハリファ 15.9% / ▲3 ブラウオリゾン 15.0% / △7 ナナセショー 7.6% / ★2 ロジタイガー 7.1% | 単勝 10 ¥2,000 / 複勝 10 ¥3,000 / 馬連 6-10 ¥700 / 馬連 3-10 ¥700 / 馬連 7-10 ¥600 / ワイド 6-10 ¥1,500 / ワイド 3-10 ¥1,500。未投資 ¥0。三連複を外し、単勝2,000円・複勝3,000円・馬連2,000円・ワイド3,000円。 |
| 12-26 11:15 | NAR 11 / 2R | 発走前ロック | strong_logistic_c010_v2 / S5_adaptive_allocator | ◎10 ティーライトニング 34.7% / ○6 フクノハリファ 15.9% / ▲3 ブラウオリゾン 15.0% / △7 ナナセショー 7.6% / ★2 ロジタイガー 7.1% | ワイド 6-10 ¥2,400 / ワイド 3-10 ¥2,300 / ワイド 7-10 ¥1,300 / 馬連 6-10 ¥1,700 / 馬連 3-10 ¥1,600 / 馬連 7-10 ¥700。未投資 ¥0。上位が競るためワイド・馬連へ配分。 p1=0.347、上位差=0.188、エントロピー=0.852。 |
| 12-26 11:30 | JRA 06 / 4R | 窓を逃した | ― | ― | ― |
| 12-26 11:50 | NAR 11 / 3R | 発走前ロック | race_relative_calibrated_v4 / S1_equal_5types | ◎7 エコロアレス 49.2% / ○6 マブシサ 19.6% / ▲5 アズサ 7.6% / △3 フッカツノジャンボ 5.1% / ★9 エリオステモン 4.4% | 単勝 7 ¥2,000 / 複勝 7 ¥3,000 / 馬連 6-7 ¥700 / 馬連 5-7 ¥700 / 馬連 3-7 ¥600 / ワイド 6-7 ¥1,500 / ワイド 5-7 ¥1,500。未投資 ¥0。三連複を外し、単勝2,000円・複勝3,000円・馬連2,000円・ワイド3,000円。 |
| 12-26 11:50 | NAR 11 / 3R | 発走前ロック | race_relative_calibrated_v4 / S5_adaptive_allocator | ◎7 エコロアレス 49.2% / ○6 マブシサ 19.6% / ▲5 アズサ 7.6% / △3 フッカツノジャンボ 5.1% / ★9 エリオステモン 4.4% | 単勝 7 ¥5,000 / 馬連 6-7 ¥1,900 / 馬連 5-7 ¥700 / 馬連 3-7 ¥400 / 複勝 7 ¥2,000。未投資 ¥0。首位優勢なので、単勝5,000円・馬連3,000円・◎複勝2,000円。 p1=0.492、上位差=0.296、エントロピー=0.700。 |
| 12-26 11:50 | NAR 11 / 3R | 発走前ロック | strong_logistic_c010_v2 / S1_equal_5types | ◎7 エコロアレス 34.6% / ○6 マブシサ 10.0% / ▲5 アズサ 8.8% / △3 フッカツノジャンボ 8.5% / ★11 リトルコリンズ 7.4% | 単勝 7 ¥2,000 / 複勝 7 ¥3,000 / 馬連 6-7 ¥700 / 馬連 5-7 ¥700 / 馬連 3-7 ¥600 / ワイド 6-7 ¥1,500 / ワイド 5-7 ¥1,500。未投資 ¥0。三連複を外し、単勝2,000円・複勝3,000円・馬連2,000円・ワイド3,000円。 |
| 12-26 11:50 | NAR 11 / 3R | 発走前ロック | strong_logistic_c010_v2 / S5_adaptive_allocator | ◎7 エコロアレス 34.6% / ○6 マブシサ 10.0% / ▲5 アズサ 8.8% / △3 フッカツノジャンボ 8.5% / ★11 リトルコリンズ 7.4% | ワイド 6-7 ¥2,200 / ワイド 5-7 ¥1,900 / ワイド 3-7 ¥1,900 / 馬連 6-7 ¥1,500 / 馬連 5-7 ¥1,300 / 馬連 3-7 ¥1,200。未投資 ¥0。上位が競るためワイド・馬連へ配分。 p1=0.346、上位差=0.246、エントロピー=0.883。 |
| 12-26 12:05 | JRA 09 / 5R | 未ロック | ― | ― | ― |
| 12-26 12:20 | JRA 06 / 5R | 未ロック | ― | ― | ― |
| 12-26 12:25 | NAR 11 / 4R | 未ロック | ― | ― | ― |
| 12-26 12:35 | JRA 09 / 6R | 未ロック | ― | ― | ― |
| 12-26 12:50 | JRA 06 / 6R | 未ロック | ― | ― | ― |
| 12-26 13:00 | NAR 11 / 5R | 未ロック | ― | ― | ― |
| 12-26 13:05 | JRA 09 / 7R | 未ロック | ― | ― | ― |
| 12-26 13:20 | JRA 06 / 7R | 未ロック | ― | ― | ― |
| 12-26 13:35 | JRA 09 / 8R | 未ロック | ― | ― | ― |
| 12-26 13:40 | NAR 11 / 6R | 未ロック | ― | ― | ― |
| 12-26 13:50 | JRA 06 / 8R | 未ロック | ― | ― | ― |
| 12-26 14:05 | JRA 09 / 9R | 未ロック | ― | ― | ― |
| 12-26 14:15 | NAR 11 / 7R | 未ロック | ― | ― | ― |
| 12-26 14:20 | JRA 06 / 9R | 未ロック | ― | ― | ― |
| 12-26 14:45 | JRA 09 / 10R | 未ロック | ― | ― | ― |
| 12-26 14:45 | NAR 32 / 1R | 未ロック | ― | ― | ― |
| 12-26 14:50 | NAR 11 / 8R | 未ロック | ― | ― | ― |
| 12-26 15:05 | NAR 31 / 1R | 未ロック | ― | ― | ― |
| 12-26 15:20 | JRA 09 / 11R | 未ロック | ― | ― | ― |
| 12-26 15:20 | NAR 32 / 2R | 未ロック | ― | ― | ― |
| 12-26 15:30 | NAR 11 / 9R | 未ロック | ― | ― | ― |
| 12-26 15:35 | NAR 31 / 2R | 未ロック | ― | ― | ― |
| 12-26 15:45 | JRA 06 / 11R | 未ロック | ― | ― | ― |
| 12-26 15:55 | NAR 32 / 3R | 未ロック | ― | ― | ― |
| 12-26 16:05 | JRA 09 / 12R | 未ロック | ― | ― | ― |
| 12-26 16:05 | NAR 11 / 10R | 未ロック | ― | ― | ― |
| 12-26 16:10 | NAR 31 / 3R | 未ロック | ― | ― | ― |
| 12-26 16:25 | JRA 06 / 12R | 未ロック | ― | ― | ― |
| 12-26 16:25 | NAR 32 / 4R | 未ロック | ― | ― | ― |
| 12-26 16:35 | NAR 11 / 11R | 未ロック | ― | ― | ― |
| 12-26 16:40 | NAR 31 / 4R | 未ロック | ― | ― | ― |
| 12-26 17:00 | NAR 32 / 5R | 未ロック | ― | ― | ― |
| 12-26 17:10 | NAR 11 / 12R | 未ロック | ― | ― | ― |
| 12-26 17:15 | NAR 31 / 5R | 未ロック | ― | ― | ― |
| 12-26 17:35 | NAR 32 / 6R | 未ロック | ― | ― | ― |
| 12-26 17:45 | NAR 31 / 6R | 未ロック | ― | ― | ― |
| 12-26 18:05 | NAR 32 / 7R | 未ロック | ― | ― | ― |
| 12-26 18:20 | NAR 31 / 7R | 未ロック | ― | ― | ― |
| 12-26 18:35 | NAR 32 / 8R | 未ロック | ― | ― | ― |
| 12-26 18:50 | NAR 31 / 8R | 未ロック | ― | ― | ― |
| 12-26 19:05 | NAR 32 / 9R | 未ロック | ― | ― | ― |
| 12-26 19:20 | NAR 31 / 9R | 未ロック | ― | ― | ― |
| 12-26 19:35 | NAR 32 / 10R | 未ロック | ― | ― | ― |
| 12-26 19:50 | NAR 31 / 10R | 未ロック | ― | ― | ― |
| 12-26 20:10 | NAR 32 / 11R | 未ロック | ― | ― | ― |
| 12-26 20:20 | NAR 31 / 11R | 未ロック | ― | ― | ― |
| 12-26 20:40 | NAR 32 / 12R | 未ロック | ― | ― | ― |
| 12-26 20:50 | NAR 31 / 12R | 未ロック | ― | ― | ― |
| 12-27 09:35 | JRA 09 / 1R | 未ロック | ― | ― | ― |
| 12-27 09:50 | JRA 06 / 1R | 未ロック | ― | ― | ― |
| 12-27 10:05 | JRA 09 / 2R | 未ロック | ― | ― | ― |
| 12-27 10:20 | JRA 06 / 2R | 未ロック | ― | ― | ― |
| 12-27 10:30 | NAR 11 / 1R | 未ロック | ― | ― | ― |
| 12-27 10:35 | JRA 09 / 3R | 未ロック | ― | ― | ― |
| 12-27 10:50 | JRA 06 / 3R | 未ロック | ― | ― | ― |
| 12-27 11:05 | JRA 09 / 4R | 未ロック | ― | ― | ― |
| 12-27 11:10 | NAR 11 / 2R | 未ロック | ― | ― | ― |
| 12-27 11:20 | JRA 06 / 4R | 未ロック | ― | ― | ― |
| 12-27 11:45 | NAR 11 / 3R | 未ロック | ― | ― | ― |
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
| 12-29 15:40 | NAR 20 / 9R | 未ロック | ― | ― | ― |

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
| NAR | baseline | S1_equal_5types | 413 | 0.0% | 61.3% | 34.1% | 4130000 | 8000 | 3028260 | -1093740 | -26.5%（版混在・区間なし） | 1107720 | 100.30 | -0.265 |
| NAR | baseline | S2_core_low_variance | 413 | 0.0% | 61.3% | 29.3% | 4130000 | 3000 | 3020050 | -1106950 | -26.8%（版混在・区間なし） | 1121050 | 81.12 | -0.331 |
| NAR | baseline | S3_quinella_wide_focus | 413 | 0.0% | 54.2% | 26.6% | 4130000 | 20700 | 3110650 | -998650 | -24.3%（版混在・区間なし） | 1020230 | 156.68 | -0.156 |
| NAR | baseline | S4_trio_leverage | 413 | 0.0% | 61.3% | 28.6% | 4130000 | 2000 | 3126100 | -1001900 | -24.3%（版混在・区間なし） | 1025500 | 103.07 | -0.236 |
| NAR | baseline | S5_adaptive_allocator | 413 | 0.0% | 56.7% | 29.1% | 4130000 | 15900 | 3262180 | -851920 | -20.7%（版混在・区間なし） | 882070 | 170.58 | -0.122 |
| NAR | shadow | S1_equal_5types | 782 | 0.0% | 58.2% | 35.3% | 7820000 | 119000 | 5750540 | -1950460 | -25.3%（版混在・区間なし） | 2120900 | 141.65 | -0.179 |
| NAR | shadow | S2_core_low_variance | 782 | 0.0% | 58.2% | 29.3% | 7820000 | 114500 | 5952600 | -1752900 | -22.7%（版混在・区間なし） | 1932150 | 116.87 | -0.195 |
| NAR | shadow | S3_quinella_wide_focus | 782 | 0.0% | 47.2% | 26.7% | 7820000 | 130900 | 5771780 | -1917320 | -24.9%（版混在・区間なし） | 2156510 | 217.70 | -0.114 |
| NAR | shadow | S4_trio_leverage | 782 | 0.0% | 58.2% | 30.0% | 7820000 | 113000 | 6090840 | -1616160 | -21.0%（版混在・区間なし） | 2025500 | 146.19 | -0.143 |
| NAR | shadow | S5_adaptive_allocator | 782 | 0.0% | 48.2% | 23.5% | 7820000 | 124200 | 5770390 | -1925410 | -25.0%（版混在・区間なし） | 2273440 | 169.27 | -0.146 |
| TOTAL | baseline | S1_equal_5types | 413 | 0.0% | 61.3% | 34.1% | 4130000 | 8000 | 3028260 | -1093740 | -26.5%（版混在・区間なし） | 1107720 | 100.30 | -0.265 |
| TOTAL | baseline | S2_core_low_variance | 413 | 0.0% | 61.3% | 29.3% | 4130000 | 3000 | 3020050 | -1106950 | -26.8%（版混在・区間なし） | 1121050 | 81.12 | -0.331 |
| TOTAL | baseline | S3_quinella_wide_focus | 413 | 0.0% | 54.2% | 26.6% | 4130000 | 20700 | 3110650 | -998650 | -24.3%（版混在・区間なし） | 1020230 | 156.68 | -0.156 |
| TOTAL | baseline | S4_trio_leverage | 413 | 0.0% | 61.3% | 28.6% | 4130000 | 2000 | 3126100 | -1001900 | -24.3%（版混在・区間なし） | 1025500 | 103.07 | -0.236 |
| TOTAL | baseline | S5_adaptive_allocator | 413 | 0.0% | 56.7% | 29.1% | 4130000 | 15900 | 3262180 | -851920 | -20.7%（版混在・区間なし） | 882070 | 170.58 | -0.122 |
| TOTAL | shadow | S1_equal_5types | 818 | 0.0% | 57.5% | 34.2% | 8180000 | 119000 | 6074270 | -1986730 | -24.6%（版混在・区間なし） | 2178000 | 144.37 | -0.171 |
| TOTAL | shadow | S2_core_low_variance | 818 | 0.0% | 57.5% | 28.4% | 8180000 | 114500 | 6296400 | -1769100 | -21.9%（版混在・区間なし） | 1932150 | 118.41 | -0.185 |
| TOTAL | shadow | S3_quinella_wide_focus | 818 | 0.0% | 46.6% | 25.8% | 8180000 | 130900 | 6286440 | -1762660 | -21.9%（版混在・区間なし） | 2166270 | 230.08 | -0.095 |
| TOTAL | shadow | S4_trio_leverage | 818 | 0.0% | 56.4% | 29.0% | 8180000 | 113000 | 6147040 | -1919960 | -23.8%（版混在・区間なし） | 2129660 | 143.70 | -0.165 |
| TOTAL | shadow | S5_adaptive_allocator | 818 | 0.0% | 47.6% | 22.7% | 8180000 | 124200 | 6167130 | -1888670 | -23.4%（版混在・区間なし） | 2293510 | 175.18 | -0.132 |
| JRA | shadow | S6_equalized_win | 23 | 0.0% | 52.2% | 17.4% | 230000 | 0 | 238650 | 8650 | 3.8%（標本不足） | 70240 | 176.74 | 0.021 |
| NAR | baseline | S6_equalized_win | 373 | 0.0% | 81.8% | 59.5% | 3730000 | 2900 | 2698670 | -1028430 | -27.6%（-32.6%〜-22.3%） | 1032710 | 50.76 | -0.544 |
| NAR | shadow | S6_equalized_win | 689 | 0.0% | 77.6% | 52.2% | 6890000 | 60300 | 5252740 | -1576960 | -23.1%（版混在・区間なし） | 1684340 | 75.50 | -0.307 |
| TOTAL | baseline | S6_equalized_win | 373 | 0.0% | 81.8% | 59.5% | 3730000 | 2900 | 2698670 | -1028430 | -27.6%（-32.6%〜-22.3%） | 1032710 | 50.76 | -0.544 |
| TOTAL | shadow | S6_equalized_win | 712 | 0.0% | 76.8% | 51.1% | 7120000 | 60300 | 5491390 | -1568310 | -22.2%（版混在・区間なし） | 1684340 | 80.69 | -0.276 |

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
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v2 | S2_core_low_variance | 413 | 0.0% | 61.3% | 29.3% | 4130000 | 3000 | 3020050 | -1106950 | -26.8%（-33.4%〜-20.4%） | 1121050 | 81.12 | -0.331 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v2 | S3_quinella_wide_focus | 413 | 0.0% | 54.2% | 26.6% | 4130000 | 20700 | 3110650 | -998650 | -24.3%（-37.7%〜-7.8%） | 1020230 | 156.68 | -0.156 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v2 | S4_trio_leverage | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v2 | S5_adaptive_allocator | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v3 | S1_equal_5types | 413 | 0.0% | 61.3% | 34.1% | 4130000 | 8000 | 3028260 | -1093740 | -26.5%（-35.5%〜-16.4%） | 1107720 | 100.30 | -0.265 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v3 | S2_core_low_variance | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v3 | S3_quinella_wide_focus | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v3 | S4_trio_leverage | 413 | 0.0% | 61.3% | 28.6% | 4130000 | 2000 | 3126100 | -1001900 | -24.3%（-32.7%〜-15.7%） | 1025500 | 103.07 | -0.236 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v3 | S5_adaptive_allocator | 413 | 0.0% | 56.7% | 29.1% | 4130000 | 15900 | 3262180 | -851920 | -20.7%（-39.1%〜-1.5%） | 882070 | 170.58 | -0.122 |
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
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v2 | S2_core_low_variance | 413 | 0.0% | 56.7% | 29.1% | 4130000 | 3000 | 3292500 | -834500 | -20.2%（-34.9%〜-6.5%） | 956950 | 134.32 | -0.150 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v2 | S3_quinella_wide_focus | 413 | 0.0% | 43.8% | 25.9% | 4130000 | 14700 | 3369300 | -746000 | -18.1%（-47.0%〜13.8%） | 912360 | 279.09 | -0.064 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v2 | S4_trio_leverage | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v2 | S5_adaptive_allocator | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v3 | S1_equal_5types | 413 | 0.0% | 56.7% | 35.6% | 4130000 | 6200 | 3284000 | -839800 | -20.4%（-39.3%〜-1.1%） | 992580 | 174.32 | -0.116 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v3 | S2_core_low_variance | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v3 | S3_quinella_wide_focus | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v3 | S4_trio_leverage | 413 | 0.0% | 56.7% | 31.0% | 4130000 | 2000 | 3330000 | -798000 | -19.3%（-37.0%〜-0.6%） | 1007700 | 158.61 | -0.121 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v3 | S5_adaptive_allocator | 413 | 0.0% | 46.0% | 22.5% | 4130000 | 9300 | 3422070 | -698630 | -17.0%（-40.7%〜6.0%） | 1012010 | 209.55 | -0.077 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v2 | S1_equal_5types | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v2 | S2_core_low_variance | 413 | 0.0% | 61.3% | 29.3% | 4130000 | 3000 | 3020050 | -1106950 | -26.8%（-33.4%〜-20.4%） | 1121050 | 81.12 | -0.331 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v2 | S3_quinella_wide_focus | 413 | 0.0% | 54.2% | 26.6% | 4130000 | 20700 | 3110650 | -998650 | -24.3%（-37.7%〜-7.8%） | 1020230 | 156.68 | -0.156 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v2 | S4_trio_leverage | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v2 | S5_adaptive_allocator | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v3 | S1_equal_5types | 413 | 0.0% | 61.3% | 34.1% | 4130000 | 8000 | 3028260 | -1093740 | -26.5%（-35.5%〜-16.4%） | 1107720 | 100.30 | -0.265 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v3 | S2_core_low_variance | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v3 | S3_quinella_wide_focus | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v3 | S4_trio_leverage | 413 | 0.0% | 61.3% | 28.6% | 4130000 | 2000 | 3126100 | -1001900 | -24.3%（-32.7%〜-15.7%） | 1025500 | 103.07 | -0.236 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v3 | S5_adaptive_allocator | 413 | 0.0% | 56.7% | 29.1% | 4130000 | 15900 | 3262180 | -851920 | -20.7%（-39.1%〜-1.5%） | 882070 | 170.58 | -0.122 |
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
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v2 | S2_core_low_variance | 413 | 0.0% | 56.7% | 29.1% | 4130000 | 3000 | 3292500 | -834500 | -20.2%（-34.9%〜-6.5%） | 956950 | 134.32 | -0.150 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v2 | S3_quinella_wide_focus | 413 | 0.0% | 43.8% | 25.9% | 4130000 | 14700 | 3369300 | -746000 | -18.1%（-47.0%〜13.8%） | 912360 | 279.09 | -0.064 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v2 | S4_trio_leverage | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v2 | S5_adaptive_allocator | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v3 | S1_equal_5types | 413 | 0.0% | 56.7% | 35.6% | 4130000 | 6200 | 3284000 | -839800 | -20.4%（-39.3%〜-1.1%） | 992580 | 174.32 | -0.116 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v3 | S2_core_low_variance | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v3 | S3_quinella_wide_focus | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v3 | S4_trio_leverage | 413 | 0.0% | 56.7% | 31.0% | 4130000 | 2000 | 3330000 | -798000 | -19.3%（-37.0%〜-0.6%） | 1007700 | 158.61 | -0.121 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v3 | S5_adaptive_allocator | 413 | 0.0% | 46.0% | 22.5% | 4130000 | 9300 | 3422070 | -698630 | -17.0%（-40.7%〜6.0%） | 1012010 | 209.55 | -0.077 |
| JRA | shadow | race_relative_calibrated_v4 | win_odds_equalized_v1 | S6_equalized_win | 23 | 0.0% | 52.2% | 17.4% | 230000 | 0 | 238650 | 8650 | 3.8%（標本不足） | 70240 | 176.74 | 0.021 |
| NAR | baseline | race_relative_calibrated_v4 | win_odds_equalized_v1 | S6_equalized_win | 373 | 0.0% | 81.8% | 59.5% | 3730000 | 2900 | 2698670 | -1028430 | -27.6%（-32.6%〜-22.3%） | 1032710 | 50.76 | -0.544 |
| NAR | shadow | race_relative_calibrated_v4 | win_odds_equalized_v1 | S6_equalized_win | 316 | 0.0% | 82.3% | 59.5% | 3160000 | 55200 | 2478050 | -626750 | -20.2%（-29.4%〜-9.6%） | 722020 | 84.72 | -0.240 |
| NAR | shadow | strong_logistic_c010_v2 | win_odds_equalized_v1 | S6_equalized_win | 373 | 0.0% | 73.7% | 46.1% | 3730000 | 5100 | 2774690 | -950210 | -25.5%（-31.7%〜-18.9%） | 987660 | 66.86 | -0.382 |
| TOTAL | baseline | race_relative_calibrated_v4 | win_odds_equalized_v1 | S6_equalized_win | 373 | 0.0% | 81.8% | 59.5% | 3730000 | 2900 | 2698670 | -1028430 | -27.6%（-32.6%〜-22.3%） | 1032710 | 50.76 | -0.544 |
| TOTAL | shadow | race_relative_calibrated_v4 | win_odds_equalized_v1 | S6_equalized_win | 339 | 0.0% | 80.2% | 56.6% | 3390000 | 55200 | 2716700 | -618100 | -18.5%（-28.0%〜-8.0%） | 722020 | 93.72 | -0.199 |
| TOTAL | shadow | strong_logistic_c010_v2 | win_odds_equalized_v1 | S6_equalized_win | 373 | 0.0% | 73.7% | 46.1% | 3730000 | 5100 | 2774690 | -950210 | -25.5%（-31.7%〜-18.9%） | 987660 | 66.86 | -0.382 |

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
| NAR | baseline | race_relative_calibrated_v4 | 複勝 | 413 | 251 | 60.8% | 41300 | 0 | 32170 | -9130 | -22.1% | 9190 |
| NAR | baseline | race_relative_calibrated_v4 | 馬連 | 413 | 148 | 35.8% | 123900 | 800 | 97950 | -25150 | -20.4% | 28110 |
| NAR | baseline | race_relative_calibrated_v4 | 三連複 | 413 | 96 | 23.2% | 123900 | 1200 | 75640 | -47060 | -38.4% | 56450 |
| NAR | baseline | race_relative_calibrated_v4 | ワイド | 413 | 195 | 47.2% | 82600 | 200 | 58850 | -23550 | -28.6% | 24070 |
| NAR | baseline | race_relative_calibrated_v4 | 単勝 | 413 | 119 | 28.8% | 41300 | 0 | 26440 | -14860 | -36.0% | 16000 |
| NAR | shadow | race_relative_calibrated_v4 | 複勝 | 369 | 213 | 59.5% | 36900 | 1100 | 29180 | -6620 | -18.5% | 7560 |
| NAR | shadow | race_relative_calibrated_v4 | 馬連 | 369 | 101 | 28.2% | 110700 | 3500 | 59990 | -47210 | -44.0% | 50860 |
| NAR | shadow | race_relative_calibrated_v4 | 三連複 | 369 | 65 | 18.2% | 110700 | 3800 | 61390 | -45510 | -42.6% | 45510 |
| NAR | shadow | race_relative_calibrated_v4 | ワイド | 369 | 146 | 40.8% | 73800 | 2300 | 52300 | -19200 | -26.9% | 22510 |
| NAR | shadow | race_relative_calibrated_v4 | 単勝 | 369 | 108 | 30.2% | 36900 | 1100 | 20830 | -14970 | -41.8% | 15140 |
| NAR | shadow | strong_logistic_c010_v2 | 複勝 | 413 | 231 | 55.9% | 41300 | 0 | 34970 | -6330 | -15.3% | 6360 |
| NAR | shadow | strong_logistic_c010_v2 | 馬連 | 413 | 100 | 24.2% | 123900 | 500 | 101990 | -21410 | -17.4% | 28930 |
| NAR | shadow | strong_logistic_c010_v2 | 三連複 | 413 | 58 | 14.0% | 123900 | 1000 | 78530 | -44370 | -36.1% | 48010 |
| NAR | shadow | strong_logistic_c010_v2 | ワイド | 413 | 149 | 36.1% | 82600 | 200 | 67320 | -15080 | -18.3% | 23030 |
| NAR | shadow | strong_logistic_c010_v2 | 単勝 | 413 | 87 | 21.1% | 41300 | 0 | 26710 | -14590 | -35.3% | 15630 |
| TOTAL | baseline | race_relative_calibrated_v4 | 複勝 | 413 | 251 | 60.8% | 41300 | 0 | 32170 | -9130 | -22.1% | 9190 |
| TOTAL | baseline | race_relative_calibrated_v4 | 馬連 | 413 | 148 | 35.8% | 123900 | 800 | 97950 | -25150 | -20.4% | 28110 |
| TOTAL | baseline | race_relative_calibrated_v4 | 三連複 | 413 | 96 | 23.2% | 123900 | 1200 | 75640 | -47060 | -38.4% | 56450 |
| TOTAL | baseline | race_relative_calibrated_v4 | ワイド | 413 | 195 | 47.2% | 82600 | 200 | 58850 | -23550 | -28.6% | 24070 |
| TOTAL | baseline | race_relative_calibrated_v4 | 単勝 | 413 | 119 | 28.8% | 41300 | 0 | 26440 | -14860 | -36.0% | 16000 |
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
| TOTAL | shadow | strong_logistic_c010_v2 | 複勝 | 413 | 231 | 55.9% | 41300 | 0 | 34970 | -6330 | -15.3% | 6360 |
| TOTAL | shadow | strong_logistic_c010_v2 | 馬連 | 413 | 100 | 24.2% | 123900 | 500 | 101990 | -21410 | -17.4% | 28930 |
| TOTAL | shadow | strong_logistic_c010_v2 | 三連複 | 413 | 58 | 14.0% | 123900 | 1000 | 78530 | -44370 | -36.1% | 48010 |
| TOTAL | shadow | strong_logistic_c010_v2 | ワイド | 413 | 149 | 36.1% | 82600 | 200 | 67320 | -15080 | -18.3% | 23030 |
| TOTAL | shadow | strong_logistic_c010_v2 | 単勝 | 413 | 87 | 21.1% | 41300 | 0 | 26710 | -14590 | -35.3% | 15630 |

## 直近の精算（20レースまで）

| 発走 | レース | モデル | 戦略 | 印 | 確定上位 | 的中券種 | 投資 | 返還 | 払戻 | 純損益 |
|---|---|---|---|---|---|---|---|---|---|---|
| 12-25 20:50 | NAR nar-20261225-20-11 | race_relative_calibrated_v4 | S1_equal_5types | ◎8 タイセツレーヴ 19.9% / ○14 トクシーティグレ 11.8% / ▲15 アズライトアスール 11.0% / △1 イフウドウドウ 8.4% / ★10 ウータンビート 7.9% | 1着:6番／2着:16番／3着:8番 | 複勝 | 10000 | 0 | 3300 | -6700 |
| 12-25 20:50 | NAR nar-20261225-20-11 | race_relative_calibrated_v4 | S2_core_low_variance | ◎8 タイセツレーヴ 19.9% / ○14 トクシーティグレ 11.8% / ▲15 アズライトアスール 11.0% / △1 イフウドウドウ 8.4% / ★10 ウータンビート 7.9% | 1着:6番／2着:16番／3着:8番 | 複勝 | 10000 | 0 | 5500 | -4500 |
| 12-25 20:50 | NAR nar-20261225-20-11 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎8 タイセツレーヴ 19.9% / ○14 トクシーティグレ 11.8% / ▲15 アズライトアスール 11.0% / △1 イフウドウドウ 8.4% / ★10 ウータンビート 7.9% | 1着:6番／2着:16番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 20:50 | NAR nar-20261225-20-11 | race_relative_calibrated_v4 | S4_trio_leverage | ◎8 タイセツレーヴ 19.9% / ○14 トクシーティグレ 11.8% / ▲15 アズライトアスール 11.0% / △1 イフウドウドウ 8.4% / ★10 ウータンビート 7.9% | 1着:6番／2着:16番／3着:8番 | 複勝 | 10000 | 0 | 4400 | -5600 |
| 12-25 20:50 | NAR nar-20261225-20-11 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎8 タイセツレーヴ 19.9% / ○14 トクシーティグレ 11.8% / ▲15 アズライトアスール 11.0% / △1 イフウドウドウ 8.4% / ★10 ウータンビート 7.9% | 1着:6番／2着:16番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 20:50 | NAR nar-20261225-20-11 | race_relative_calibrated_v4 | S6_equalized_win | ◎8 タイセツレーヴ 19.9% / ○14 トクシーティグレ 11.8% / ▲15 アズライトアスール 11.0% / △1 イフウドウドウ 8.4% / ★10 ウータンビート 7.9% | 1着:6番／2着:16番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 20:50 | NAR nar-20261225-20-11 | strong_logistic_c010_v2 | S1_equal_5types | ◎8 タイセツレーヴ 14.3% / ○11 グレン 8.7% / ▲7 ユニゾン 8.2% / △14 トクシーティグレ 8.1% / ★12 キャップ 7.6% | 1着:6番／2着:16番／3着:8番 | 複勝 | 10000 | 0 | 3300 | -6700 |
| 12-25 20:50 | NAR nar-20261225-20-11 | strong_logistic_c010_v2 | S2_core_low_variance | ◎8 タイセツレーヴ 14.3% / ○11 グレン 8.7% / ▲7 ユニゾン 8.2% / △14 トクシーティグレ 8.1% / ★12 キャップ 7.6% | 1着:6番／2着:16番／3着:8番 | 複勝 | 10000 | 0 | 5500 | -4500 |
| 12-25 20:50 | NAR nar-20261225-20-11 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎8 タイセツレーヴ 14.3% / ○11 グレン 8.7% / ▲7 ユニゾン 8.2% / △14 トクシーティグレ 8.1% / ★12 キャップ 7.6% | 1着:6番／2着:16番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 20:50 | NAR nar-20261225-20-11 | strong_logistic_c010_v2 | S4_trio_leverage | ◎8 タイセツレーヴ 14.3% / ○11 グレン 8.7% / ▲7 ユニゾン 8.2% / △14 トクシーティグレ 8.1% / ★12 キャップ 7.6% | 1着:6番／2着:16番／3着:8番 | 複勝 | 10000 | 0 | 4400 | -5600 |
| 12-25 20:50 | NAR nar-20261225-20-11 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎8 タイセツレーヴ 14.3% / ○11 グレン 8.7% / ▲7 ユニゾン 8.2% / △14 トクシーティグレ 8.1% / ★12 キャップ 7.6% | 1着:6番／2着:16番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 20:50 | NAR nar-20261225-20-11 | strong_logistic_c010_v2 | S6_equalized_win | ◎8 タイセツレーヴ 14.3% / ○11 グレン 8.7% / ▲7 ユニゾン 8.2% / △14 トクシーティグレ 8.1% / ★12 キャップ 7.6% | 1着:6番／2着:16番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 20:10 | NAR nar-20261225-20-10 | race_relative_calibrated_v4 | S1_equal_5types | ◎10 ナンパセン 22.3% / ○9 アドマイヤエイジア 19.2% / ▲7 サンディエゴ 11.5% / △12 アスコットミヤギ 10.3% / ★11 セイエイ 9.7% | 1着:12番／2着:10番／3着:11番 | 複勝／馬連 | 10000 | 0 | 8400 | -1600 |
| 12-25 20:10 | NAR nar-20261225-20-10 | race_relative_calibrated_v4 | S2_core_low_variance | ◎10 ナンパセン 22.3% / ○9 アドマイヤエイジア 19.2% / ▲7 サンディエゴ 11.5% / △12 アスコットミヤギ 10.3% / ★11 セイエイ 9.7% | 1着:12番／2着:10番／3着:11番 | 複勝 | 10000 | 0 | 6000 | -4000 |
| 12-25 20:10 | NAR nar-20261225-20-10 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎10 ナンパセン 22.3% / ○9 アドマイヤエイジア 19.2% / ▲7 サンディエゴ 11.5% / △12 アスコットミヤギ 10.3% / ★11 セイエイ 9.7% | 1着:12番／2着:10番／3着:11番 | 馬連／ワイド | 10000 | 0 | 13120 | 3120 |
| 12-25 20:10 | NAR nar-20261225-20-10 | race_relative_calibrated_v4 | S4_trio_leverage | ◎10 ナンパセン 22.3% / ○9 アドマイヤエイジア 19.2% / ▲7 サンディエゴ 11.5% / △12 アスコットミヤギ 10.3% / ★11 セイエイ 9.7% | 1着:12番／2着:10番／3着:11番 | 複勝 | 10000 | 0 | 4800 | -5200 |
| 12-25 20:10 | NAR nar-20261225-20-10 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎10 ナンパセン 22.3% / ○9 アドマイヤエイジア 19.2% / ▲7 サンディエゴ 11.5% / △12 アスコットミヤギ 10.3% / ★11 セイエイ 9.7% | 1着:12番／2着:10番／3着:11番 | ワイド／馬連 | 10000 | 0 | 13120 | 3120 |
| 12-25 20:10 | NAR nar-20261225-20-10 | strong_logistic_c010_v2 | S1_equal_5types | ◎10 ナンパセン 12.4% / ○11 セイエイ 12.2% / ▲9 アドマイヤエイジア 10.7% / △6 スパルタレオニダス 9.3% / ★13 マイネルボンバー 7.9% | 1着:12番／2着:10番／3着:11番 | 複勝／ワイド | 10000 | 0 | 10800 | 800 |
| 12-25 20:10 | NAR nar-20261225-20-10 | strong_logistic_c010_v2 | S2_core_low_variance | ◎10 ナンパセン 12.4% / ○11 セイエイ 12.2% / ▲9 アドマイヤエイジア 10.7% / △6 スパルタレオニダス 9.3% / ★13 マイネルボンバー 7.9% | 1着:12番／2着:10番／3着:11番 | 複勝／ワイド | 10000 | 0 | 13200 | 3200 |
| 12-25 20:10 | NAR nar-20261225-20-10 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎10 ナンパセン 12.4% / ○11 セイエイ 12.2% / ▲9 アドマイヤエイジア 10.7% / △6 スパルタレオニダス 9.3% / ★13 マイネルボンバー 7.9% | 1着:12番／2着:10番／3着:11番 | ワイド | 10000 | 0 | 11040 | 1040 |
| 12-25 20:10 | NAR nar-20261225-20-10 | strong_logistic_c010_v2 | S4_trio_leverage | ◎10 ナンパセン 12.4% / ○11 セイエイ 12.2% / ▲9 アドマイヤエイジア 10.7% / △6 スパルタレオニダス 9.3% / ★13 マイネルボンバー 7.9% | 1着:12番／2着:10番／3着:11番 | 複勝／ワイド | 10000 | 0 | 19200 | 9200 |
| 12-25 20:10 | NAR nar-20261225-20-10 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎10 ナンパセン 12.4% / ○11 セイエイ 12.2% / ▲9 アドマイヤエイジア 10.7% / △6 スパルタレオニダス 9.3% / ★13 マイネルボンバー 7.9% | 1着:12番／2着:10番／3着:11番 | 複勝／ワイド | 10000 | 0 | 14880 | 4880 |
| 12-25 19:35 | NAR nar-20261225-20-09 | race_relative_calibrated_v4 | S1_equal_5types | ◎13 エベリンテソーロ 20.5% / ○15 ジュネスヒマリ 9.5% / ▲10 ビーンスモークモカ 9.5% / △5 アシセバイラ 9.4% / ★2 ペコリ 9.2% | 1着:9番／2着:8番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 19:35 | NAR nar-20261225-20-09 | race_relative_calibrated_v4 | S2_core_low_variance | ◎13 エベリンテソーロ 20.5% / ○15 ジュネスヒマリ 9.5% / ▲10 ビーンスモークモカ 9.5% / △5 アシセバイラ 9.4% / ★2 ペコリ 9.2% | 1着:9番／2着:8番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 19:35 | NAR nar-20261225-20-09 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎13 エベリンテソーロ 20.5% / ○15 ジュネスヒマリ 9.5% / ▲10 ビーンスモークモカ 9.5% / △5 アシセバイラ 9.4% / ★2 ペコリ 9.2% | 1着:9番／2着:8番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 19:35 | NAR nar-20261225-20-09 | race_relative_calibrated_v4 | S4_trio_leverage | ◎13 エベリンテソーロ 20.5% / ○15 ジュネスヒマリ 9.5% / ▲10 ビーンスモークモカ 9.5% / △5 アシセバイラ 9.4% / ★2 ペコリ 9.2% | 1着:9番／2着:8番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 19:35 | NAR nar-20261225-20-09 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎13 エベリンテソーロ 20.5% / ○15 ジュネスヒマリ 9.5% / ▲10 ビーンスモークモカ 9.5% / △5 アシセバイラ 9.4% / ★2 ペコリ 9.2% | 1着:9番／2着:8番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 19:35 | NAR nar-20261225-20-09 | strong_logistic_c010_v2 | S1_equal_5types | ◎3 ジャイヴトーク 18.4% / ○13 エベリンテソーロ 10.7% / ▲15 ジュネスヒマリ 9.4% / △2 ペコリ 8.5% / ★7 グラスコメット 8.0% | 1着:9番／2着:8番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 19:35 | NAR nar-20261225-20-09 | strong_logistic_c010_v2 | S2_core_low_variance | ◎3 ジャイヴトーク 18.4% / ○13 エベリンテソーロ 10.7% / ▲15 ジュネスヒマリ 9.4% / △2 ペコリ 8.5% / ★7 グラスコメット 8.0% | 1着:9番／2着:8番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 19:35 | NAR nar-20261225-20-09 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎3 ジャイヴトーク 18.4% / ○13 エベリンテソーロ 10.7% / ▲15 ジュネスヒマリ 9.4% / △2 ペコリ 8.5% / ★7 グラスコメット 8.0% | 1着:9番／2着:8番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 19:35 | NAR nar-20261225-20-09 | strong_logistic_c010_v2 | S4_trio_leverage | ◎3 ジャイヴトーク 18.4% / ○13 エベリンテソーロ 10.7% / ▲15 ジュネスヒマリ 9.4% / △2 ペコリ 8.5% / ★7 グラスコメット 8.0% | 1着:9番／2着:8番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 19:35 | NAR nar-20261225-20-09 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎3 ジャイヴトーク 18.4% / ○13 エベリンテソーロ 10.7% / ▲15 ジュネスヒマリ 9.4% / △2 ペコリ 8.5% / ★7 グラスコメット 8.0% | 1着:9番／2着:8番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 19:00 | NAR nar-20261225-20-08 | race_relative_calibrated_v4 | S1_equal_5types | ◎5 ムーンシェイド 25.6% / ○7 スチョウプリンセス 16.0% / ▲12 ポリループ 12.4% / △3 オレンジリバー 8.3% / ★8 テンエックス 8.2% | 1着:5番／2着:7番／3着:8番 | 単勝／複勝／馬連／ワイド | 10000 | 600 | 18880 | 9480 |
| 12-25 19:00 | NAR nar-20261225-20-08 | race_relative_calibrated_v4 | S2_core_low_variance | ◎5 ムーンシェイド 25.6% / ○7 スチョウプリンセス 16.0% / ▲12 ポリループ 12.4% / △3 オレンジリバー 8.3% / ★8 テンエックス 8.2% | 1着:5番／2着:7番／3着:8番 | 複勝／単勝／ワイド | 10000 | 0 | 19450 | 9450 |
| 12-25 19:00 | NAR nar-20261225-20-08 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎5 ムーンシェイド 25.6% / ○7 スチョウプリンセス 16.0% / ▲12 ポリループ 12.4% / △3 オレンジリバー 8.3% / ★8 テンエックス 8.2% | 1着:5番／2着:7番／3着:8番 | 馬連／ワイド | 10000 | 2300 | 9640 | 1940 |
| 12-25 19:00 | NAR nar-20261225-20-08 | race_relative_calibrated_v4 | S4_trio_leverage | ◎5 ムーンシェイド 25.6% / ○7 スチョウプリンセス 16.0% / ▲12 ポリループ 12.4% / △3 オレンジリバー 8.3% / ★8 テンエックス 8.2% | 1着:5番／2着:7番／3着:8番 | 単勝／複勝／ワイド | 10000 | 0 | 20700 | 10700 |
| 12-25 19:00 | NAR nar-20261225-20-08 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎5 ムーンシェイド 25.6% / ○7 スチョウプリンセス 16.0% / ▲12 ポリループ 12.4% / △3 オレンジリバー 8.3% / ★8 テンエックス 8.2% | 1着:5番／2着:7番／3着:8番 | ワイド／馬連 | 10000 | 2300 | 9640 | 1940 |
| 12-25 19:00 | NAR nar-20261225-20-08 | race_relative_calibrated_v4 | S6_equalized_win | ◎5 ムーンシェイド 25.6% / ○7 スチョウプリンセス 16.0% / ▲12 ポリループ 12.4% / △3 オレンジリバー 8.3% / ★8 テンエックス 8.2% | 1着:5番／2着:7番／3着:8番 | 単勝 | 10000 | 400 | 13520 | 3920 |
| 12-25 19:00 | NAR nar-20261225-20-08 | strong_logistic_c010_v2 | S1_equal_5types | ◎12 ポリループ 14.7% / ○2 キミオウ 14.1% / ▲11 ラスカルアポロ 12.3% / △5 ムーンシェイド 12.2% / ★4 ナックリーガル 10.1% | 1着:5番／2着:7番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 19:00 | NAR nar-20261225-20-08 | strong_logistic_c010_v2 | S2_core_low_variance | ◎12 ポリループ 14.7% / ○2 キミオウ 14.1% / ▲11 ラスカルアポロ 12.3% / △5 ムーンシェイド 12.2% / ★4 ナックリーガル 10.1% | 1着:5番／2着:7番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 19:00 | NAR nar-20261225-20-08 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎12 ポリループ 14.7% / ○2 キミオウ 14.1% / ▲11 ラスカルアポロ 12.3% / △5 ムーンシェイド 12.2% / ★4 ナックリーガル 10.1% | 1着:5番／2着:7番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 19:00 | NAR nar-20261225-20-08 | strong_logistic_c010_v2 | S4_trio_leverage | ◎12 ポリループ 14.7% / ○2 キミオウ 14.1% / ▲11 ラスカルアポロ 12.3% / △5 ムーンシェイド 12.2% / ★4 ナックリーガル 10.1% | 1着:5番／2着:7番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 19:00 | NAR nar-20261225-20-08 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎12 ポリループ 14.7% / ○2 キミオウ 14.1% / ▲11 ラスカルアポロ 12.3% / △5 ムーンシェイド 12.2% / ★4 ナックリーガル 10.1% | 1着:5番／2着:7番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 19:00 | NAR nar-20261225-20-08 | strong_logistic_c010_v2 | S6_equalized_win | ◎12 ポリループ 14.7% / ○2 キミオウ 14.1% / ▲11 ラスカルアポロ 12.3% / △5 ムーンシェイド 12.2% / ★4 ナックリーガル 10.1% | 1着:5番／2着:7番／3着:8番 | 単勝 | 10000 | 0 | 24960 | 14960 |
| 12-25 18:50 | NAR nar-20261225-24-12 | race_relative_calibrated_v4 | S1_equal_5types | ◎10 ブリリアントギフト 15.5% / ○1 サンマイル 13.3% / ▲7 トータルダイヤ 12.5% / △8 ゼーブルージュ 10.6% / ★5 セレスト 10.0% | 1着:9番／2着:7番／3着:11番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 18:50 | NAR nar-20261225-24-12 | race_relative_calibrated_v4 | S2_core_low_variance | ◎10 ブリリアントギフト 15.5% / ○1 サンマイル 13.3% / ▲7 トータルダイヤ 12.5% / △8 ゼーブルージュ 10.6% / ★5 セレスト 10.0% | 1着:9番／2着:7番／3着:11番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 18:50 | NAR nar-20261225-24-12 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎10 ブリリアントギフト 15.5% / ○1 サンマイル 13.3% / ▲7 トータルダイヤ 12.5% / △8 ゼーブルージュ 10.6% / ★5 セレスト 10.0% | 1着:9番／2着:7番／3着:11番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 18:50 | NAR nar-20261225-24-12 | race_relative_calibrated_v4 | S4_trio_leverage | ◎10 ブリリアントギフト 15.5% / ○1 サンマイル 13.3% / ▲7 トータルダイヤ 12.5% / △8 ゼーブルージュ 10.6% / ★5 セレスト 10.0% | 1着:9番／2着:7番／3着:11番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 18:50 | NAR nar-20261225-24-12 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎10 ブリリアントギフト 15.5% / ○1 サンマイル 13.3% / ▲7 トータルダイヤ 12.5% / △8 ゼーブルージュ 10.6% / ★5 セレスト 10.0% | 1着:9番／2着:7番／3着:11番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 18:50 | NAR nar-20261225-24-12 | race_relative_calibrated_v4 | S6_equalized_win | ◎10 ブリリアントギフト 15.5% / ○1 サンマイル 13.3% / ▲7 トータルダイヤ 12.5% / △8 ゼーブルージュ 10.6% / ★5 セレスト 10.0% | 1着:9番／2着:7番／3着:11番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 18:50 | NAR nar-20261225-24-12 | strong_logistic_c010_v2 | S1_equal_5types | ◎12 ミツカネスコーピオ 16.4% / ○10 ブリリアントギフト 12.8% / ▲8 ゼーブルージュ 12.3% / △3 アイタロオ 9.1% / ★9 ショウナンラフィネ 8.0% | 1着:9番／2着:7番／3着:11番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 18:50 | NAR nar-20261225-24-12 | strong_logistic_c010_v2 | S2_core_low_variance | ◎12 ミツカネスコーピオ 16.4% / ○10 ブリリアントギフト 12.8% / ▲8 ゼーブルージュ 12.3% / △3 アイタロオ 9.1% / ★9 ショウナンラフィネ 8.0% | 1着:9番／2着:7番／3着:11番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 18:50 | NAR nar-20261225-24-12 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎12 ミツカネスコーピオ 16.4% / ○10 ブリリアントギフト 12.8% / ▲8 ゼーブルージュ 12.3% / △3 アイタロオ 9.1% / ★9 ショウナンラフィネ 8.0% | 1着:9番／2着:7番／3着:11番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 18:50 | NAR nar-20261225-24-12 | strong_logistic_c010_v2 | S4_trio_leverage | ◎12 ミツカネスコーピオ 16.4% / ○10 ブリリアントギフト 12.8% / ▲8 ゼーブルージュ 12.3% / △3 アイタロオ 9.1% / ★9 ショウナンラフィネ 8.0% | 1着:9番／2着:7番／3着:11番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 18:50 | NAR nar-20261225-24-12 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎12 ミツカネスコーピオ 16.4% / ○10 ブリリアントギフト 12.8% / ▲8 ゼーブルージュ 12.3% / △3 アイタロオ 9.1% / ★9 ショウナンラフィネ 8.0% | 1着:9番／2着:7番／3着:11番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 18:50 | NAR nar-20261225-24-12 | strong_logistic_c010_v2 | S6_equalized_win | ◎12 ミツカネスコーピオ 16.4% / ○10 ブリリアントギフト 12.8% / ▲8 ゼーブルージュ 12.3% / △3 アイタロオ 9.1% / ★9 ショウナンラフィネ 8.0% | 1着:9番／2着:7番／3着:11番 | 単勝 | 10000 | 0 | 26410 | 16410 |
| 12-25 18:40 | NAR nar-20261225-22-12 | race_relative_calibrated_v4 | S1_equal_5types | ◎6 ハクサンパイオニア 66.0% / ○1 ブルーシンフォニー 12.6% / ▲7 アッカーマン 5.3% / △5 チョメチョメ 4.2% / ★3 ハクサンバード 4.0% | 1着:6番／2着:3番／3着:1番 | 単勝／複勝／ワイド | 10000 | 0 | 8000 | -2000 |
| 12-25 18:40 | NAR nar-20261225-22-12 | race_relative_calibrated_v4 | S2_core_low_variance | ◎6 ハクサンパイオニア 66.0% / ○1 ブルーシンフォニー 12.6% / ▲7 アッカーマン 5.3% / △5 チョメチョメ 4.2% / ★3 ハクサンバード 4.0% | 1着:6番／2着:3番／3着:1番 | 複勝／単勝／ワイド | 10000 | 0 | 10000 | 0 |
| 12-25 18:40 | NAR nar-20261225-22-12 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎6 ハクサンパイオニア 66.0% / ○1 ブルーシンフォニー 12.6% / ▲7 アッカーマン 5.3% / △5 チョメチョメ 4.2% / ★3 ハクサンバード 4.0% | 1着:6番／2着:3番／3着:1番 | ワイド | 10000 | 0 | 4960 | -5040 |
| 12-25 18:40 | NAR nar-20261225-22-12 | race_relative_calibrated_v4 | S4_trio_leverage | ◎6 ハクサンパイオニア 66.0% / ○1 ブルーシンフォニー 12.6% / ▲7 アッカーマン 5.3% / △5 チョメチョメ 4.2% / ★3 ハクサンバード 4.0% | 1着:6番／2着:3番／3着:1番 | 単勝／複勝／ワイド | 10000 | 0 | 11400 | 1400 |
| 12-25 18:40 | NAR nar-20261225-22-12 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎6 ハクサンパイオニア 66.0% / ○1 ブルーシンフォニー 12.6% / ▲7 アッカーマン 5.3% / △5 チョメチョメ 4.2% / ★3 ハクサンバード 4.0% | 1着:6番／2着:3番／3着:1番 | 単勝／複勝 | 10000 | 0 | 8500 | -1500 |
| 12-25 18:40 | NAR nar-20261225-22-12 | strong_logistic_c010_v2 | S1_equal_5types | ◎6 ハクサンパイオニア 31.1% / ○7 アッカーマン 15.3% / ▲1 ブルーシンフォニー 12.2% / △10 トゥルーバローズ 10.4% / ★3 ハクサンバード 9.0% | 1着:6番／2着:3番／3着:1番 | 単勝／複勝／ワイド | 10000 | 0 | 8000 | -2000 |
| 12-25 18:40 | NAR nar-20261225-22-12 | strong_logistic_c010_v2 | S2_core_low_variance | ◎6 ハクサンパイオニア 31.1% / ○7 アッカーマン 15.3% / ▲1 ブルーシンフォニー 12.2% / △10 トゥルーバローズ 10.4% / ★3 ハクサンバード 9.0% | 1着:6番／2着:3番／3着:1番 | 複勝／単勝／ワイド | 10000 | 0 | 10000 | 0 |
| 12-25 18:40 | NAR nar-20261225-22-12 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎6 ハクサンパイオニア 31.1% / ○7 アッカーマン 15.3% / ▲1 ブルーシンフォニー 12.2% / △10 トゥルーバローズ 10.4% / ★3 ハクサンバード 9.0% | 1着:6番／2着:3番／3着:1番 | ワイド | 10000 | 0 | 3040 | -6960 |
| 12-25 18:40 | NAR nar-20261225-22-12 | strong_logistic_c010_v2 | S4_trio_leverage | ◎6 ハクサンパイオニア 31.1% / ○7 アッカーマン 15.3% / ▲1 ブルーシンフォニー 12.2% / △10 トゥルーバローズ 10.4% / ★3 ハクサンバード 9.0% | 1着:6番／2着:3番／3着:1番 | 単勝／複勝／ワイド | 10000 | 0 | 8200 | -1800 |
| 12-25 18:40 | NAR nar-20261225-22-12 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎6 ハクサンパイオニア 31.1% / ○7 アッカーマン 15.3% / ▲1 ブルーシンフォニー 12.2% / △10 トゥルーバローズ 10.4% / ★3 ハクサンバード 9.0% | 1着:6番／2着:3番／3着:1番 | ワイド | 10000 | 0 | 3040 | -6960 |
| 12-25 18:25 | NAR nar-20261225-20-07 | race_relative_calibrated_v4 | S1_equal_5types | ◎11 ココミサイル 24.4% / ○5 アフリカンブラック 16.0% / ▲13 メイクイット 12.9% / △1 ノビシロ 9.0% / ★14 セイバー 6.4% | 1着:5番／2着:3番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 18:25 | NAR nar-20261225-20-07 | race_relative_calibrated_v4 | S2_core_low_variance | ◎11 ココミサイル 24.4% / ○5 アフリカンブラック 16.0% / ▲13 メイクイット 12.9% / △1 ノビシロ 9.0% / ★14 セイバー 6.4% | 1着:5番／2着:3番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 18:25 | NAR nar-20261225-20-07 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎11 ココミサイル 24.4% / ○5 アフリカンブラック 16.0% / ▲13 メイクイット 12.9% / △1 ノビシロ 9.0% / ★14 セイバー 6.4% | 1着:5番／2着:3番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 18:25 | NAR nar-20261225-20-07 | race_relative_calibrated_v4 | S4_trio_leverage | ◎11 ココミサイル 24.4% / ○5 アフリカンブラック 16.0% / ▲13 メイクイット 12.9% / △1 ノビシロ 9.0% / ★14 セイバー 6.4% | 1着:5番／2着:3番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 18:25 | NAR nar-20261225-20-07 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎11 ココミサイル 24.4% / ○5 アフリカンブラック 16.0% / ▲13 メイクイット 12.9% / △1 ノビシロ 9.0% / ★14 セイバー 6.4% | 1着:5番／2着:3番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 18:25 | NAR nar-20261225-20-07 | race_relative_calibrated_v4 | S6_equalized_win | ◎11 ココミサイル 24.4% / ○5 アフリカンブラック 16.0% / ▲13 メイクイット 12.9% / △1 ノビシロ 9.0% / ★14 セイバー 6.4% | 1着:5番／2着:3番／3着:12番 | 単勝 | 10000 | 0 | 9440 | -560 |
| 12-25 18:25 | NAR nar-20261225-20-07 | strong_logistic_c010_v2 | S1_equal_5types | ◎14 セイバー 14.0% / ○13 メイクイット 10.8% / ▲5 アフリカンブラック 9.8% / △11 ココミサイル 9.3% / ★7 サウンドルークス 7.8% | 1着:5番／2着:3番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 18:25 | NAR nar-20261225-20-07 | strong_logistic_c010_v2 | S2_core_low_variance | ◎14 セイバー 14.0% / ○13 メイクイット 10.8% / ▲5 アフリカンブラック 9.8% / △11 ココミサイル 9.3% / ★7 サウンドルークス 7.8% | 1着:5番／2着:3番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 18:25 | NAR nar-20261225-20-07 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎14 セイバー 14.0% / ○13 メイクイット 10.8% / ▲5 アフリカンブラック 9.8% / △11 ココミサイル 9.3% / ★7 サウンドルークス 7.8% | 1着:5番／2着:3番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 18:25 | NAR nar-20261225-20-07 | strong_logistic_c010_v2 | S4_trio_leverage | ◎14 セイバー 14.0% / ○13 メイクイット 10.8% / ▲5 アフリカンブラック 9.8% / △11 ココミサイル 9.3% / ★7 サウンドルークス 7.8% | 1着:5番／2着:3番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 18:25 | NAR nar-20261225-20-07 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎14 セイバー 14.0% / ○13 メイクイット 10.8% / ▲5 アフリカンブラック 9.8% / △11 ココミサイル 9.3% / ★7 サウンドルークス 7.8% | 1着:5番／2着:3番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 18:25 | NAR nar-20261225-20-07 | strong_logistic_c010_v2 | S6_equalized_win | ◎14 セイバー 14.0% / ○13 メイクイット 10.8% / ▲5 アフリカンブラック 9.8% / △11 ココミサイル 9.3% / ★7 サウンドルークス 7.8% | 1着:5番／2着:3番／3着:12番 | 単勝 | 10000 | 0 | 8260 | -1740 |
| 12-25 18:20 | NAR nar-20261225-24-11 | race_relative_calibrated_v4 | S1_equal_5types | ◎9 ショウナンナスカ 68.2% / ○3 メモリードライブ 7.9% / ▲1 ユズノキ 6.9% / △2 エバーシンス 4.9% / ★7 ユハンヌス 3.1% | 1着:9番／2着:8番／3着:3番 | 単勝／複勝／ワイド | 10000 | 0 | 7600 | -2400 |
| 12-25 18:20 | NAR nar-20261225-24-11 | race_relative_calibrated_v4 | S2_core_low_variance | ◎9 ショウナンナスカ 68.2% / ○3 メモリードライブ 7.9% / ▲1 ユズノキ 6.9% / △2 エバーシンス 4.9% / ★7 ユハンヌス 3.1% | 1着:9番／2着:8番／3着:3番 | 複勝／単勝／ワイド | 10000 | 0 | 9600 | -400 |
| 12-25 18:20 | NAR nar-20261225-24-11 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎9 ショウナンナスカ 68.2% / ○3 メモリードライブ 7.9% / ▲1 ユズノキ 6.9% / △2 エバーシンス 4.9% / ★7 ユハンヌス 3.1% | 1着:9番／2着:8番／3着:3番 | ワイド | 10000 | 0 | 3680 | -6320 |
| 12-25 18:20 | NAR nar-20261225-24-11 | race_relative_calibrated_v4 | S4_trio_leverage | ◎9 ショウナンナスカ 68.2% / ○3 メモリードライブ 7.9% / ▲1 ユズノキ 6.9% / △2 エバーシンス 4.9% / ★7 ユハンヌス 3.1% | 1着:9番／2着:8番／3着:3番 | 単勝／複勝／ワイド | 10000 | 0 | 11000 | 1000 |
| 12-25 18:20 | NAR nar-20261225-24-11 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎9 ショウナンナスカ 68.2% / ○3 メモリードライブ 7.9% / ▲1 ユズノキ 6.9% / △2 エバーシンス 4.9% / ★7 ユハンヌス 3.1% | 1着:9番／2着:8番／3着:3番 | 単勝／複勝 | 10000 | 0 | 7500 | -2500 |
| 12-25 18:20 | NAR nar-20261225-24-11 | race_relative_calibrated_v4 | S6_equalized_win | ◎9 ショウナンナスカ 68.2% / ○3 メモリードライブ 7.9% / ▲1 ユズノキ 6.9% / △2 エバーシンス 4.9% / ★7 ユハンヌス 3.1% | 1着:9番／2着:8番／3着:3番 | 単勝 | 10000 | 0 | 8800 | -1200 |
| 12-25 18:20 | NAR nar-20261225-24-11 | strong_logistic_c010_v2 | S1_equal_5types | ◎9 ショウナンナスカ 24.2% / ○5 ヴェッツラー 18.1% / ▲3 メモリードライブ 9.8% / △1 ユズノキ 8.7% / ★4 バレアリックシー 8.6% | 1着:9番／2着:8番／3着:3番 | 単勝／複勝／ワイド | 10000 | 0 | 7600 | -2400 |
| 12-25 18:20 | NAR nar-20261225-24-11 | strong_logistic_c010_v2 | S2_core_low_variance | ◎9 ショウナンナスカ 24.2% / ○5 ヴェッツラー 18.1% / ▲3 メモリードライブ 9.8% / △1 ユズノキ 8.7% / ★4 バレアリックシー 8.6% | 1着:9番／2着:8番／3着:3番 | 複勝／単勝／ワイド | 10000 | 0 | 9600 | -400 |
| 12-25 18:20 | NAR nar-20261225-24-11 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎9 ショウナンナスカ 24.2% / ○5 ヴェッツラー 18.1% / ▲3 メモリードライブ 9.8% / △1 ユズノキ 8.7% / ★4 バレアリックシー 8.6% | 1着:9番／2着:8番／3着:3番 | ワイド | 10000 | 0 | 2560 | -7440 |
| 12-25 18:20 | NAR nar-20261225-24-11 | strong_logistic_c010_v2 | S4_trio_leverage | ◎9 ショウナンナスカ 24.2% / ○5 ヴェッツラー 18.1% / ▲3 メモリードライブ 9.8% / △1 ユズノキ 8.7% / ★4 バレアリックシー 8.6% | 1着:9番／2着:8番／3着:3番 | 単勝／複勝／ワイド | 10000 | 0 | 7800 | -2200 |
| 12-25 18:20 | NAR nar-20261225-24-11 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎9 ショウナンナスカ 24.2% / ○5 ヴェッツラー 18.1% / ▲3 メモリードライブ 9.8% / △1 ユズノキ 8.7% / ★4 バレアリックシー 8.6% | 1着:9番／2着:8番／3着:3番 | ワイド | 10000 | 0 | 4640 | -5360 |
| 12-25 18:20 | NAR nar-20261225-24-11 | strong_logistic_c010_v2 | S6_equalized_win | ◎9 ショウナンナスカ 24.2% / ○5 ヴェッツラー 18.1% / ▲3 メモリードライブ 9.8% / △1 ユズノキ 8.7% / ★4 バレアリックシー 8.6% | 1着:9番／2着:8番／3着:3番 | 単勝 | 10000 | 0 | 9020 | -980 |
| 12-25 18:10 | NAR nar-20261225-18-12 | race_relative_calibrated_v4 | S1_equal_5types | ◎2 ウォーアンセム 37.3% / ○10 ガジュノリホワイト 22.4% / ▲9 テンダリー 15.7% / △3 リュウノレガシー 4.9% / ★11 マイキーマジック 4.6% | 1着:10番／2着:2番／3着:12番 | 複勝／馬連／ワイド | 10000 | 0 | 13080 | 3080 |
| 12-25 18:10 | NAR nar-20261225-18-12 | race_relative_calibrated_v4 | S2_core_low_variance | ◎2 ウォーアンセム 37.3% / ○10 ガジュノリホワイト 22.4% / ▲9 テンダリー 15.7% / △3 リュウノレガシー 4.9% / ★11 マイキーマジック 4.6% | 1着:10番／2着:2番／3着:12番 | 複勝／ワイド | 10000 | 0 | 9600 | -400 |
| 12-25 18:10 | NAR nar-20261225-18-12 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎2 ウォーアンセム 37.3% / ○10 ガジュノリホワイト 22.4% / ▲9 テンダリー 15.7% / △3 リュウノレガシー 4.9% / ★11 マイキーマジック 4.6% | 1着:10番／2着:2番／3着:12番 | 馬連／ワイド | 10000 | 0 | 24600 | 14600 |
| 12-25 18:10 | NAR nar-20261225-18-12 | race_relative_calibrated_v4 | S4_trio_leverage | ◎2 ウォーアンセム 37.3% / ○10 ガジュノリホワイト 22.4% / ▲9 テンダリー 15.7% / △3 リュウノレガシー 4.9% / ★11 マイキーマジック 4.6% | 1着:10番／2着:2番／3着:12番 | 複勝／ワイド | 10000 | 0 | 12000 | 2000 |
| 12-25 18:10 | NAR nar-20261225-18-12 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎2 ウォーアンセム 37.3% / ○10 ガジュノリホワイト 22.4% / ▲9 テンダリー 15.7% / △3 リュウノレガシー 4.9% / ★11 マイキーマジック 4.6% | 1着:10番／2着:2番／3着:12番 | ワイド／馬連 | 10000 | 0 | 24600 | 14600 |
| 12-25 18:10 | NAR nar-20261225-18-12 | race_relative_calibrated_v4 | S6_equalized_win | ◎2 ウォーアンセム 37.3% / ○10 ガジュノリホワイト 22.4% / ▲9 テンダリー 15.7% / △3 リュウノレガシー 4.9% / ★11 マイキーマジック 4.6% | 1着:10番／2着:2番／3着:12番 | 単勝 | 10000 | 0 | 9900 | -100 |
| 12-25 18:10 | NAR nar-20261225-18-12 | strong_logistic_c010_v2 | S1_equal_5types | ◎2 ウォーアンセム 21.5% / ○7 ビリーヴィン 11.4% / ▲10 ガジュノリホワイト 11.3% / △9 テンダリー 9.3% / ★11 マイキーマジック 7.7% | 1着:10番／2着:2番／3着:12番 | 複勝／馬連／ワイド | 10000 | 0 | 13080 | 3080 |
| 12-25 18:10 | NAR nar-20261225-18-12 | strong_logistic_c010_v2 | S2_core_low_variance | ◎2 ウォーアンセム 21.5% / ○7 ビリーヴィン 11.4% / ▲10 ガジュノリホワイト 11.3% / △9 テンダリー 9.3% / ★11 マイキーマジック 7.7% | 1着:10番／2着:2番／3着:12番 | 複勝／ワイド | 10000 | 0 | 9600 | -400 |
| 12-25 18:10 | NAR nar-20261225-18-12 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎2 ウォーアンセム 21.5% / ○7 ビリーヴィン 11.4% / ▲10 ガジュノリホワイト 11.3% / △9 テンダリー 9.3% / ★11 マイキーマジック 7.7% | 1着:10番／2着:2番／3着:12番 | 馬連／ワイド | 10000 | 0 | 16800 | 6800 |
| 12-25 18:10 | NAR nar-20261225-18-12 | strong_logistic_c010_v2 | S4_trio_leverage | ◎2 ウォーアンセム 21.5% / ○7 ビリーヴィン 11.4% / ▲10 ガジュノリホワイト 11.3% / △9 テンダリー 9.3% / ★11 マイキーマジック 7.7% | 1着:10番／2着:2番／3着:12番 | 複勝／ワイド | 10000 | 0 | 7200 | -2800 |
| 12-25 18:10 | NAR nar-20261225-18-12 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎2 ウォーアンセム 21.5% / ○7 ビリーヴィン 11.4% / ▲10 ガジュノリホワイト 11.3% / △9 テンダリー 9.3% / ★11 マイキーマジック 7.7% | 1着:10番／2着:2番／3着:12番 | ワイド／馬連 | 10000 | 0 | 15480 | 5480 |
| 12-25 18:10 | NAR nar-20261225-18-12 | strong_logistic_c010_v2 | S6_equalized_win | ◎2 ウォーアンセム 21.5% / ○7 ビリーヴィン 11.4% / ▲10 ガジュノリホワイト 11.3% / △9 テンダリー 9.3% / ★11 マイキーマジック 7.7% | 1着:10番／2着:2番／3着:12番 | 単勝 | 10000 | 0 | 10560 | 560 |
| 12-25 18:00 | NAR nar-20261225-22-11 | race_relative_calibrated_v4 | S1_equal_5types | ◎10 ブルーカミング 49.5% / ○11 ハジメテノチュウ 21.9% / ▲2 サンライズスコール 8.5% / △8 グレースルージュ 6.1% / ★5 カミノマジック 3.9% | 1着:4番／2着:10番／3着:2番 | 複勝／ワイド | 10000 | 0 | 5550 | -4450 |
| 12-25 18:00 | NAR nar-20261225-22-11 | race_relative_calibrated_v4 | S2_core_low_variance | ◎10 ブルーカミング 49.5% / ○11 ハジメテノチュウ 21.9% / ▲2 サンライズスコール 8.5% / △8 グレースルージュ 6.1% / ★5 カミノマジック 3.9% | 1着:4番／2着:10番／3着:2番 | 複勝／ワイド | 10000 | 0 | 7750 | -2250 |
| 12-25 18:00 | NAR nar-20261225-22-11 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎10 ブルーカミング 49.5% / ○11 ハジメテノチュウ 21.9% / ▲2 サンライズスコール 8.5% / △8 グレースルージュ 6.1% / ★5 カミノマジック 3.9% | 1着:4番／2着:10番／3着:2番 | ワイド | 10000 | 0 | 2400 | -7600 |
| 12-25 18:00 | NAR nar-20261225-22-11 | race_relative_calibrated_v4 | S4_trio_leverage | ◎10 ブルーカミング 49.5% / ○11 ハジメテノチュウ 21.9% / ▲2 サンライズスコール 8.5% / △8 グレースルージュ 6.1% / ★5 カミノマジック 3.9% | 1着:4番／2着:10番／3着:2番 | 複勝／ワイド | 10000 | 0 | 5900 | -4100 |
| 12-25 18:00 | NAR nar-20261225-22-11 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎10 ブルーカミング 49.5% / ○11 ハジメテノチュウ 21.9% / ▲2 サンライズスコール 8.5% / △8 グレースルージュ 6.1% / ★5 カミノマジック 3.9% | 1着:4番／2着:10番／3着:2番 | 複勝 | 10000 | 0 | 2200 | -7800 |
| 12-25 18:00 | NAR nar-20261225-22-11 | race_relative_calibrated_v4 | S6_equalized_win | ◎10 ブルーカミング 49.5% / ○11 ハジメテノチュウ 21.9% / ▲2 サンライズスコール 8.5% / △8 グレースルージュ 6.1% / ★5 カミノマジック 3.9% | 1着:4番／2着:10番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 18:00 | NAR nar-20261225-22-11 | strong_logistic_c010_v2 | S1_equal_5types | ◎10 ブルーカミング 21.1% / ○11 ハジメテノチュウ 18.7% / ▲2 サンライズスコール 9.8% / △5 カミノマジック 9.6% / ★4 モズアカトンボ 7.4% | 1着:4番／2着:10番／3着:2番 | 複勝／ワイド | 10000 | 0 | 5550 | -4450 |
| 12-25 18:00 | NAR nar-20261225-22-11 | strong_logistic_c010_v2 | S2_core_low_variance | ◎10 ブルーカミング 21.1% / ○11 ハジメテノチュウ 18.7% / ▲2 サンライズスコール 9.8% / △5 カミノマジック 9.6% / ★4 モズアカトンボ 7.4% | 1着:4番／2着:10番／3着:2番 | 複勝／ワイド | 10000 | 0 | 7750 | -2250 |
| 12-25 18:00 | NAR nar-20261225-22-11 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎10 ブルーカミング 21.1% / ○11 ハジメテノチュウ 18.7% / ▲2 サンライズスコール 9.8% / △5 カミノマジック 9.6% / ★4 モズアカトンボ 7.4% | 1着:4番／2着:10番／3着:2番 | ワイド | 10000 | 0 | 2400 | -7600 |
| 12-25 18:00 | NAR nar-20261225-22-11 | strong_logistic_c010_v2 | S4_trio_leverage | ◎10 ブルーカミング 21.1% / ○11 ハジメテノチュウ 18.7% / ▲2 サンライズスコール 9.8% / △5 カミノマジック 9.6% / ★4 モズアカトンボ 7.4% | 1着:4番／2着:10番／3着:2番 | 複勝／ワイド | 10000 | 0 | 5900 | -4100 |
| 12-25 18:00 | NAR nar-20261225-22-11 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎10 ブルーカミング 21.1% / ○11 ハジメテノチュウ 18.7% / ▲2 サンライズスコール 9.8% / △5 カミノマジック 9.6% / ★4 モズアカトンボ 7.4% | 1着:4番／2着:10番／3着:2番 | ワイド | 10000 | 0 | 4350 | -5650 |
| 12-25 18:00 | NAR nar-20261225-22-11 | strong_logistic_c010_v2 | S6_equalized_win | ◎10 ブルーカミング 21.1% / ○11 ハジメテノチュウ 18.7% / ▲2 サンライズスコール 9.8% / △5 カミノマジック 9.6% / ★4 モズアカトンボ 7.4% | 1着:4番／2着:10番／3着:2番 | 単勝 | 10000 | 0 | 12600 | 2600 |
| 12-25 17:50 | NAR nar-20261225-20-06 | race_relative_calibrated_v4 | S1_equal_5types | ◎7 エイシンリーガル 66.0% / ○9 ユーロハートビート 10.5% / ▲8 クリノフラッグ 6.0% / △2 トネタロウ 4.1% / ★5 ビハインドヘッド 3.5% | 1着:7番／2着:6番／3着:8番 | 単勝／複勝／ワイド | 10000 | 0 | 10300 | 300 |
| 12-25 17:50 | NAR nar-20261225-20-06 | race_relative_calibrated_v4 | S2_core_low_variance | ◎7 エイシンリーガル 66.0% / ○9 ユーロハートビート 10.5% / ▲8 クリノフラッグ 6.0% / △2 トネタロウ 4.1% / ★5 ビハインドヘッド 3.5% | 1着:7番／2着:6番／3着:8番 | 複勝／単勝／ワイド | 10000 | 0 | 12500 | 2500 |
| 12-25 17:50 | NAR nar-20261225-20-06 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎7 エイシンリーガル 66.0% / ○9 ユーロハートビート 10.5% / ▲8 クリノフラッグ 6.0% / △2 トネタロウ 4.1% / ★5 ビハインドヘッド 3.5% | 1着:7番／2着:6番／3着:8番 | ワイド | 10000 | 0 | 5760 | -4240 |
| 12-25 17:50 | NAR nar-20261225-20-06 | race_relative_calibrated_v4 | S4_trio_leverage | ◎7 エイシンリーガル 66.0% / ○9 ユーロハートビート 10.5% / ▲8 クリノフラッグ 6.0% / △2 トネタロウ 4.1% / ★5 ビハインドヘッド 3.5% | 1着:7番／2着:6番／3着:8番 | 単勝／複勝／ワイド | 10000 | 0 | 9800 | -200 |
| 12-25 17:50 | NAR nar-20261225-20-06 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎7 エイシンリーガル 66.0% / ○9 ユーロハートビート 10.5% / ▲8 クリノフラッグ 6.0% / △2 トネタロウ 4.1% / ★5 ビハインドヘッド 3.5% | 1着:7番／2着:6番／3着:8番 | 単勝／複勝 | 10000 | 0 | 7700 | -2300 |
| 12-25 17:50 | NAR nar-20261225-20-06 | race_relative_calibrated_v4 | S6_equalized_win | ◎7 エイシンリーガル 66.0% / ○9 ユーロハートビート 10.5% / ▲8 クリノフラッグ 6.0% / △2 トネタロウ 4.1% / ★5 ビハインドヘッド 3.5% | 1着:7番／2着:6番／3着:8番 | 単勝 | 10000 | 0 | 8470 | -1530 |
| 12-25 17:50 | NAR nar-20261225-20-06 | strong_logistic_c010_v2 | S1_equal_5types | ◎7 エイシンリーガル 24.1% / ○3 ルトラセ 15.1% / ▲5 ビハインドヘッド 11.1% / △2 トネタロウ 10.7% / ★6 ディープマウンテン 9.5% | 1着:7番／2着:6番／3着:8番 | 単勝／複勝 | 10000 | 0 | 5500 | -4500 |
| 12-25 17:50 | NAR nar-20261225-20-06 | strong_logistic_c010_v2 | S2_core_low_variance | ◎7 エイシンリーガル 24.1% / ○3 ルトラセ 15.1% / ▲5 ビハインドヘッド 11.1% / △2 トネタロウ 10.7% / ★6 ディープマウンテン 9.5% | 1着:7番／2着:6番／3着:8番 | 複勝／単勝 | 10000 | 0 | 7700 | -2300 |
| 12-25 17:50 | NAR nar-20261225-20-06 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎7 エイシンリーガル 24.1% / ○3 ルトラセ 15.1% / ▲5 ビハインドヘッド 11.1% / △2 トネタロウ 10.7% / ★6 ディープマウンテン 9.5% | 1着:7番／2着:6番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 17:50 | NAR nar-20261225-20-06 | strong_logistic_c010_v2 | S4_trio_leverage | ◎7 エイシンリーガル 24.1% / ○3 ルトラセ 15.1% / ▲5 ビハインドヘッド 11.1% / △2 トネタロウ 10.7% / ★6 ディープマウンテン 9.5% | 1着:7番／2着:6番／3着:8番 | 単勝／複勝 | 10000 | 0 | 6600 | -3400 |
| 12-25 17:50 | NAR nar-20261225-20-06 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎7 エイシンリーガル 24.1% / ○3 ルトラセ 15.1% / ▲5 ビハインドヘッド 11.1% / △2 トネタロウ 10.7% / ★6 ディープマウンテン 9.5% | 1着:7番／2着:6番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 17:50 | NAR nar-20261225-20-06 | strong_logistic_c010_v2 | S6_equalized_win | ◎7 エイシンリーガル 24.1% / ○3 ルトラセ 15.1% / ▲5 ビハインドヘッド 11.1% / △2 トネタロウ 10.7% / ★6 ディープマウンテン 9.5% | 1着:7番／2着:6番／3着:8番 | 単勝 | 10000 | 0 | 9570 | -430 |
| 12-25 17:42 | NAR nar-20261225-24-10 | race_relative_calibrated_v4 | S1_equal_5types | ◎8 アミナス 17.7% / ○5 ハツアカネ 16.6% / ▲3 マーゴットデウス 16.5% / △9 ココアプローズ 12.9% / ★2 ブルーアンビエンス 12.4% | 1着:2番／2着:8番／3着:6番 | 複勝 | 10000 | 0 | 3900 | -6100 |
| 12-25 17:42 | NAR nar-20261225-24-10 | race_relative_calibrated_v4 | S2_core_low_variance | ◎8 アミナス 17.7% / ○5 ハツアカネ 16.6% / ▲3 マーゴットデウス 16.5% / △9 ココアプローズ 12.9% / ★2 ブルーアンビエンス 12.4% | 1着:2番／2着:8番／3着:6番 | 複勝 | 10000 | 0 | 6500 | -3500 |
| 12-25 17:42 | NAR nar-20261225-24-10 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎8 アミナス 17.7% / ○5 ハツアカネ 16.6% / ▲3 マーゴットデウス 16.5% / △9 ココアプローズ 12.9% / ★2 ブルーアンビエンス 12.4% | 1着:2番／2着:8番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 17:42 | NAR nar-20261225-24-10 | race_relative_calibrated_v4 | S4_trio_leverage | ◎8 アミナス 17.7% / ○5 ハツアカネ 16.6% / ▲3 マーゴットデウス 16.5% / △9 ココアプローズ 12.9% / ★2 ブルーアンビエンス 12.4% | 1着:2番／2着:8番／3着:6番 | 複勝 | 10000 | 0 | 5200 | -4800 |
| 12-25 17:42 | NAR nar-20261225-24-10 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎8 アミナス 17.7% / ○5 ハツアカネ 16.6% / ▲3 マーゴットデウス 16.5% / △9 ココアプローズ 12.9% / ★2 ブルーアンビエンス 12.4% | 1着:2番／2着:8番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 17:42 | NAR nar-20261225-24-10 | race_relative_calibrated_v4 | S6_equalized_win | ◎8 アミナス 17.7% / ○5 ハツアカネ 16.6% / ▲3 マーゴットデウス 16.5% / △9 ココアプローズ 12.9% / ★2 ブルーアンビエンス 12.4% | 1着:2番／2着:8番／3着:6番 | 単勝 | 10000 | 0 | 5750 | -4250 |
| 12-25 17:42 | NAR nar-20261225-24-10 | strong_logistic_c010_v2 | S1_equal_5types | ◎9 ココアプローズ 16.7% / ○3 マーゴットデウス 13.8% / ▲8 アミナス 12.8% / △5 ハツアカネ 12.6% / ★2 ブルーアンビエンス 11.1% | 1着:2番／2着:8番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 17:42 | NAR nar-20261225-24-10 | strong_logistic_c010_v2 | S2_core_low_variance | ◎9 ココアプローズ 16.7% / ○3 マーゴットデウス 13.8% / ▲8 アミナス 12.8% / △5 ハツアカネ 12.6% / ★2 ブルーアンビエンス 11.1% | 1着:2番／2着:8番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 17:42 | NAR nar-20261225-24-10 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎9 ココアプローズ 16.7% / ○3 マーゴットデウス 13.8% / ▲8 アミナス 12.8% / △5 ハツアカネ 12.6% / ★2 ブルーアンビエンス 11.1% | 1着:2番／2着:8番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 17:42 | NAR nar-20261225-24-10 | strong_logistic_c010_v2 | S4_trio_leverage | ◎9 ココアプローズ 16.7% / ○3 マーゴットデウス 13.8% / ▲8 アミナス 12.8% / △5 ハツアカネ 12.6% / ★2 ブルーアンビエンス 11.1% | 1着:2番／2着:8番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 17:42 | NAR nar-20261225-24-10 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎9 ココアプローズ 16.7% / ○3 マーゴットデウス 13.8% / ▲8 アミナス 12.8% / △5 ハツアカネ 12.6% / ★2 ブルーアンビエンス 11.1% | 1着:2番／2着:8番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 17:42 | NAR nar-20261225-24-10 | strong_logistic_c010_v2 | S6_equalized_win | ◎9 ココアプローズ 16.7% / ○3 マーゴットデウス 13.8% / ▲8 アミナス 12.8% / △5 ハツアカネ 12.6% / ★2 ブルーアンビエンス 11.1% | 1着:2番／2着:8番／3着:6番 | 単勝 | 10000 | 0 | 5750 | -4250 |
| 12-25 17:35 | NAR nar-20261225-18-11 | race_relative_calibrated_v4 | S1_equal_5types | ◎12 ビットコイン 39.3% / ○7 ユーロジータビート 24.5% / ▲2 ピーチピーチ 5.7% / △1 クリノキングマン 5.3% / ★4 ネライウチ 5.3% | 1着:4番／2着:10番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 17:35 | NAR nar-20261225-18-11 | race_relative_calibrated_v4 | S2_core_low_variance | ◎12 ビットコイン 39.3% / ○7 ユーロジータビート 24.5% / ▲2 ピーチピーチ 5.7% / △1 クリノキングマン 5.3% / ★4 ネライウチ 5.3% | 1着:4番／2着:10番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 17:35 | NAR nar-20261225-18-11 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎12 ビットコイン 39.3% / ○7 ユーロジータビート 24.5% / ▲2 ピーチピーチ 5.7% / △1 クリノキングマン 5.3% / ★4 ネライウチ 5.3% | 1着:4番／2着:10番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 17:35 | NAR nar-20261225-18-11 | race_relative_calibrated_v4 | S4_trio_leverage | ◎12 ビットコイン 39.3% / ○7 ユーロジータビート 24.5% / ▲2 ピーチピーチ 5.7% / △1 クリノキングマン 5.3% / ★4 ネライウチ 5.3% | 1着:4番／2着:10番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 17:35 | NAR nar-20261225-18-11 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎12 ビットコイン 39.3% / ○7 ユーロジータビート 24.5% / ▲2 ピーチピーチ 5.7% / △1 クリノキングマン 5.3% / ★4 ネライウチ 5.3% | 1着:4番／2着:10番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 17:35 | NAR nar-20261225-18-11 | strong_logistic_c010_v2 | S1_equal_5types | ◎7 ユーロジータビート 21.5% / ○9 イサチルカゼニタツ 13.7% / ▲3 ブレイヴルーラー 10.0% / △12 ビットコイン 8.0% / ★1 クリノキングマン 6.9% | 1着:4番／2着:10番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 17:35 | NAR nar-20261225-18-11 | strong_logistic_c010_v2 | S2_core_low_variance | ◎7 ユーロジータビート 21.5% / ○9 イサチルカゼニタツ 13.7% / ▲3 ブレイヴルーラー 10.0% / △12 ビットコイン 8.0% / ★1 クリノキングマン 6.9% | 1着:4番／2着:10番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 17:35 | NAR nar-20261225-18-11 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎7 ユーロジータビート 21.5% / ○9 イサチルカゼニタツ 13.7% / ▲3 ブレイヴルーラー 10.0% / △12 ビットコイン 8.0% / ★1 クリノキングマン 6.9% | 1着:4番／2着:10番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 17:35 | NAR nar-20261225-18-11 | strong_logistic_c010_v2 | S4_trio_leverage | ◎7 ユーロジータビート 21.5% / ○9 イサチルカゼニタツ 13.7% / ▲3 ブレイヴルーラー 10.0% / △12 ビットコイン 8.0% / ★1 クリノキングマン 6.9% | 1着:4番／2着:10番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 17:35 | NAR nar-20261225-18-11 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎7 ユーロジータビート 21.5% / ○9 イサチルカゼニタツ 13.7% / ▲3 ブレイヴルーラー 10.0% / △12 ビットコイン 8.0% / ★1 クリノキングマン 6.9% | 1着:4番／2着:10番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 17:25 | NAR nar-20261225-22-10 | race_relative_calibrated_v4 | S1_equal_5types | ◎4 ブレイクネック 45.5% / ○3 ライチトゥーム 18.3% / ▲6 ナックステート 12.6% / △10 ヴィナクローナ 6.5% / ★1 ブレイブゼウス 4.0% | 1着:4番／2着:1番／3着:5番 | 単勝／複勝 | 10000 | 0 | 20200 | 10200 |
| 12-25 17:25 | NAR nar-20261225-22-10 | race_relative_calibrated_v4 | S2_core_low_variance | ◎4 ブレイクネック 45.5% / ○3 ライチトゥーム 18.3% / ▲6 ナックステート 12.6% / △10 ヴィナクローナ 6.5% / ★1 ブレイブゼウス 4.0% | 1着:4番／2着:1番／3着:5番 | 複勝／単勝 | 10000 | 0 | 25000 | 15000 |
| 12-25 17:25 | NAR nar-20261225-22-10 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎4 ブレイクネック 45.5% / ○3 ライチトゥーム 18.3% / ▲6 ナックステート 12.6% / △10 ヴィナクローナ 6.5% / ★1 ブレイブゼウス 4.0% | 1着:4番／2着:1番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 17:25 | NAR nar-20261225-22-10 | race_relative_calibrated_v4 | S4_trio_leverage | ◎4 ブレイクネック 45.5% / ○3 ライチトゥーム 18.3% / ▲6 ナックステート 12.6% / △10 ヴィナクローナ 6.5% / ★1 ブレイブゼウス 4.0% | 1着:4番／2着:1番／3着:5番 | 単勝／複勝 | 10000 | 0 | 22600 | 12600 |
| 12-25 17:25 | NAR nar-20261225-22-10 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎4 ブレイクネック 45.5% / ○3 ライチトゥーム 18.3% / ▲6 ナックステート 12.6% / △10 ヴィナクローナ 6.5% / ★1 ブレイブゼウス 4.0% | 1着:4番／2着:1番／3着:5番 | 単勝／複勝 | 10000 | 0 | 37300 | 27300 |
| 12-25 17:25 | NAR nar-20261225-22-10 | race_relative_calibrated_v4 | S6_equalized_win | ◎4 ブレイクネック 45.5% / ○3 ライチトゥーム 18.3% / ▲6 ナックステート 12.6% / △10 ヴィナクローナ 6.5% / ★1 ブレイブゼウス 4.0% | 1着:4番／2着:1番／3着:5番 | 単勝 | 10000 | 0 | 7150 | -2850 |
| 12-25 17:25 | NAR nar-20261225-22-10 | strong_logistic_c010_v2 | S1_equal_5types | ◎4 ブレイクネック 32.2% / ○5 メイショウゴルシ 10.0% / ▲6 ナックステート 9.4% / △7 プロスペロ 9.3% / ★2 マルモルミエール 8.6% | 1着:4番／2着:1番／3着:5番 | 単勝／複勝／ワイド | 10000 | 0 | 93850 | 83850 |
| 12-25 17:25 | NAR nar-20261225-22-10 | strong_logistic_c010_v2 | S2_core_low_variance | ◎4 ブレイクネック 32.2% / ○5 メイショウゴルシ 10.0% / ▲6 ナックステート 9.4% / △7 プロスペロ 9.3% / ★2 マルモルミエール 8.6% | 1着:4番／2着:1番／3着:5番 | 複勝／単勝／ワイド | 10000 | 0 | 98650 | 88650 |
| 12-25 17:25 | NAR nar-20261225-22-10 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎4 ブレイクネック 32.2% / ○5 メイショウゴルシ 10.0% / ▲6 ナックステート 9.4% / △7 プロスペロ 9.3% / ★2 マルモルミエール 8.6% | 1着:4番／2着:1番／3着:5番 | ワイド | 10000 | 0 | 103110 | 93110 |
| 12-25 17:25 | NAR nar-20261225-22-10 | strong_logistic_c010_v2 | S4_trio_leverage | ◎4 ブレイクネック 32.2% / ○5 メイショウゴルシ 10.0% / ▲6 ナックステート 9.4% / △7 プロスペロ 9.3% / ★2 マルモルミエール 8.6% | 1着:4番／2着:1番／3着:5番 | 単勝／複勝／ワイド | 10000 | 0 | 169900 | 159900 |
| 12-25 17:25 | NAR nar-20261225-22-10 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎4 ブレイクネック 32.2% / ○5 メイショウゴルシ 10.0% / ▲6 ナックステート 9.4% / △7 プロスペロ 9.3% / ★2 マルモルミエール 8.6% | 1着:4番／2着:1番／3着:5番 | ワイド | 10000 | 0 | 201310 | 191310 |
| 12-25 17:25 | NAR nar-20261225-22-10 | strong_logistic_c010_v2 | S6_equalized_win | ◎4 ブレイクネック 32.2% / ○5 メイショウゴルシ 10.0% / ▲6 ナックステート 9.4% / △7 プロスペロ 9.3% / ★2 マルモルミエール 8.6% | 1着:4番／2着:1番／3着:5番 | 単勝 | 10000 | 0 | 7150 | -2850 |
| 12-25 17:15 | NAR nar-20261225-20-05 | race_relative_calibrated_v4 | S1_equal_5types | ◎7 アベニンスターチス 21.4% / ○8 ブランシュガルド 19.3% / ▲4 テンプノサイ 12.7% / △3 マイバイタル 11.6% / ★1 オリエンタルスカイ 9.4% | 1着:4番／2着:6番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 17:15 | NAR nar-20261225-20-05 | race_relative_calibrated_v4 | S2_core_low_variance | ◎7 アベニンスターチス 21.4% / ○8 ブランシュガルド 19.3% / ▲4 テンプノサイ 12.7% / △3 マイバイタル 11.6% / ★1 オリエンタルスカイ 9.4% | 1着:4番／2着:6番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 17:15 | NAR nar-20261225-20-05 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎7 アベニンスターチス 21.4% / ○8 ブランシュガルド 19.3% / ▲4 テンプノサイ 12.7% / △3 マイバイタル 11.6% / ★1 オリエンタルスカイ 9.4% | 1着:4番／2着:6番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 17:15 | NAR nar-20261225-20-05 | race_relative_calibrated_v4 | S4_trio_leverage | ◎7 アベニンスターチス 21.4% / ○8 ブランシュガルド 19.3% / ▲4 テンプノサイ 12.7% / △3 マイバイタル 11.6% / ★1 オリエンタルスカイ 9.4% | 1着:4番／2着:6番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 17:15 | NAR nar-20261225-20-05 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎7 アベニンスターチス 21.4% / ○8 ブランシュガルド 19.3% / ▲4 テンプノサイ 12.7% / △3 マイバイタル 11.6% / ★1 オリエンタルスカイ 9.4% | 1着:4番／2着:6番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 17:15 | NAR nar-20261225-20-05 | race_relative_calibrated_v4 | S6_equalized_win | ◎7 アベニンスターチス 21.4% / ○8 ブランシュガルド 19.3% / ▲4 テンプノサイ 12.7% / △3 マイバイタル 11.6% / ★1 オリエンタルスカイ 9.4% | 1着:4番／2着:6番／3着:2番 | 単勝 | 10000 | 0 | 13200 | 3200 |
| 12-25 17:15 | NAR nar-20261225-20-05 | strong_logistic_c010_v2 | S1_equal_5types | ◎7 アベニンスターチス 20.1% / ○6 ルミナスワン 14.6% / ▲9 フェスティヴバディ 10.7% / △3 マイバイタル 10.5% / ★4 テンプノサイ 10.1% | 1着:4番／2着:6番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 17:15 | NAR nar-20261225-20-05 | strong_logistic_c010_v2 | S2_core_low_variance | ◎7 アベニンスターチス 20.1% / ○6 ルミナスワン 14.6% / ▲9 フェスティヴバディ 10.7% / △3 マイバイタル 10.5% / ★4 テンプノサイ 10.1% | 1着:4番／2着:6番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 17:15 | NAR nar-20261225-20-05 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎7 アベニンスターチス 20.1% / ○6 ルミナスワン 14.6% / ▲9 フェスティヴバディ 10.7% / △3 マイバイタル 10.5% / ★4 テンプノサイ 10.1% | 1着:4番／2着:6番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 17:15 | NAR nar-20261225-20-05 | strong_logistic_c010_v2 | S4_trio_leverage | ◎7 アベニンスターチス 20.1% / ○6 ルミナスワン 14.6% / ▲9 フェスティヴバディ 10.7% / △3 マイバイタル 10.5% / ★4 テンプノサイ 10.1% | 1着:4番／2着:6番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 17:15 | NAR nar-20261225-20-05 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎7 アベニンスターチス 20.1% / ○6 ルミナスワン 14.6% / ▲9 フェスティヴバディ 10.7% / △3 マイバイタル 10.5% / ★4 テンプノサイ 10.1% | 1着:4番／2着:6番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 17:15 | NAR nar-20261225-20-05 | strong_logistic_c010_v2 | S6_equalized_win | ◎7 アベニンスターチス 20.1% / ○6 ルミナスワン 14.6% / ▲9 フェスティヴバディ 10.7% / △3 マイバイタル 10.5% / ★4 テンプノサイ 10.1% | 1着:4番／2着:6番／3着:2番 | 単勝 | 10000 | 0 | 13860 | 3860 |
| 12-25 17:07 | NAR nar-20261225-24-09 | race_relative_calibrated_v4 | S1_equal_5types | ◎5 グレースシャルマン 30.3% / ○1 キカオクベシ 26.7% / ▲3 ダックリン 20.7% / △2 エイシンピサロ 6.0% / ★6 パトジュニア 3.5% | 1着:4番／2着:1番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 17:07 | NAR nar-20261225-24-09 | race_relative_calibrated_v4 | S2_core_low_variance | ◎5 グレースシャルマン 30.3% / ○1 キカオクベシ 26.7% / ▲3 ダックリン 20.7% / △2 エイシンピサロ 6.0% / ★6 パトジュニア 3.5% | 1着:4番／2着:1番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 17:07 | NAR nar-20261225-24-09 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎5 グレースシャルマン 30.3% / ○1 キカオクベシ 26.7% / ▲3 ダックリン 20.7% / △2 エイシンピサロ 6.0% / ★6 パトジュニア 3.5% | 1着:4番／2着:1番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 17:07 | NAR nar-20261225-24-09 | race_relative_calibrated_v4 | S4_trio_leverage | ◎5 グレースシャルマン 30.3% / ○1 キカオクベシ 26.7% / ▲3 ダックリン 20.7% / △2 エイシンピサロ 6.0% / ★6 パトジュニア 3.5% | 1着:4番／2着:1番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 17:07 | NAR nar-20261225-24-09 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎5 グレースシャルマン 30.3% / ○1 キカオクベシ 26.7% / ▲3 ダックリン 20.7% / △2 エイシンピサロ 6.0% / ★6 パトジュニア 3.5% | 1着:4番／2着:1番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 17:07 | NAR nar-20261225-24-09 | race_relative_calibrated_v4 | S6_equalized_win | ◎5 グレースシャルマン 30.3% / ○1 キカオクベシ 26.7% / ▲3 ダックリン 20.7% / △2 エイシンピサロ 6.0% / ★6 パトジュニア 3.5% | 1着:4番／2着:1番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 17:07 | NAR nar-20261225-24-09 | strong_logistic_c010_v2 | S1_equal_5types | ◎1 キカオクベシ 21.8% / ○5 グレースシャルマン 14.2% / ▲2 エイシンピサロ 11.0% / △3 ダックリン 10.1% / ★9 セイウンピカイチ 9.8% | 1着:4番／2着:1番／3着:2番 | 複勝／ワイド | 10000 | 0 | 19350 | 9350 |
| 12-25 17:07 | NAR nar-20261225-24-09 | strong_logistic_c010_v2 | S2_core_low_variance | ◎1 キカオクベシ 21.8% / ○5 グレースシャルマン 14.2% / ▲2 エイシンピサロ 11.0% / △3 ダックリン 10.1% / ★9 セイウンピカイチ 9.8% | 1着:4番／2着:1番／3着:2番 | 複勝／ワイド | 10000 | 0 | 22350 | 12350 |
| 12-25 17:07 | NAR nar-20261225-24-09 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎1 キカオクベシ 21.8% / ○5 グレースシャルマン 14.2% / ▲2 エイシンピサロ 11.0% / △3 ダックリン 10.1% / ★9 セイウンピカイチ 9.8% | 1着:4番／2着:1番／3着:2番 | ワイド | 10000 | 0 | 18810 | 8810 |
| 12-25 17:07 | NAR nar-20261225-24-09 | strong_logistic_c010_v2 | S4_trio_leverage | ◎1 キカオクベシ 21.8% / ○5 グレースシャルマン 14.2% / ▲2 エイシンピサロ 11.0% / △3 ダックリン 10.1% / ★9 セイウンピカイチ 9.8% | 1着:4番／2着:1番／3着:2番 | 複勝／ワイド | 10000 | 0 | 15900 | 5900 |
| 12-25 17:07 | NAR nar-20261225-24-09 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎1 キカオクベシ 21.8% / ○5 グレースシャルマン 14.2% / ▲2 エイシンピサロ 11.0% / △3 ダックリン 10.1% / ★9 セイウンピカイチ 9.8% | 1着:4番／2着:1番／3着:2番 | ワイド | 10000 | 0 | 34650 | 24650 |
| 12-25 17:07 | NAR nar-20261225-24-09 | strong_logistic_c010_v2 | S6_equalized_win | ◎1 キカオクベシ 21.8% / ○5 グレースシャルマン 14.2% / ▲2 エイシンピサロ 11.0% / △3 ダックリン 10.1% / ★9 セイウンピカイチ 9.8% | 1着:4番／2着:1番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 17:00 | NAR nar-20261225-18-10 | race_relative_calibrated_v4 | S1_equal_5types | ◎3 セレナエフォール 42.7% / ○5 ワンウェイ 26.0% / ▲10 エニーサンダー 13.4% / △8 タロサンダー 4.0% / ★7 ゴーオンパーパス 3.4% | 1着:3番／2着:7番／3着:8番 | 単勝／複勝 | 10000 | 0 | 22200 | 12200 |
| 12-25 17:00 | NAR nar-20261225-18-10 | race_relative_calibrated_v4 | S2_core_low_variance | ◎3 セレナエフォール 42.7% / ○5 ワンウェイ 26.0% / ▲10 エニーサンダー 13.4% / △8 タロサンダー 4.0% / ★7 ゴーオンパーパス 3.4% | 1着:3番／2着:7番／3着:8番 | 複勝／単勝 | 10000 | 0 | 26600 | 16600 |
| 12-25 17:00 | NAR nar-20261225-18-10 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎3 セレナエフォール 42.7% / ○5 ワンウェイ 26.0% / ▲10 エニーサンダー 13.4% / △8 タロサンダー 4.0% / ★7 ゴーオンパーパス 3.4% | 1着:3番／2着:7番／3着:8番 | ワイド | 10000 | 0 | 14840 | 4840 |
| 12-25 17:00 | NAR nar-20261225-18-10 | race_relative_calibrated_v4 | S4_trio_leverage | ◎3 セレナエフォール 42.7% / ○5 ワンウェイ 26.0% / ▲10 エニーサンダー 13.4% / △8 タロサンダー 4.0% / ★7 ゴーオンパーパス 3.4% | 1着:3番／2着:7番／3着:8番 | 単勝／複勝 | 10000 | 0 | 24400 | 14400 |
| 12-25 17:00 | NAR nar-20261225-18-10 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎3 セレナエフォール 42.7% / ○5 ワンウェイ 26.0% / ▲10 エニーサンダー 13.4% / △8 タロサンダー 4.0% / ★7 ゴーオンパーパス 3.4% | 1着:3番／2着:7番／3着:8番 | 単勝／複勝 | 10000 | 0 | 43400 | 33400 |
| 12-25 17:00 | NAR nar-20261225-18-10 | race_relative_calibrated_v4 | S6_equalized_win | ◎3 セレナエフォール 42.7% / ○5 ワンウェイ 26.0% / ▲10 エニーサンダー 13.4% / △8 タロサンダー 4.0% / ★7 ゴーオンパーパス 3.4% | 1着:3番／2着:7番／3着:8番 | 単勝 | 10000 | 0 | 9360 | -640 |
| 12-25 17:00 | NAR nar-20261225-18-10 | strong_logistic_c010_v2 | S1_equal_5types | ◎11 ローアヴァンフレア 22.5% / ○9 スーパーマン 11.8% / ▲8 タロサンダー 10.9% / △3 セレナエフォール 9.7% / ★5 ワンウェイ 9.6% | 1着:3番／2着:7番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 17:00 | NAR nar-20261225-18-10 | strong_logistic_c010_v2 | S2_core_low_variance | ◎11 ローアヴァンフレア 22.5% / ○9 スーパーマン 11.8% / ▲8 タロサンダー 10.9% / △3 セレナエフォール 9.7% / ★5 ワンウェイ 9.6% | 1着:3番／2着:7番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 17:00 | NAR nar-20261225-18-10 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎11 ローアヴァンフレア 22.5% / ○9 スーパーマン 11.8% / ▲8 タロサンダー 10.9% / △3 セレナエフォール 9.7% / ★5 ワンウェイ 9.6% | 1着:3番／2着:7番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 17:00 | NAR nar-20261225-18-10 | strong_logistic_c010_v2 | S4_trio_leverage | ◎11 ローアヴァンフレア 22.5% / ○9 スーパーマン 11.8% / ▲8 タロサンダー 10.9% / △3 セレナエフォール 9.7% / ★5 ワンウェイ 9.6% | 1着:3番／2着:7番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 17:00 | NAR nar-20261225-18-10 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎11 ローアヴァンフレア 22.5% / ○9 スーパーマン 11.8% / ▲8 タロサンダー 10.9% / △3 セレナエフォール 9.7% / ★5 ワンウェイ 9.6% | 1着:3番／2着:7番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 17:00 | NAR nar-20261225-18-10 | strong_logistic_c010_v2 | S6_equalized_win | ◎11 ローアヴァンフレア 22.5% / ○9 スーパーマン 11.8% / ▲8 タロサンダー 10.9% / △3 セレナエフォール 9.7% / ★5 ワンウェイ 9.6% | 1着:3番／2着:7番／3着:8番 | 単勝 | 10000 | 0 | 23400 | 13400 |
| 12-25 16:50 | NAR nar-20261225-22-09 | race_relative_calibrated_v4 | S1_equal_5types | ◎5 アルマイナンナ 24.2% / ○7 ムムターズショコラ 22.2% / ▲3 フィエールガール 14.2% / △4 トップタルマエ 13.6% / ★10 イーサンバーニング 9.9% | 1着:10番／2着:7番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 16:50 | NAR nar-20261225-22-09 | race_relative_calibrated_v4 | S2_core_low_variance | ◎5 アルマイナンナ 24.2% / ○7 ムムターズショコラ 22.2% / ▲3 フィエールガール 14.2% / △4 トップタルマエ 13.6% / ★10 イーサンバーニング 9.9% | 1着:10番／2着:7番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 16:50 | NAR nar-20261225-22-09 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎5 アルマイナンナ 24.2% / ○7 ムムターズショコラ 22.2% / ▲3 フィエールガール 14.2% / △4 トップタルマエ 13.6% / ★10 イーサンバーニング 9.9% | 1着:10番／2着:7番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 16:50 | NAR nar-20261225-22-09 | race_relative_calibrated_v4 | S4_trio_leverage | ◎5 アルマイナンナ 24.2% / ○7 ムムターズショコラ 22.2% / ▲3 フィエールガール 14.2% / △4 トップタルマエ 13.6% / ★10 イーサンバーニング 9.9% | 1着:10番／2着:7番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 16:50 | NAR nar-20261225-22-09 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎5 アルマイナンナ 24.2% / ○7 ムムターズショコラ 22.2% / ▲3 フィエールガール 14.2% / △4 トップタルマエ 13.6% / ★10 イーサンバーニング 9.9% | 1着:10番／2着:7番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 16:50 | NAR nar-20261225-22-09 | race_relative_calibrated_v4 | S6_equalized_win | ◎5 アルマイナンナ 24.2% / ○7 ムムターズショコラ 22.2% / ▲3 フィエールガール 14.2% / △4 トップタルマエ 13.6% / ★10 イーサンバーニング 9.9% | 1着:10番／2着:7番／3着:3番 | 単勝 | 10000 | 0 | 3600 | -6400 |
| 12-25 16:50 | NAR nar-20261225-22-09 | strong_logistic_c010_v2 | S1_equal_5types | ◎5 アルマイナンナ 17.1% / ○7 ムムターズショコラ 14.7% / ▲10 イーサンバーニング 13.3% / △12 ディンキー 12.2% / ★4 トップタルマエ 9.7% | 1着:10番／2着:7番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 16:50 | NAR nar-20261225-22-09 | strong_logistic_c010_v2 | S2_core_low_variance | ◎5 アルマイナンナ 17.1% / ○7 ムムターズショコラ 14.7% / ▲10 イーサンバーニング 13.3% / △12 ディンキー 12.2% / ★4 トップタルマエ 9.7% | 1着:10番／2着:7番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 16:50 | NAR nar-20261225-22-09 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎5 アルマイナンナ 17.1% / ○7 ムムターズショコラ 14.7% / ▲10 イーサンバーニング 13.3% / △12 ディンキー 12.2% / ★4 トップタルマエ 9.7% | 1着:10番／2着:7番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 16:50 | NAR nar-20261225-22-09 | strong_logistic_c010_v2 | S4_trio_leverage | ◎5 アルマイナンナ 17.1% / ○7 ムムターズショコラ 14.7% / ▲10 イーサンバーニング 13.3% / △12 ディンキー 12.2% / ★4 トップタルマエ 9.7% | 1着:10番／2着:7番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 16:50 | NAR nar-20261225-22-09 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎5 アルマイナンナ 17.1% / ○7 ムムターズショコラ 14.7% / ▲10 イーサンバーニング 13.3% / △12 ディンキー 12.2% / ★4 トップタルマエ 9.7% | 1着:10番／2着:7番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 16:50 | NAR nar-20261225-22-09 | strong_logistic_c010_v2 | S6_equalized_win | ◎5 アルマイナンナ 17.1% / ○7 ムムターズショコラ 14.7% / ▲10 イーサンバーニング 13.3% / △12 ディンキー 12.2% / ★4 トップタルマエ 9.7% | 1着:10番／2着:7番／3着:3番 | 単勝 | 10000 | 0 | 3600 | -6400 |
| 12-25 16:40 | NAR nar-20261225-20-04 | race_relative_calibrated_v4 | S1_equal_5types | ◎4 コパノベルド 24.0% / ○5 ジートップ 23.8% / ▲1 オーギュスタン 16.8% / △8 ベルクヴェルク 12.6% / ★2 アイラニフラワー 8.0% | 1着:8番／2着:5番／3着:4番 | 複勝／ワイド | 10000 | 0 | 14550 | 4550 |
| 12-25 16:40 | NAR nar-20261225-20-04 | race_relative_calibrated_v4 | S2_core_low_variance | ◎4 コパノベルド 24.0% / ○5 ジートップ 23.8% / ▲1 オーギュスタン 16.8% / △8 ベルクヴェルク 12.6% / ★2 アイラニフラワー 8.0% | 1着:8番／2着:5番／3着:4番 | 複勝／ワイド | 10000 | 0 | 17550 | 7550 |
| 12-25 16:40 | NAR nar-20261225-20-04 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎4 コパノベルド 24.0% / ○5 ジートップ 23.8% / ▲1 オーギュスタン 16.8% / △8 ベルクヴェルク 12.6% / ★2 アイラニフラワー 8.0% | 1着:8番／2着:5番／3着:4番 | ワイド | 10000 | 0 | 21920 | 11920 |
| 12-25 16:40 | NAR nar-20261225-20-04 | race_relative_calibrated_v4 | S4_trio_leverage | ◎4 コパノベルド 24.0% / ○5 ジートップ 23.8% / ▲1 オーギュスタン 16.8% / △8 ベルクヴェルク 12.6% / ★2 アイラニフラワー 8.0% | 1着:8番／2着:5番／3着:4番 | 複勝／ワイド | 10000 | 0 | 26100 | 16100 |
| 12-25 16:40 | NAR nar-20261225-20-04 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎4 コパノベルド 24.0% / ○5 ジートップ 23.8% / ▲1 オーギュスタン 16.8% / △8 ベルクヴェルク 12.6% / ★2 アイラニフラワー 8.0% | 1着:8番／2着:5番／3着:4番 | ワイド | 10000 | 0 | 21920 | 11920 |
| 12-25 16:40 | NAR nar-20261225-20-04 | race_relative_calibrated_v4 | S6_equalized_win | ◎4 コパノベルド 24.0% / ○5 ジートップ 23.8% / ▲1 オーギュスタン 16.8% / △8 ベルクヴェルク 12.6% / ★2 アイラニフラワー 8.0% | 1着:8番／2着:5番／3着:4番 | 単勝 | 10000 | 0 | 5000 | -5000 |
| 12-25 16:40 | NAR nar-20261225-20-04 | strong_logistic_c010_v2 | S1_equal_5types | ◎5 ジートップ 18.8% / ○1 オーギュスタン 17.3% / ▲9 ヴィクトリアパス 13.6% / △6 メガアイマシタネ 11.4% / ★4 コパノベルド 10.0% | 1着:8番／2着:5番／3着:4番 | 複勝 | 10000 | 0 | 8100 | -1900 |
| 12-25 16:40 | NAR nar-20261225-20-04 | strong_logistic_c010_v2 | S2_core_low_variance | ◎5 ジートップ 18.8% / ○1 オーギュスタン 17.3% / ▲9 ヴィクトリアパス 13.6% / △6 メガアイマシタネ 11.4% / ★4 コパノベルド 10.0% | 1着:8番／2着:5番／3着:4番 | 複勝 | 10000 | 0 | 13500 | 3500 |
| 12-25 16:40 | NAR nar-20261225-20-04 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎5 ジートップ 18.8% / ○1 オーギュスタン 17.3% / ▲9 ヴィクトリアパス 13.6% / △6 メガアイマシタネ 11.4% / ★4 コパノベルド 10.0% | 1着:8番／2着:5番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 16:40 | NAR nar-20261225-20-04 | strong_logistic_c010_v2 | S4_trio_leverage | ◎5 ジートップ 18.8% / ○1 オーギュスタン 17.3% / ▲9 ヴィクトリアパス 13.6% / △6 メガアイマシタネ 11.4% / ★4 コパノベルド 10.0% | 1着:8番／2着:5番／3着:4番 | 複勝 | 10000 | 0 | 10800 | 800 |
| 12-25 16:40 | NAR nar-20261225-20-04 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎5 ジートップ 18.8% / ○1 オーギュスタン 17.3% / ▲9 ヴィクトリアパス 13.6% / △6 メガアイマシタネ 11.4% / ★4 コパノベルド 10.0% | 1着:8番／2着:5番／3着:4番 | 複勝 | 10000 | 0 | 16200 | 6200 |
| 12-25 16:40 | NAR nar-20261225-20-04 | strong_logistic_c010_v2 | S6_equalized_win | ◎5 ジートップ 18.8% / ○1 オーギュスタン 17.3% / ▲9 ヴィクトリアパス 13.6% / △6 メガアイマシタネ 11.4% / ★4 コパノベルド 10.0% | 1着:8番／2着:5番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 16:32 | NAR nar-20261225-24-08 | race_relative_calibrated_v4 | S1_equal_5types | ◎6 オスマンサス 65.1% / ○3 マルクパージュ 11.5% / ▲7 ノーブルスナイパー 8.4% / △1 トークダウン 7.6% / ★2 ナンヨーリクエスト 2.5% | 1着:6番／2着:7番／3着:2番 | 単勝／複勝／馬連／ワイド | 10000 | 0 | 13770 | 3770 |
| 12-25 16:32 | NAR nar-20261225-24-08 | race_relative_calibrated_v4 | S2_core_low_variance | ◎6 オスマンサス 65.1% / ○3 マルクパージュ 11.5% / ▲7 ノーブルスナイパー 8.4% / △1 トークダウン 7.6% / ★2 ナンヨーリクエスト 2.5% | 1着:6番／2着:7番／3着:2番 | 複勝／単勝／ワイド | 10000 | 0 | 14900 | 4900 |
| 12-25 16:32 | NAR nar-20261225-24-08 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎6 オスマンサス 65.1% / ○3 マルクパージュ 11.5% / ▲7 ノーブルスナイパー 8.4% / △1 トークダウン 7.6% / ★2 ナンヨーリクエスト 2.5% | 1着:6番／2着:7番／3着:2番 | 馬連／ワイド | 10000 | 0 | 4800 | -5200 |
| 12-25 16:32 | NAR nar-20261225-24-08 | race_relative_calibrated_v4 | S4_trio_leverage | ◎6 オスマンサス 65.1% / ○3 マルクパージュ 11.5% / ▲7 ノーブルスナイパー 8.4% / △1 トークダウン 7.6% / ★2 ナンヨーリクエスト 2.5% | 1着:6番／2着:7番／3着:2番 | 単勝／複勝／ワイド | 10000 | 0 | 13000 | 3000 |
| 12-25 16:32 | NAR nar-20261225-24-08 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎6 オスマンサス 65.1% / ○3 マルクパージュ 11.5% / ▲7 ノーブルスナイパー 8.4% / △1 トークダウン 7.6% / ★2 ナンヨーリクエスト 2.5% | 1着:6番／2着:7番／3着:2番 | 単勝／馬連／複勝 | 10000 | 0 | 20990 | 10990 |
| 12-25 16:32 | NAR nar-20261225-24-08 | race_relative_calibrated_v4 | S6_equalized_win | ◎6 オスマンサス 65.1% / ○3 マルクパージュ 11.5% / ▲7 ノーブルスナイパー 8.4% / △1 トークダウン 7.6% / ★2 ナンヨーリクエスト 2.5% | 1着:6番／2着:7番／3着:2番 | 単勝 | 10000 | 0 | 4620 | -5380 |
| 12-25 16:32 | NAR nar-20261225-24-08 | strong_logistic_c010_v2 | S1_equal_5types | ◎3 マルクパージュ 26.6% / ○6 オスマンサス 22.8% / ▲1 トークダウン 14.1% / △7 ノーブルスナイパー 13.9% / ★2 ナンヨーリクエスト 7.7% | 1着:6番／2着:7番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 16:32 | NAR nar-20261225-24-08 | strong_logistic_c010_v2 | S2_core_low_variance | ◎3 マルクパージュ 26.6% / ○6 オスマンサス 22.8% / ▲1 トークダウン 14.1% / △7 ノーブルスナイパー 13.9% / ★2 ナンヨーリクエスト 7.7% | 1着:6番／2着:7番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 16:32 | NAR nar-20261225-24-08 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎3 マルクパージュ 26.6% / ○6 オスマンサス 22.8% / ▲1 トークダウン 14.1% / △7 ノーブルスナイパー 13.9% / ★2 ナンヨーリクエスト 7.7% | 1着:6番／2着:7番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 16:32 | NAR nar-20261225-24-08 | strong_logistic_c010_v2 | S4_trio_leverage | ◎3 マルクパージュ 26.6% / ○6 オスマンサス 22.8% / ▲1 トークダウン 14.1% / △7 ノーブルスナイパー 13.9% / ★2 ナンヨーリクエスト 7.7% | 1着:6番／2着:7番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 16:32 | NAR nar-20261225-24-08 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎3 マルクパージュ 26.6% / ○6 オスマンサス 22.8% / ▲1 トークダウン 14.1% / △7 ノーブルスナイパー 13.9% / ★2 ナンヨーリクエスト 7.7% | 1着:6番／2着:7番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-25 16:32 | NAR nar-20261225-24-08 | strong_logistic_c010_v2 | S6_equalized_win | ◎3 マルクパージュ 26.6% / ○6 オスマンサス 22.8% / ▲1 トークダウン 14.1% / △7 ノーブルスナイパー 13.9% / ★2 ナンヨーリクエスト 7.7% | 1着:6番／2着:7番／3着:2番 | 単勝 | 10000 | 0 | 4620 | -5380 |


## 事後の定量診断研究（Layer A/B）
独立した事後診断。事前封印された昇格用レースを除外し、本番判定や配分を書き換えません。
診断入力コミット: b583ea88a62c34eee6ffae86e0a1f44b1ecccd38。候補取得 169 R、封印済み除外 676 R。
定量診断データSHA: 1609e159c7cfff0fd6ee62939e698fc54f379a3c39eb1ee2a4f3b994673f0d0e
JRA: 適格精算 20 R、採点 0 R / 0 開催日。判定なし（標本不足または未計測）。
NAR: 適格精算 149 R、採点 92 R / 12 開催日。診断あり。
仮説 6 件、PR候補 0 件。


[統合研究モニターへ戻る](UNIFIED_MONITOR.md)
