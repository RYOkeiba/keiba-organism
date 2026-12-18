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
NAR: 稼働モデル race_relative_calibrated_v4。適格学習 456件（学習済み）、候補 なし、比較 0件。新候補なし。
前の試験: race_relative_calibrated_v4 対 非公開の研究対照、300件。
昇格後監視: 標本不足（68件）。自動切戻しなし。前版の保存済み証跡と再現結果の照合が必要。

## 当日・今後の予想（JST）
| 発走 | 場コード・レース | 状態 | モデル | 印・馬名・勝率 | S5の仮想配分・理由／S1の対照 |
|---|---|---|---|---|---|
| 12-18 10:25 | NAR 23 / 1R | 発走前ロック | race_relative_calibrated_v4 / S1_equal_5types | ◎7 レディソフィア 51.1% / ○5 オガル 13.5% / ▲2 オセアフェアモント 12.4% / △6 ミラクルボーン 8.8% / ★4 ルベライトテソーロ 7.6% | 単勝 7 ¥2,000 / 複勝 7 ¥3,000 / 馬連 5-7 ¥700 / 馬連 2-7 ¥700 / 馬連 6-7 ¥600 / ワイド 5-7 ¥1,500 / ワイド 2-7 ¥1,500。未投資 ¥0。三連複を外し、単勝2,000円・複勝3,000円・馬連2,000円・ワイド3,000円。 |
| 12-18 10:25 | NAR 23 / 1R | 発走前ロック | race_relative_calibrated_v4 / S5_adaptive_allocator | ◎7 レディソフィア 51.1% / ○5 オガル 13.5% / ▲2 オセアフェアモント 12.4% / △6 ミラクルボーン 8.8% / ★4 ルベライトテソーロ 7.6% | 単勝 7 ¥5,000 / 馬連 5-7 ¥1,200 / 馬連 2-7 ¥1,100 / 馬連 6-7 ¥700 / 複勝 7 ¥2,000。未投資 ¥0。首位優勢なので、単勝5,000円・馬連3,000円・◎複勝2,000円。 p1=0.511、上位差=0.375、エントロピー=0.773。 |
| 12-18 10:25 | NAR 23 / 1R | 発走前ロック | strong_logistic_c010_v2 / S1_equal_5types | ◎4 ルベライトテソーロ 22.3% / ○7 レディソフィア 19.8% / ▲6 ミラクルボーン 17.4% / △1 サブノフクムスメ 12.7% / ★2 オセアフェアモント 12.5% | 単勝 4 ¥2,000 / 複勝 4 ¥3,000 / 馬連 4-7 ¥700 / 馬連 4-6 ¥700 / 馬連 1-4 ¥600 / ワイド 4-7 ¥1,500 / ワイド 4-6 ¥1,500。未投資 ¥0。三連複を外し、単勝2,000円・複勝3,000円・馬連2,000円・ワイド3,000円。 |
| 12-18 10:25 | NAR 23 / 1R | 発走前ロック | strong_logistic_c010_v2 / S5_adaptive_allocator | ◎4 ルベライトテソーロ 22.3% / ○7 レディソフィア 19.8% / ▲6 ミラクルボーン 17.4% / △1 サブノフクムスメ 12.7% / ★2 オセアフェアモント 12.5% | 複勝 4 ¥6,000 / ワイド 4-7 ¥1,600 / ワイド 4-6 ¥1,400 / 単勝 4 ¥1,000。未投資 ¥0。一様・横並びなので、複勝6,000円・ワイド3,000円・単勝1,000円を仮想配分。 p1=0.223、上位差=0.025、エントロピー=0.957。 |
| 12-18 10:40 | NAR 27 / 1R | 発走前ロック | race_relative_calibrated_v4 / S1_equal_5types | ◎3 フロストシティ 26.4% / ○5 クァンタムリープ 18.1% / ▲6 ゴールドプレミアム 10.3% / △7 ヘノヘノカッパ 7.9% / ★2 メタルメタリカ 7.7% | 単勝 3 ¥2,000 / 複勝 3 ¥3,000 / 馬連 3-5 ¥700 / 馬連 3-6 ¥700 / 馬連 3-7 ¥600 / ワイド 3-5 ¥1,500 / ワイド 3-6 ¥1,500。未投資 ¥0。三連複を外し、単勝2,000円・複勝3,000円・馬連2,000円・ワイド3,000円。 |
| 12-18 10:40 | NAR 27 / 1R | 発走前ロック | race_relative_calibrated_v4 / S5_adaptive_allocator | ◎3 フロストシティ 26.4% / ○5 クァンタムリープ 18.1% / ▲6 ゴールドプレミアム 10.3% / △7 ヘノヘノカッパ 7.9% / ★2 メタルメタリカ 7.7% | ワイド 3-5 ¥5,000 / ワイド 3-6 ¥3,000 / 馬連 3-5 ¥1,000 / 馬連 3-6 ¥600 / 馬連 3-7 ¥400。未投資 ¥0。予測が分散しているため、ワイド8,000円・馬連2,000円を仮想配分。 p1=0.264、上位差=0.082、エントロピー=0.921。 |
| 12-18 10:40 | NAR 27 / 1R | 発走前ロック | strong_logistic_c010_v2 / S1_equal_5types | ◎5 クァンタムリープ 26.2% / ○3 フロストシティ 10.4% / ▲10 ニシノウインド 9.2% / △2 メタルメタリカ 8.9% / ★6 ゴールドプレミアム 8.9% | 単勝 5 ¥2,000 / 複勝 5 ¥3,000 / 馬連 3-5 ¥700 / 馬連 5-10 ¥700 / 馬連 2-5 ¥600 / ワイド 3-5 ¥1,500 / ワイド 5-10 ¥1,500。未投資 ¥0。三連複を外し、単勝2,000円・複勝3,000円・馬連2,000円・ワイド3,000円。 |
| 12-18 10:40 | NAR 27 / 1R | 発走前ロック | strong_logistic_c010_v2 / S5_adaptive_allocator | ◎5 クァンタムリープ 26.2% / ○3 フロストシティ 10.4% / ▲10 ニシノウインド 9.2% / △2 メタルメタリカ 8.9% / ★6 ゴールドプレミアム 8.9% | ワイド 3-5 ¥4,200 / ワイド 5-10 ¥3,800 / 馬連 3-5 ¥700 / 馬連 5-10 ¥700 / 馬連 2-5 ¥600。未投資 ¥0。予測が分散しているため、ワイド8,000円・馬連2,000円を仮想配分。 p1=0.262、上位差=0.159、エントロピー=0.949。 |
| 12-18 10:55 | NAR 23 / 2R | 発走前ロック | race_relative_calibrated_v4 / S1_equal_5types | ◎5 ファインブライト 51.7% / ○7 テンカラットレター 17.6% / ▲4 ベルシエル 10.8% / △6 ネバーランドリーム 6.4% / ★1 カサナルキセキ 4.8% | 単勝 5 ¥2,000 / 複勝 5 ¥3,000 / 馬連 5-7 ¥700 / 馬連 4-5 ¥700 / 馬連 5-6 ¥600 / ワイド 5-7 ¥1,500 / ワイド 4-5 ¥1,500。未投資 ¥0。三連複を外し、単勝2,000円・複勝3,000円・馬連2,000円・ワイド3,000円。 |
| 12-18 10:55 | NAR 23 / 2R | 発走前ロック | race_relative_calibrated_v4 / S5_adaptive_allocator | ◎5 ファインブライト 51.7% / ○7 テンカラットレター 17.6% / ▲4 ベルシエル 10.8% / △6 ネバーランドリーム 6.4% / ★1 カサナルキセキ 4.8% | 単勝 5 ¥5,000 / 馬連 5-7 ¥1,600 / 馬連 4-5 ¥900 / 馬連 5-6 ¥500 / 複勝 5 ¥2,000。未投資 ¥0。首位優勢なので、単勝5,000円・馬連3,000円・◎複勝2,000円。 p1=0.517、上位差=0.341、エントロピー=0.762。 |
| 12-18 10:55 | NAR 23 / 2R | 発走前ロック | strong_logistic_c010_v2 / S1_equal_5types | ◎5 ファインブライト 23.8% / ○6 ネバーランドリーム 20.2% / ▲3 ベラジオジュピター 15.1% / △7 テンカラットレター 14.2% / ★4 ベルシエル 9.9% | 単勝 5 ¥2,000 / 複勝 5 ¥3,000 / 馬連 5-6 ¥700 / 馬連 3-5 ¥700 / 馬連 5-7 ¥600 / ワイド 5-6 ¥1,500 / ワイド 3-5 ¥1,500。未投資 ¥0。三連複を外し、単勝2,000円・複勝3,000円・馬連2,000円・ワイド3,000円。 |
| 12-18 10:55 | NAR 23 / 2R | 発走前ロック | strong_logistic_c010_v2 / S5_adaptive_allocator | ◎5 ファインブライト 23.8% / ○6 ネバーランドリーム 20.2% / ▲3 ベラジオジュピター 15.1% / △7 テンカラットレター 14.2% / ★4 ベルシエル 9.9% | 複勝 5 ¥6,000 / ワイド 5-6 ¥1,700 / ワイド 3-5 ¥1,300 / 単勝 5 ¥1,000。未投資 ¥0。一様・横並びなので、複勝6,000円・ワイド3,000円・単勝1,000円を仮想配分。 p1=0.238、上位差=0.037、エントロピー=0.962。 |
| 12-18 11:10 | NAR 27 / 2R | 発走前ロック | race_relative_calibrated_v4 / S1_equal_5types | ◎1 サンルミナス 26.9% / ○5 フクノヨイウタ 24.3% / ▲3 モズキングダム 22.3% / △4 マーブルウォリアー 13.3% / ★2 サナダマル 13.2% | 単勝 1 ¥2,000 / 複勝 1 ¥3,000 / 馬連 1-5 ¥700 / 馬連 1-3 ¥700 / 馬連 1-4 ¥600 / ワイド 1-5 ¥1,500 / ワイド 1-3 ¥1,500。未投資 ¥0。三連複を外し、単勝2,000円・複勝3,000円・馬連2,000円・ワイド3,000円。 |
| 12-18 11:10 | NAR 27 / 2R | 発走前ロック | race_relative_calibrated_v4 / S5_adaptive_allocator | ◎1 サンルミナス 26.9% / ○5 フクノヨイウタ 24.3% / ▲3 モズキングダム 22.3% / △4 マーブルウォリアー 13.3% / ★2 サナダマル 13.2% | ワイド 1-5 ¥4,100 / ワイド 1-3 ¥3,900 / 馬連 1-5 ¥800 / 馬連 1-3 ¥800 / 馬連 1-4 ¥400。未投資 ¥0。予測が分散しているため、ワイド8,000円・馬連2,000円を仮想配分。 p1=0.269、上位差=0.026、エントロピー=0.974。 |
| 12-18 11:10 | NAR 27 / 2R | 発走前ロック | strong_logistic_c010_v2 / S1_equal_5types | ◎5 フクノヨイウタ 25.3% / ○1 サンルミナス 24.7% / ▲3 モズキングダム 21.6% / △2 サナダマル 14.6% / ★4 マーブルウォリアー 13.8% | 単勝 5 ¥2,000 / 複勝 5 ¥3,000 / 馬連 1-5 ¥700 / 馬連 3-5 ¥700 / 馬連 2-5 ¥600 / ワイド 1-5 ¥1,500 / ワイド 3-5 ¥1,500。未投資 ¥0。三連複を外し、単勝2,000円・複勝3,000円・馬連2,000円・ワイド3,000円。 |
| 12-18 11:10 | NAR 27 / 2R | 発走前ロック | strong_logistic_c010_v2 / S5_adaptive_allocator | ◎5 フクノヨイウタ 25.3% / ○1 サンルミナス 24.7% / ▲3 モズキングダム 21.6% / △2 サナダマル 14.6% / ★4 マーブルウォリアー 13.8% | ワイド 1-5 ¥4,200 / ワイド 3-5 ¥3,800 / 馬連 1-5 ¥800 / 馬連 3-5 ¥700 / 馬連 2-5 ¥500。未投資 ¥0。予測が分散しているため、ワイド8,000円・馬連2,000円を仮想配分。 p1=0.253、上位差=0.006、エントロピー=0.981。 |
| 12-18 11:25 | NAR 23 / 3R | 未ロック | ― | ― | ― |
| 12-18 11:40 | NAR 27 / 3R | 未ロック | ― | ― | ― |
| 12-18 11:55 | NAR 23 / 4R | 未ロック | ― | ― | ― |
| 12-18 12:10 | NAR 27 / 4R | 未ロック | ― | ― | ― |
| 12-18 12:25 | NAR 23 / 5R | 未ロック | ― | ― | ― |
| 12-18 12:40 | NAR 27 / 5R | 未ロック | ― | ― | ― |
| 12-18 12:55 | NAR 23 / 6R | 未ロック | ― | ― | ― |
| 12-18 13:10 | NAR 27 / 6R | 未ロック | ― | ― | ― |
| 12-18 13:25 | NAR 23 / 7R | 未ロック | ― | ― | ― |
| 12-18 13:40 | NAR 27 / 7R | 未ロック | ― | ― | ― |
| 12-18 13:55 | NAR 23 / 8R | 未ロック | ― | ― | ― |
| 12-18 14:15 | NAR 27 / 8R | 未ロック | ― | ― | ― |
| 12-18 14:25 | NAR 23 / 9R | 未ロック | ― | ― | ― |
| 12-18 14:45 | NAR 21 / 1R | 未ロック | ― | ― | ― |
| 12-18 14:55 | NAR 27 / 9R | 未ロック | ― | ― | ― |
| 12-18 15:00 | NAR 23 / 10R | 未ロック | ― | ― | ― |
| 12-18 15:15 | NAR 21 / 2R | 未ロック | ― | ― | ― |
| 12-18 15:26 | NAR 27 / 10R | 未ロック | ― | ― | ― |
| 12-18 15:35 | NAR 23 / 11R | 未ロック | ― | ― | ― |
| 12-18 15:45 | NAR 21 / 3R | 未ロック | ― | ― | ― |
| 12-18 16:00 | NAR 27 / 11R | 未ロック | ― | ― | ― |
| 12-18 16:10 | NAR 23 / 12R | 未ロック | ― | ― | ― |
| 12-18 16:15 | NAR 21 / 4R | 未ロック | ― | ― | ― |
| 12-18 16:35 | NAR 27 / 12R | 未ロック | ― | ― | ― |
| 12-18 16:45 | NAR 21 / 5R | 未ロック | ― | ― | ― |
| 12-18 17:15 | NAR 21 / 6R | 未ロック | ― | ― | ― |
| 12-18 17:45 | NAR 21 / 7R | 未ロック | ― | ― | ― |
| 12-18 18:20 | NAR 21 / 8R | 未ロック | ― | ― | ― |
| 12-18 18:55 | NAR 21 / 9R | 未ロック | ― | ― | ― |
| 12-18 19:30 | NAR 21 / 10R | 未ロック | ― | ― | ― |
| 12-18 20:10 | NAR 21 / 11R | 未ロック | ― | ― | ― |
| 12-18 20:50 | NAR 21 / 12R | 未ロック | ― | ― | ― |
| 12-19 09:45 | JRA 07 / 1R | 未ロック | ― | ― | ― |
| 12-19 09:55 | JRA 09 / 1R | 未ロック | ― | ― | ― |
| 12-19 10:05 | JRA 06 / 1R | 未ロック | ― | ― | ― |
| 12-19 10:15 | JRA 07 / 2R | 未ロック | ― | ― | ― |
| 12-19 10:25 | JRA 09 / 2R | 未ロック | ― | ― | ― |
| 12-19 10:35 | JRA 06 / 2R | 未ロック | ― | ― | ― |
| 12-19 10:45 | JRA 07 / 3R | 未ロック | ― | ― | ― |
| 12-19 10:55 | JRA 09 / 3R | 未ロック | ― | ― | ― |
| 12-19 11:05 | JRA 06 / 3R | 未ロック | ― | ― | ― |
| 12-19 11:15 | JRA 07 / 4R | 未ロック | ― | ― | ― |
| 12-19 11:35 | JRA 06 / 4R | 未ロック | ― | ― | ― |
| 12-19 12:05 | JRA 07 / 5R | 未ロック | ― | ― | ― |
| 12-19 12:15 | JRA 09 / 5R | 未ロック | ― | ― | ― |
| 12-19 12:25 | JRA 06 / 5R | 未ロック | ― | ― | ― |
| 12-19 12:35 | JRA 07 / 6R | 未ロック | ― | ― | ― |
| 12-19 12:45 | JRA 09 / 6R | 未ロック | ― | ― | ― |
| 12-19 12:55 | JRA 06 / 6R | 未ロック | ― | ― | ― |
| 12-19 13:05 | JRA 07 / 7R | 未ロック | ― | ― | ― |
| 12-19 13:15 | JRA 09 / 7R | 未ロック | ― | ― | ― |
| 12-19 13:25 | JRA 06 / 7R | 未ロック | ― | ― | ― |
| 12-19 13:35 | JRA 07 / 8R | 未ロック | ― | ― | ― |
| 12-19 13:45 | JRA 09 / 8R | 未ロック | ― | ― | ― |
| 12-19 13:55 | JRA 06 / 8R | 未ロック | ― | ― | ― |
| 12-19 14:10 | JRA 07 / 9R | 未ロック | ― | ― | ― |
| 12-19 14:20 | JRA 09 / 9R | 未ロック | ― | ― | ― |
| 12-19 14:30 | JRA 06 / 9R | 未ロック | ― | ― | ― |
| 12-19 14:45 | JRA 07 / 10R | 未ロック | ― | ― | ― |
| 12-19 14:55 | JRA 09 / 10R | 未ロック | ― | ― | ― |
| 12-19 15:00 | NAR 31 / 1R | 未ロック | ― | ― | ― |
| 12-19 15:05 | JRA 06 / 10R | 未ロック | ― | ― | ― |
| 12-19 15:20 | JRA 07 / 11R | 未ロック | ― | ― | ― |
| 12-19 15:20 | NAR 32 / 1R | 未ロック | ― | ― | ― |
| 12-19 15:30 | JRA 09 / 11R | 未ロック | ― | ― | ― |
| 12-19 15:35 | NAR 31 / 2R | 未ロック | ― | ― | ― |
| 12-19 15:45 | JRA 06 / 11R | 未ロック | ― | ― | ― |
| 12-19 15:55 | NAR 32 / 2R | 未ロック | ― | ― | ― |
| 12-19 16:00 | JRA 07 / 12R | 未ロック | ― | ― | ― |
| 12-19 16:05 | NAR 31 / 3R | 未ロック | ― | ― | ― |
| 12-19 16:10 | JRA 09 / 12R | 未ロック | ― | ― | ― |
| 12-19 16:20 | JRA 06 / 12R | 未ロック | ― | ― | ― |
| 12-19 16:25 | NAR 32 / 3R | 未ロック | ― | ― | ― |
| 12-19 16:35 | NAR 31 / 4R | 未ロック | ― | ― | ― |
| 12-19 17:00 | NAR 32 / 4R | 未ロック | ― | ― | ― |
| 12-19 17:10 | NAR 31 / 5R | 未ロック | ― | ― | ― |
| 12-19 17:35 | NAR 32 / 5R | 未ロック | ― | ― | ― |
| 12-19 17:45 | NAR 31 / 6R | 未ロック | ― | ― | ― |
| 12-19 18:05 | NAR 32 / 6R | 未ロック | ― | ― | ― |
| 12-19 18:15 | NAR 31 / 7R | 未ロック | ― | ― | ― |
| 12-19 18:35 | NAR 32 / 7R | 未ロック | ― | ― | ― |
| 12-19 18:45 | NAR 31 / 8R | 未ロック | ― | ― | ― |
| 12-19 19:05 | NAR 32 / 8R | 未ロック | ― | ― | ― |
| 12-19 19:15 | NAR 31 / 9R | 未ロック | ― | ― | ― |
| 12-19 19:35 | NAR 32 / 9R | 未ロック | ― | ― | ― |
| 12-19 19:45 | NAR 31 / 10R | 未ロック | ― | ― | ― |
| 12-19 20:10 | NAR 32 / 10R | 未ロック | ― | ― | ― |
| 12-19 20:20 | NAR 31 / 11R | 未ロック | ― | ― | ― |
| 12-19 20:40 | NAR 32 / 11R | 未ロック | ― | ― | ― |
| 12-19 20:50 | NAR 31 / 12R | 未ロック | ― | ― | ― |
| 12-20 09:40 | JRA 07 / 1R | 未ロック | ― | ― | ― |
| 12-20 09:50 | JRA 06 / 1R | 未ロック | ― | ― | ― |
| 12-20 10:00 | JRA 09 / 1R | 未ロック | ― | ― | ― |
| 12-20 10:10 | JRA 07 / 2R | 未ロック | ― | ― | ― |
| 12-20 10:20 | JRA 06 / 2R | 未ロック | ― | ― | ― |
| 12-20 10:30 | JRA 09 / 2R | 未ロック | ― | ― | ― |
| 12-20 10:40 | JRA 07 / 3R | 未ロック | ― | ― | ― |
| 12-20 10:50 | JRA 06 / 3R | 未ロック | ― | ― | ― |
| 12-20 11:00 | JRA 09 / 3R | 未ロック | ― | ― | ― |
| 12-20 11:10 | JRA 07 / 4R | 未ロック | ― | ― | ― |
| 12-20 11:30 | JRA 09 / 4R | 未ロック | ― | ― | ― |
| 12-20 12:00 | JRA 07 / 5R | 未ロック | ― | ― | ― |
| 12-20 12:10 | JRA 06 / 5R | 未ロック | ― | ― | ― |
| 12-20 12:20 | JRA 09 / 5R | 未ロック | ― | ― | ― |
| 12-20 12:30 | JRA 07 / 6R | 未ロック | ― | ― | ― |
| 12-20 12:40 | JRA 06 / 6R | 未ロック | ― | ― | ― |
| 12-20 12:50 | JRA 09 / 6R | 未ロック | ― | ― | ― |
| 12-20 13:00 | JRA 07 / 7R | 未ロック | ― | ― | ― |
| 12-20 13:10 | JRA 06 / 7R | 未ロック | ― | ― | ― |
| 12-20 13:20 | JRA 09 / 7R | 未ロック | ― | ― | ― |
| 12-20 13:30 | JRA 07 / 8R | 未ロック | ― | ― | ― |
| 12-20 13:40 | JRA 06 / 8R | 未ロック | ― | ― | ― |
| 12-20 13:50 | JRA 09 / 8R | 未ロック | ― | ― | ― |
| 12-20 14:00 | JRA 07 / 9R | 未ロック | ― | ― | ― |
| 12-20 14:10 | JRA 06 / 9R | 未ロック | ― | ― | ― |
| 12-20 14:20 | JRA 09 / 9R | 未ロック | ― | ― | ― |
| 12-20 14:35 | JRA 07 / 10R | 未ロック | ― | ― | ― |
| 12-20 14:45 | JRA 06 / 10R | 未ロック | ― | ― | ― |
| 12-20 15:00 | JRA 09 / 10R | 未ロック | ― | ― | ― |
| 12-20 15:10 | JRA 07 / 11R | 未ロック | ― | ― | ― |
| 12-20 15:20 | JRA 06 / 11R | 未ロック | ― | ― | ― |
| 12-20 15:30 | NAR 31 / 1R | 未ロック | ― | ― | ― |
| 12-20 15:40 | JRA 09 / 11R | 未ロック | ― | ― | ― |
| 12-20 16:00 | JRA 07 / 12R | 未ロック | ― | ― | ― |
| 12-20 16:05 | NAR 31 / 2R | 未ロック | ― | ― | ― |
| 12-20 16:15 | JRA 06 / 12R | 未ロック | ― | ― | ― |
| 12-20 16:25 | JRA 09 / 12R | 未ロック | ― | ― | ― |
| 12-20 16:35 | NAR 31 / 3R | 未ロック | ― | ― | ― |
| 12-20 17:05 | NAR 31 / 4R | 未ロック | ― | ― | ― |
| 12-20 17:40 | NAR 31 / 5R | 未ロック | ― | ― | ― |
| 12-20 18:05 | NAR 32 / 6R | 未ロック | ― | ― | ― |
| 12-20 18:15 | NAR 31 / 6R | 未ロック | ― | ― | ― |
| 12-20 18:50 | NAR 31 / 7R | 未ロック | ― | ― | ― |
| 12-20 19:20 | NAR 31 / 8R | 未ロック | ― | ― | ― |
| 12-20 19:50 | NAR 31 / 9R | 未ロック | ― | ― | ― |
| 12-20 20:20 | NAR 31 / 10R | 未ロック | ― | ― | ― |
| 12-20 20:50 | NAR 31 / 11R | 未ロック | ― | ― | ― |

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
| NAR | baseline | S1_equal_5types | 85 | 0.0% | 62.4% | 34.1% | 850000 | 0 | 576790 | -273210 | -32.1%（版混在・区間なし） | 288180 | 68.24 | -0.471 |
| NAR | baseline | S2_core_low_variance | 85 | 0.0% | 62.4% | 28.2% | 850000 | 0 | 572650 | -277350 | -32.6%（版混在・区間なし） | 291450 | 60.10 | -0.543 |
| NAR | baseline | S3_quinella_wide_focus | 85 | 0.0% | 54.1% | 25.9% | 850000 | 0 | 566460 | -283540 | -33.4%（版混在・区間なし） | 305120 | 85.04 | -0.392 |
| NAR | baseline | S4_trio_leverage | 85 | 0.0% | 62.4% | 34.1% | 850000 | 0 | 574900 | -275100 | -32.4%（版混在・区間なし） | 298700 | 66.77 | -0.485 |
| NAR | baseline | S5_adaptive_allocator | 85 | 0.0% | 54.1% | 31.8% | 850000 | 0 | 508210 | -341790 | -40.2%（版混在・区間なし） | 360590 | 78.57 | -0.512 |
| NAR | shadow | S1_equal_5types | 454 | 0.0% | 57.8% | 35.0% | 4540000 | 115600 | 2868880 | -1555520 | -35.2%（版混在・区間なし） | 1573180 | 89.54 | -0.392 |
| NAR | shadow | S2_core_low_variance | 454 | 0.0% | 57.8% | 29.6% | 4540000 | 113000 | 3150750 | -1276250 | -28.8%（版混在・区間なし） | 1333050 | 93.33 | -0.308 |
| NAR | shadow | S3_quinella_wide_focus | 454 | 0.0% | 48.3% | 27.3% | 4540000 | 122400 | 2716670 | -1700930 | -38.5%（版混在・区間なし） | 1773760 | 106.88 | -0.359 |
| NAR | shadow | S4_trio_leverage | 454 | 0.0% | 57.8% | 29.1% | 4540000 | 112000 | 3249540 | -1178460 | -26.6%（版混在・区間なし） | 1378100 | 127.51 | -0.208 |
| NAR | shadow | S5_adaptive_allocator | 454 | 0.0% | 48.8% | 24.2% | 4540000 | 119800 | 2854030 | -1566170 | -35.4%（版混在・区間なし） | 1600820 | 117.48 | -0.295 |
| TOTAL | baseline | S1_equal_5types | 85 | 0.0% | 62.4% | 34.1% | 850000 | 0 | 576790 | -273210 | -32.1%（版混在・区間なし） | 288180 | 68.24 | -0.471 |
| TOTAL | baseline | S2_core_low_variance | 85 | 0.0% | 62.4% | 28.2% | 850000 | 0 | 572650 | -277350 | -32.6%（版混在・区間なし） | 291450 | 60.10 | -0.543 |
| TOTAL | baseline | S3_quinella_wide_focus | 85 | 0.0% | 54.1% | 25.9% | 850000 | 0 | 566460 | -283540 | -33.4%（版混在・区間なし） | 305120 | 85.04 | -0.392 |
| TOTAL | baseline | S4_trio_leverage | 85 | 0.0% | 62.4% | 34.1% | 850000 | 0 | 574900 | -275100 | -32.4%（版混在・区間なし） | 298700 | 66.77 | -0.485 |
| TOTAL | baseline | S5_adaptive_allocator | 85 | 0.0% | 54.1% | 31.8% | 850000 | 0 | 508210 | -341790 | -40.2%（版混在・区間なし） | 360590 | 78.57 | -0.512 |
| TOTAL | shadow | S1_equal_5types | 490 | 0.0% | 56.6% | 33.2% | 4900000 | 115600 | 3192610 | -1591790 | -33.3%（版混在・区間なし） | 1630280 | 101.32 | -0.328 |
| TOTAL | shadow | S2_core_low_variance | 490 | 0.0% | 56.6% | 28.0% | 4900000 | 113000 | 3494550 | -1292450 | -27.0%（版混在・区間なし） | 1333050 | 98.56 | -0.273 |
| TOTAL | shadow | S3_quinella_wide_focus | 490 | 0.0% | 47.2% | 25.7% | 4900000 | 122400 | 3231330 | -1546270 | -32.4%（版混在・区間なし） | 1783520 | 153.65 | -0.210 |
| TOTAL | shadow | S4_trio_leverage | 490 | 0.0% | 54.7% | 27.6% | 4900000 | 112000 | 3305740 | -1482260 | -31.0%（版混在・区間なし） | 1482260 | 123.99 | -0.249 |
| TOTAL | shadow | S5_adaptive_allocator | 490 | 0.0% | 47.6% | 22.8% | 4900000 | 119800 | 3250770 | -1529430 | -32.0%（版混在・区間なし） | 1620890 | 135.67 | -0.231 |
| JRA | shadow | S6_equalized_win | 23 | 0.0% | 52.2% | 17.4% | 230000 | 0 | 238650 | 8650 | 3.8%（標本不足） | 70240 | 176.74 | 0.021 |
| NAR | baseline | S6_equalized_win | 77 | 0.0% | 85.7% | 64.9% | 770000 | 0 | 573140 | -196860 | -25.6%（標本不足） | 208440 | 49.79 | -0.513 |
| NAR | shadow | S6_equalized_win | 393 | 0.0% | 78.6% | 54.6% | 3930000 | 55800 | 2995050 | -879150 | -22.7%（版混在・区間なし） | 965130 | 81.42 | -0.280 |
| TOTAL | baseline | S6_equalized_win | 77 | 0.0% | 85.7% | 64.9% | 770000 | 0 | 573140 | -196860 | -25.6%（標本不足） | 208440 | 49.79 | -0.513 |
| TOTAL | shadow | S6_equalized_win | 416 | 0.0% | 77.1% | 52.6% | 4160000 | 55800 | 3233700 | -870500 | -21.2%（版混在・区間なし） | 965130 | 89.28 | -0.239 |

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
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v2 | S2_core_low_variance | 85 | 0.0% | 62.4% | 28.2% | 850000 | 0 | 572650 | -277350 | -32.6%（標本不足） | 291450 | 60.10 | -0.543 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v2 | S3_quinella_wide_focus | 85 | 0.0% | 54.1% | 25.9% | 850000 | 0 | 566460 | -283540 | -33.4%（標本不足） | 305120 | 85.04 | -0.392 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v2 | S4_trio_leverage | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v2 | S5_adaptive_allocator | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v3 | S1_equal_5types | 85 | 0.0% | 62.4% | 34.1% | 850000 | 0 | 576790 | -273210 | -32.1%（標本不足） | 288180 | 68.24 | -0.471 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v3 | S2_core_low_variance | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v3 | S3_quinella_wide_focus | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v3 | S4_trio_leverage | 85 | 0.0% | 62.4% | 34.1% | 850000 | 0 | 574900 | -275100 | -32.4%（標本不足） | 298700 | 66.77 | -0.485 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v3 | S5_adaptive_allocator | 85 | 0.0% | 54.1% | 31.8% | 850000 | 0 | 508210 | -341790 | -40.2%（標本不足） | 360590 | 78.57 | -0.512 |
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
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v2 | S2_core_low_variance | 85 | 0.0% | 48.2% | 29.4% | 850000 | 1500 | 490650 | -357850 | -42.2%（標本不足） | 357850 | 94.81 | -0.440 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v2 | S3_quinella_wide_focus | 85 | 0.0% | 36.5% | 25.9% | 850000 | 6200 | 314190 | -529610 | -62.8%（標本不足） | 529610 | 87.02 | -0.707 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v2 | S4_trio_leverage | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v2 | S5_adaptive_allocator | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v3 | S1_equal_5types | 85 | 0.0% | 48.2% | 35.3% | 850000 | 2800 | 402340 | -444860 | -52.5%（標本不足） | 444860 | 85.01 | -0.610 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v3 | S2_core_low_variance | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v3 | S3_quinella_wide_focus | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v3 | S4_trio_leverage | 85 | 0.0% | 48.2% | 30.6% | 850000 | 1000 | 488700 | -360300 | -42.4%（標本不足） | 360300 | 113.04 | -0.371 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v3 | S5_adaptive_allocator | 85 | 0.0% | 40.0% | 22.4% | 850000 | 4900 | 505710 | -339390 | -40.2%（標本不足） | 339390 | 161.62 | -0.221 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v2 | S1_equal_5types | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v2 | S2_core_low_variance | 85 | 0.0% | 62.4% | 28.2% | 850000 | 0 | 572650 | -277350 | -32.6%（標本不足） | 291450 | 60.10 | -0.543 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v2 | S3_quinella_wide_focus | 85 | 0.0% | 54.1% | 25.9% | 850000 | 0 | 566460 | -283540 | -33.4%（標本不足） | 305120 | 85.04 | -0.392 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v2 | S4_trio_leverage | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v2 | S5_adaptive_allocator | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v3 | S1_equal_5types | 85 | 0.0% | 62.4% | 34.1% | 850000 | 0 | 576790 | -273210 | -32.1%（標本不足） | 288180 | 68.24 | -0.471 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v3 | S2_core_low_variance | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v3 | S3_quinella_wide_focus | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v3 | S4_trio_leverage | 85 | 0.0% | 62.4% | 34.1% | 850000 | 0 | 574900 | -275100 | -32.4%（標本不足） | 298700 | 66.77 | -0.485 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v3 | S5_adaptive_allocator | 85 | 0.0% | 54.1% | 31.8% | 850000 | 0 | 508210 | -341790 | -40.2%（標本不足） | 360590 | 78.57 | -0.512 |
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
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v2 | S2_core_low_variance | 85 | 0.0% | 48.2% | 29.4% | 850000 | 1500 | 490650 | -357850 | -42.2%（標本不足） | 357850 | 94.81 | -0.440 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v2 | S3_quinella_wide_focus | 85 | 0.0% | 36.5% | 25.9% | 850000 | 6200 | 314190 | -529610 | -62.8%（標本不足） | 529610 | 87.02 | -0.707 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v2 | S4_trio_leverage | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v2 | S5_adaptive_allocator | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v3 | S1_equal_5types | 85 | 0.0% | 48.2% | 35.3% | 850000 | 2800 | 402340 | -444860 | -52.5%（標本不足） | 444860 | 85.01 | -0.610 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v3 | S2_core_low_variance | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v3 | S3_quinella_wide_focus | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v3 | S4_trio_leverage | 85 | 0.0% | 48.2% | 30.6% | 850000 | 1000 | 488700 | -360300 | -42.4%（標本不足） | 360300 | 113.04 | -0.371 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v3 | S5_adaptive_allocator | 85 | 0.0% | 40.0% | 22.4% | 850000 | 4900 | 505710 | -339390 | -40.2%（標本不足） | 339390 | 161.62 | -0.221 |
| JRA | shadow | race_relative_calibrated_v4 | win_odds_equalized_v1 | S6_equalized_win | 23 | 0.0% | 52.2% | 17.4% | 230000 | 0 | 238650 | 8650 | 3.8%（標本不足） | 70240 | 176.74 | 0.021 |
| NAR | baseline | race_relative_calibrated_v4 | win_odds_equalized_v1 | S6_equalized_win | 77 | 0.0% | 85.7% | 64.9% | 770000 | 0 | 573140 | -196860 | -25.6%（標本不足） | 208440 | 49.79 | -0.513 |
| NAR | shadow | race_relative_calibrated_v4 | win_odds_equalized_v1 | S6_equalized_win | 316 | 0.0% | 82.3% | 59.5% | 3160000 | 55200 | 2478050 | -626750 | -20.2%（-29.4%〜-9.6%） | 722020 | 84.72 | -0.240 |
| NAR | shadow | strong_logistic_c010_v2 | win_odds_equalized_v1 | S6_equalized_win | 77 | 0.0% | 63.6% | 35.1% | 770000 | 600 | 517000 | -252400 | -32.8%（標本不足） | 268450 | 65.96 | -0.496 |
| TOTAL | baseline | race_relative_calibrated_v4 | win_odds_equalized_v1 | S6_equalized_win | 77 | 0.0% | 85.7% | 64.9% | 770000 | 0 | 573140 | -196860 | -25.6%（標本不足） | 208440 | 49.79 | -0.513 |
| TOTAL | shadow | race_relative_calibrated_v4 | win_odds_equalized_v1 | S6_equalized_win | 339 | 0.0% | 80.2% | 56.6% | 3390000 | 55200 | 2716700 | -618100 | -18.5%（-28.0%〜-8.0%） | 722020 | 93.72 | -0.199 |
| TOTAL | shadow | strong_logistic_c010_v2 | win_odds_equalized_v1 | S6_equalized_win | 77 | 0.0% | 63.6% | 35.1% | 770000 | 600 | 517000 | -252400 | -32.8%（標本不足） | 268450 | 65.96 | -0.496 |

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
| NAR | uniform_or_flat | baseline | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 高エントロピー帯の全額配分で、ワイドと馬連の比率を次の別標本で比較する。 |
| NAR | uniform_or_flat | shadow | なし | mixed_cohorts | ― | モデル・配分版が混在するため合算は参考値 | モデルID・配分版別の同一レースで比較する。 |
| TOTAL | all | baseline | なし | mixed_cohorts | ― | モデル・配分版が混在するため合算は参考値 | モデルID・配分版別の同一レースで比較する。 |
| TOTAL | all | shadow | なし | mixed_cohorts | ― | モデル・配分版が混在するため合算は参考値 | モデルID・配分版別の同一レースで比較する。 |
| TOTAL | balanced | baseline | なし | mixed_cohorts | ― | モデル・配分版が混在するため合算は参考値 | モデルID・配分版別の同一レースで比較する。 |
| TOTAL | balanced | shadow | なし | mixed_cohorts | ― | モデル・配分版が混在するため合算は参考値 | モデルID・配分版別の同一レースで比較する。 |
| TOTAL | dominant | baseline | なし | mixed_cohorts | ― | モデル・配分版が混在するため合算は参考値 | モデルID・配分版別の同一レースで比較する。 |
| TOTAL | dominant | shadow | なし | mixed_cohorts | ― | モデル・配分版が混在するため合算は参考値 | モデルID・配分版別の同一レースで比較する。 |
| TOTAL | high_entropy | baseline | なし | mixed_cohorts | ― | モデル・配分版が混在するため合算は参考値 | モデルID・配分版別の同一レースで比較する。 |
| TOTAL | high_entropy | shadow | なし | mixed_cohorts | ― | モデル・配分版が混在するため合算は参考値 | モデルID・配分版別の同一レースで比較する。 |
| TOTAL | uniform_or_flat | baseline | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 高エントロピー帯の全額配分で、ワイドと馬連の比率を次の別標本で比較する。 |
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
| NAR | high_entropy | baseline | race_relative_calibrated_v4 | full_budget_v2 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 高エントロピー帯の全額配分で、ワイドと馬連の比率を次の別標本で比較する。 |
| NAR | high_entropy | baseline | race_relative_calibrated_v4 | full_budget_v3 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 高エントロピー帯の全額配分で、ワイドと馬連の比率を次の別標本で比較する。 |
| NAR | high_entropy | shadow | race_relative_calibrated_v4 | full_budget_v2 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 高エントロピー帯の全額配分で、ワイドと馬連の比率を次の別標本で比較する。 |
| NAR | high_entropy | shadow | race_relative_calibrated_v4 | full_budget_v3 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 高エントロピー帯の全額配分で、ワイドと馬連の比率を次の別標本で比較する。 |
| NAR | high_entropy | shadow | strong_logistic_c010_v2 | full_budget_v2 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 高エントロピー帯の全額配分で、ワイドと馬連の比率を次の別標本で比較する。 |
| NAR | high_entropy | shadow | strong_logistic_c010_v2 | full_budget_v3 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 高エントロピー帯の全額配分で、ワイドと馬連の比率を次の別標本で比較する。 |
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
| TOTAL | high_entropy | baseline | race_relative_calibrated_v4 | full_budget_v2 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 高エントロピー帯の全額配分で、ワイドと馬連の比率を次の別標本で比較する。 |
| TOTAL | high_entropy | baseline | race_relative_calibrated_v4 | full_budget_v3 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 高エントロピー帯の全額配分で、ワイドと馬連の比率を次の別標本で比較する。 |
| TOTAL | high_entropy | shadow | race_relative_calibrated_v4 | full_budget_v2 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 高エントロピー帯の全額配分で、ワイドと馬連の比率を次の別標本で比較する。 |
| TOTAL | high_entropy | shadow | race_relative_calibrated_v4 | full_budget_v3 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 高エントロピー帯の全額配分で、ワイドと馬連の比率を次の別標本で比較する。 |
| TOTAL | high_entropy | shadow | strong_logistic_c010_v2 | full_budget_v2 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 高エントロピー帯の全額配分で、ワイドと馬連の比率を次の別標本で比較する。 |
| TOTAL | high_entropy | shadow | strong_logistic_c010_v2 | full_budget_v3 | なし | insufficient_sample | ― | 同一5戦略で各30レース・8開催日以上の実質投資が必要 | 高エントロピー帯の全額配分で、ワイドと馬連の比率を次の別標本で比較する。 |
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
| NAR | baseline | race_relative_calibrated_v4 | 複勝 | 85 | 52 | 61.2% | 8500 | 0 | 6260 | -2240 | -26.4% | 2270 |
| NAR | baseline | race_relative_calibrated_v4 | 馬連 | 85 | 32 | 37.6% | 25500 | 0 | 19700 | -5800 | -22.7% | 7910 |
| NAR | baseline | race_relative_calibrated_v4 | 三連複 | 85 | 19 | 22.4% | 25500 | 100 | 14900 | -10500 | -41.3% | 15590 |
| NAR | baseline | race_relative_calibrated_v4 | ワイド | 85 | 39 | 45.9% | 17000 | 0 | 10350 | -6650 | -39.1% | 7180 |
| NAR | baseline | race_relative_calibrated_v4 | 単勝 | 85 | 24 | 28.2% | 8500 | 0 | 5220 | -3280 | -38.6% | 3750 |
| NAR | shadow | race_relative_calibrated_v4 | 複勝 | 369 | 213 | 59.5% | 36900 | 1100 | 29180 | -6620 | -18.5% | 7560 |
| NAR | shadow | race_relative_calibrated_v4 | 馬連 | 369 | 101 | 28.2% | 110700 | 3500 | 59990 | -47210 | -44.0% | 50860 |
| NAR | shadow | race_relative_calibrated_v4 | 三連複 | 369 | 65 | 18.2% | 110700 | 3800 | 61390 | -45510 | -42.6% | 45510 |
| NAR | shadow | race_relative_calibrated_v4 | ワイド | 369 | 146 | 40.8% | 73800 | 2300 | 52300 | -19200 | -26.9% | 22510 |
| NAR | shadow | race_relative_calibrated_v4 | 単勝 | 369 | 108 | 30.2% | 36900 | 1100 | 20830 | -14970 | -41.8% | 15140 |
| NAR | shadow | strong_logistic_c010_v2 | 複勝 | 85 | 40 | 47.1% | 8500 | 0 | 5900 | -2600 | -30.6% | 2600 |
| NAR | shadow | strong_logistic_c010_v2 | 馬連 | 85 | 11 | 12.9% | 25500 | 200 | 4550 | -20750 | -82.0% | 20750 |
| NAR | shadow | strong_logistic_c010_v2 | 三連複 | 85 | 5 | 5.9% | 25500 | 200 | 9620 | -15680 | -62.0% | 15680 |
| NAR | shadow | strong_logistic_c010_v2 | ワイド | 85 | 23 | 27.1% | 17000 | 100 | 9870 | -7030 | -41.6% | 7030 |
| NAR | shadow | strong_logistic_c010_v2 | 単勝 | 85 | 10 | 11.8% | 8500 | 0 | 2380 | -6120 | -72.0% | 6120 |
| TOTAL | baseline | race_relative_calibrated_v4 | 複勝 | 85 | 52 | 61.2% | 8500 | 0 | 6260 | -2240 | -26.4% | 2270 |
| TOTAL | baseline | race_relative_calibrated_v4 | 馬連 | 85 | 32 | 37.6% | 25500 | 0 | 19700 | -5800 | -22.7% | 7910 |
| TOTAL | baseline | race_relative_calibrated_v4 | 三連複 | 85 | 19 | 22.4% | 25500 | 100 | 14900 | -10500 | -41.3% | 15590 |
| TOTAL | baseline | race_relative_calibrated_v4 | ワイド | 85 | 39 | 45.9% | 17000 | 0 | 10350 | -6650 | -39.1% | 7180 |
| TOTAL | baseline | race_relative_calibrated_v4 | 単勝 | 85 | 24 | 28.2% | 8500 | 0 | 5220 | -3280 | -38.6% | 3750 |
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
| TOTAL | shadow | strong_logistic_c010_v2 | 複勝 | 85 | 40 | 47.1% | 8500 | 0 | 5900 | -2600 | -30.6% | 2600 |
| TOTAL | shadow | strong_logistic_c010_v2 | 馬連 | 85 | 11 | 12.9% | 25500 | 200 | 4550 | -20750 | -82.0% | 20750 |
| TOTAL | shadow | strong_logistic_c010_v2 | 三連複 | 85 | 5 | 5.9% | 25500 | 200 | 9620 | -15680 | -62.0% | 15680 |
| TOTAL | shadow | strong_logistic_c010_v2 | ワイド | 85 | 23 | 27.1% | 17000 | 100 | 9870 | -7030 | -41.6% | 7030 |
| TOTAL | shadow | strong_logistic_c010_v2 | 単勝 | 85 | 10 | 11.8% | 8500 | 0 | 2380 | -6120 | -72.0% | 6120 |

## 直近の精算（20レースまで）

| 発走 | レース | モデル | 戦略 | 印 | 確定上位 | 的中券種 | 投資 | 返還 | 払戻 | 純損益 |
|---|---|---|---|---|---|---|---|---|---|---|
| 12-17 20:50 | NAR nar-20261217-21-12 | race_relative_calibrated_v4 | S1_equal_5types | ◎3 ジーティーカイソク 31.0% / ○1 ハネダブライアン 17.5% / ▲11 ブルーオーシャン 13.7% / △7 クロームウルフ 6.8% / ★10 アイビーガオー 6.8% | 1着:11番／2着:14番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 20:50 | NAR nar-20261217-21-12 | race_relative_calibrated_v4 | S2_core_low_variance | ◎3 ジーティーカイソク 31.0% / ○1 ハネダブライアン 17.5% / ▲11 ブルーオーシャン 13.7% / △7 クロームウルフ 6.8% / ★10 アイビーガオー 6.8% | 1着:11番／2着:14番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 20:50 | NAR nar-20261217-21-12 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎3 ジーティーカイソク 31.0% / ○1 ハネダブライアン 17.5% / ▲11 ブルーオーシャン 13.7% / △7 クロームウルフ 6.8% / ★10 アイビーガオー 6.8% | 1着:11番／2着:14番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 20:50 | NAR nar-20261217-21-12 | race_relative_calibrated_v4 | S4_trio_leverage | ◎3 ジーティーカイソク 31.0% / ○1 ハネダブライアン 17.5% / ▲11 ブルーオーシャン 13.7% / △7 クロームウルフ 6.8% / ★10 アイビーガオー 6.8% | 1着:11番／2着:14番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 20:50 | NAR nar-20261217-21-12 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎3 ジーティーカイソク 31.0% / ○1 ハネダブライアン 17.5% / ▲11 ブルーオーシャン 13.7% / △7 クロームウルフ 6.8% / ★10 アイビーガオー 6.8% | 1着:11番／2着:14番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 20:50 | NAR nar-20261217-21-12 | race_relative_calibrated_v4 | S6_equalized_win | ◎3 ジーティーカイソク 31.0% / ○1 ハネダブライアン 17.5% / ▲11 ブルーオーシャン 13.7% / △7 クロームウルフ 6.8% / ★10 アイビーガオー 6.8% | 1着:11番／2着:14番／3着:2番 | 単勝 | 10000 | 0 | 14880 | 4880 |
| 12-17 20:50 | NAR nar-20261217-21-12 | strong_logistic_c010_v2 | S1_equal_5types | ◎3 ジーティーカイソク 16.0% / ○1 ハネダブライアン 11.6% / ▲5 ソリスレガーロ 8.6% / △11 ブルーオーシャン 7.8% / ★7 クロームウルフ 7.5% | 1着:11番／2着:14番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 20:50 | NAR nar-20261217-21-12 | strong_logistic_c010_v2 | S2_core_low_variance | ◎3 ジーティーカイソク 16.0% / ○1 ハネダブライアン 11.6% / ▲5 ソリスレガーロ 8.6% / △11 ブルーオーシャン 7.8% / ★7 クロームウルフ 7.5% | 1着:11番／2着:14番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 20:50 | NAR nar-20261217-21-12 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎3 ジーティーカイソク 16.0% / ○1 ハネダブライアン 11.6% / ▲5 ソリスレガーロ 8.6% / △11 ブルーオーシャン 7.8% / ★7 クロームウルフ 7.5% | 1着:11番／2着:14番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 20:50 | NAR nar-20261217-21-12 | strong_logistic_c010_v2 | S4_trio_leverage | ◎3 ジーティーカイソク 16.0% / ○1 ハネダブライアン 11.6% / ▲5 ソリスレガーロ 8.6% / △11 ブルーオーシャン 7.8% / ★7 クロームウルフ 7.5% | 1着:11番／2着:14番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 20:50 | NAR nar-20261217-21-12 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎3 ジーティーカイソク 16.0% / ○1 ハネダブライアン 11.6% / ▲5 ソリスレガーロ 8.6% / △11 ブルーオーシャン 7.8% / ★7 クロームウルフ 7.5% | 1着:11番／2着:14番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 20:50 | NAR nar-20261217-21-12 | strong_logistic_c010_v2 | S6_equalized_win | ◎3 ジーティーカイソク 16.0% / ○1 ハネダブライアン 11.6% / ▲5 ソリスレガーロ 8.6% / △11 ブルーオーシャン 7.8% / ★7 クロームウルフ 7.5% | 1着:11番／2着:14番／3着:2番 | 単勝 | 10000 | 0 | 15500 | 5500 |
| 12-17 20:10 | NAR nar-20261217-21-11 | race_relative_calibrated_v4 | S1_equal_5types | ◎3 レルアバド 41.9% / ○6 コスモギガンティア 21.1% / ▲4 リジン 8.4% / △7 ハナノウタゲ 7.9% / ★2 フィフティズ 6.1% | 1着:4番／2着:3番／3着:5番 | 複勝／馬連／ワイド | 10000 | 0 | 20990 | 10990 |
| 12-17 20:10 | NAR nar-20261217-21-11 | race_relative_calibrated_v4 | S2_core_low_variance | ◎3 レルアバド 41.9% / ○6 コスモギガンティア 21.1% / ▲4 リジン 8.4% / △7 ハナノウタゲ 7.9% / ★2 フィフティズ 6.1% | 1着:4番／2着:3番／3着:5番 | 複勝／ワイド | 10000 | 0 | 13150 | 3150 |
| 12-17 20:10 | NAR nar-20261217-21-11 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎3 レルアバド 41.9% / ○6 コスモギガンティア 21.1% / ▲4 リジン 8.4% / △7 ハナノウタゲ 7.9% / ★2 フィフティズ 6.1% | 1着:4番／2着:3番／3着:5番 | 馬連／ワイド | 10000 | 0 | 19830 | 9830 |
| 12-17 20:10 | NAR nar-20261217-21-11 | race_relative_calibrated_v4 | S4_trio_leverage | ◎3 レルアバド 41.9% / ○6 コスモギガンティア 21.1% / ▲4 リジン 8.4% / △7 ハナノウタゲ 7.9% / ★2 フィフティズ 6.1% | 1着:4番／2着:3番／3着:5番 | 複勝／ワイド | 10000 | 0 | 9700 | -300 |
| 12-17 20:10 | NAR nar-20261217-21-11 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎3 レルアバド 41.9% / ○6 コスモギガンティア 21.1% / ▲4 リジン 8.4% / △7 ハナノウタゲ 7.9% / ★2 フィフティズ 6.1% | 1着:4番／2着:3番／3着:5番 | 馬連／複勝 | 10000 | 0 | 13440 | 3440 |
| 12-17 20:10 | NAR nar-20261217-21-11 | race_relative_calibrated_v4 | S6_equalized_win | ◎3 レルアバド 41.9% / ○6 コスモギガンティア 21.1% / ▲4 リジン 8.4% / △7 ハナノウタゲ 7.9% / ★2 フィフティズ 6.1% | 1着:4番／2着:3番／3着:5番 | 単勝 | 10000 | 0 | 12420 | 2420 |
| 12-17 20:10 | NAR nar-20261217-21-11 | strong_logistic_c010_v2 | S1_equal_5types | ◎6 コスモギガンティア 22.4% / ○3 レルアバド 19.9% / ▲4 リジン 11.9% / △9 ヒロシゲジャック 9.7% / ★8 カレンアルカンタラ 9.6% | 1着:4番／2着:3番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 20:10 | NAR nar-20261217-21-11 | strong_logistic_c010_v2 | S2_core_low_variance | ◎6 コスモギガンティア 22.4% / ○3 レルアバド 19.9% / ▲4 リジン 11.9% / △9 ヒロシゲジャック 9.7% / ★8 カレンアルカンタラ 9.6% | 1着:4番／2着:3番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 20:10 | NAR nar-20261217-21-11 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎6 コスモギガンティア 22.4% / ○3 レルアバド 19.9% / ▲4 リジン 11.9% / △9 ヒロシゲジャック 9.7% / ★8 カレンアルカンタラ 9.6% | 1着:4番／2着:3番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 20:10 | NAR nar-20261217-21-11 | strong_logistic_c010_v2 | S4_trio_leverage | ◎6 コスモギガンティア 22.4% / ○3 レルアバド 19.9% / ▲4 リジン 11.9% / △9 ヒロシゲジャック 9.7% / ★8 カレンアルカンタラ 9.6% | 1着:4番／2着:3番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 20:10 | NAR nar-20261217-21-11 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎6 コスモギガンティア 22.4% / ○3 レルアバド 19.9% / ▲4 リジン 11.9% / △9 ヒロシゲジャック 9.7% / ★8 カレンアルカンタラ 9.6% | 1着:4番／2着:3番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 20:10 | NAR nar-20261217-21-11 | strong_logistic_c010_v2 | S6_equalized_win | ◎6 コスモギガンティア 22.4% / ○3 レルアバド 19.9% / ▲4 リジン 11.9% / △9 ヒロシゲジャック 9.7% / ★8 カレンアルカンタラ 9.6% | 1着:4番／2着:3番／3着:5番 | 単勝 | 10000 | 0 | 13800 | 3800 |
| 12-17 19:30 | NAR nar-20261217-21-10 | race_relative_calibrated_v4 | S1_equal_5types | ◎5 ゴーゴーマンゴー 21.4% / ○8 ホッコームジカ 17.1% / ▲3 ルゼンチ 12.9% / △11 グリミスティ 9.4% / ★9 ユイノスレチガイ 7.6% | 1着:4番／2着:9番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 19:30 | NAR nar-20261217-21-10 | race_relative_calibrated_v4 | S2_core_low_variance | ◎5 ゴーゴーマンゴー 21.4% / ○8 ホッコームジカ 17.1% / ▲3 ルゼンチ 12.9% / △11 グリミスティ 9.4% / ★9 ユイノスレチガイ 7.6% | 1着:4番／2着:9番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 19:30 | NAR nar-20261217-21-10 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎5 ゴーゴーマンゴー 21.4% / ○8 ホッコームジカ 17.1% / ▲3 ルゼンチ 12.9% / △11 グリミスティ 9.4% / ★9 ユイノスレチガイ 7.6% | 1着:4番／2着:9番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 19:30 | NAR nar-20261217-21-10 | race_relative_calibrated_v4 | S4_trio_leverage | ◎5 ゴーゴーマンゴー 21.4% / ○8 ホッコームジカ 17.1% / ▲3 ルゼンチ 12.9% / △11 グリミスティ 9.4% / ★9 ユイノスレチガイ 7.6% | 1着:4番／2着:9番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 19:30 | NAR nar-20261217-21-10 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎5 ゴーゴーマンゴー 21.4% / ○8 ホッコームジカ 17.1% / ▲3 ルゼンチ 12.9% / △11 グリミスティ 9.4% / ★9 ユイノスレチガイ 7.6% | 1着:4番／2着:9番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 19:30 | NAR nar-20261217-21-10 | race_relative_calibrated_v4 | S6_equalized_win | ◎5 ゴーゴーマンゴー 21.4% / ○8 ホッコームジカ 17.1% / ▲3 ルゼンチ 12.9% / △11 グリミスティ 9.4% / ★9 ユイノスレチガイ 7.6% | 1着:4番／2着:9番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 19:30 | NAR nar-20261217-21-10 | strong_logistic_c010_v2 | S1_equal_5types | ◎7 タカノドリーム 13.9% / ○6 セイウンパイオニア 12.6% / ▲3 ルゼンチ 10.9% / △11 グリミスティ 8.7% / ★1 ドーサンドーサン 8.5% | 1着:4番／2着:9番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 19:30 | NAR nar-20261217-21-10 | strong_logistic_c010_v2 | S2_core_low_variance | ◎7 タカノドリーム 13.9% / ○6 セイウンパイオニア 12.6% / ▲3 ルゼンチ 10.9% / △11 グリミスティ 8.7% / ★1 ドーサンドーサン 8.5% | 1着:4番／2着:9番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 19:30 | NAR nar-20261217-21-10 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎7 タカノドリーム 13.9% / ○6 セイウンパイオニア 12.6% / ▲3 ルゼンチ 10.9% / △11 グリミスティ 8.7% / ★1 ドーサンドーサン 8.5% | 1着:4番／2着:9番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 19:30 | NAR nar-20261217-21-10 | strong_logistic_c010_v2 | S4_trio_leverage | ◎7 タカノドリーム 13.9% / ○6 セイウンパイオニア 12.6% / ▲3 ルゼンチ 10.9% / △11 グリミスティ 8.7% / ★1 ドーサンドーサン 8.5% | 1着:4番／2着:9番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 19:30 | NAR nar-20261217-21-10 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎7 タカノドリーム 13.9% / ○6 セイウンパイオニア 12.6% / ▲3 ルゼンチ 10.9% / △11 グリミスティ 8.7% / ★1 ドーサンドーサン 8.5% | 1着:4番／2着:9番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 19:30 | NAR nar-20261217-21-10 | strong_logistic_c010_v2 | S6_equalized_win | ◎7 タカノドリーム 13.9% / ○6 セイウンパイオニア 12.6% / ▲3 ルゼンチ 10.9% / △11 グリミスティ 8.7% / ★1 ドーサンドーサン 8.5% | 1着:4番／2着:9番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 18:55 | NAR nar-20261217-21-09 | race_relative_calibrated_v4 | S1_equal_5types | ◎3 ラモンパンサー 34.3% / ○7 ツブアン 22.6% / ▲1 グレートエスケープ 10.3% / △6 ソラニネガイヲ 9.9% / ★5 ムリムリカタツムリ 9.0% | 1着:6番／2着:4番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 18:55 | NAR nar-20261217-21-09 | race_relative_calibrated_v4 | S2_core_low_variance | ◎3 ラモンパンサー 34.3% / ○7 ツブアン 22.6% / ▲1 グレートエスケープ 10.3% / △6 ソラニネガイヲ 9.9% / ★5 ムリムリカタツムリ 9.0% | 1着:6番／2着:4番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 18:55 | NAR nar-20261217-21-09 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎3 ラモンパンサー 34.3% / ○7 ツブアン 22.6% / ▲1 グレートエスケープ 10.3% / △6 ソラニネガイヲ 9.9% / ★5 ムリムリカタツムリ 9.0% | 1着:6番／2着:4番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 18:55 | NAR nar-20261217-21-09 | race_relative_calibrated_v4 | S4_trio_leverage | ◎3 ラモンパンサー 34.3% / ○7 ツブアン 22.6% / ▲1 グレートエスケープ 10.3% / △6 ソラニネガイヲ 9.9% / ★5 ムリムリカタツムリ 9.0% | 1着:6番／2着:4番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 18:55 | NAR nar-20261217-21-09 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎3 ラモンパンサー 34.3% / ○7 ツブアン 22.6% / ▲1 グレートエスケープ 10.3% / △6 ソラニネガイヲ 9.9% / ★5 ムリムリカタツムリ 9.0% | 1着:6番／2着:4番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 18:55 | NAR nar-20261217-21-09 | race_relative_calibrated_v4 | S6_equalized_win | ◎3 ラモンパンサー 34.3% / ○7 ツブアン 22.6% / ▲1 グレートエスケープ 10.3% / △6 ソラニネガイヲ 9.9% / ★5 ムリムリカタツムリ 9.0% | 1着:6番／2着:4番／3着:7番 | 単勝 | 10000 | 0 | 7560 | -2440 |
| 12-17 18:55 | NAR nar-20261217-21-09 | strong_logistic_c010_v2 | S1_equal_5types | ◎5 ムリムリカタツムリ 24.6% / ○3 ラモンパンサー 21.0% / ▲7 ツブアン 14.3% / △6 ソラニネガイヲ 11.8% / ★1 グレートエスケープ 10.1% | 1着:6番／2着:4番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 18:55 | NAR nar-20261217-21-09 | strong_logistic_c010_v2 | S2_core_low_variance | ◎5 ムリムリカタツムリ 24.6% / ○3 ラモンパンサー 21.0% / ▲7 ツブアン 14.3% / △6 ソラニネガイヲ 11.8% / ★1 グレートエスケープ 10.1% | 1着:6番／2着:4番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 18:55 | NAR nar-20261217-21-09 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎5 ムリムリカタツムリ 24.6% / ○3 ラモンパンサー 21.0% / ▲7 ツブアン 14.3% / △6 ソラニネガイヲ 11.8% / ★1 グレートエスケープ 10.1% | 1着:6番／2着:4番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 18:55 | NAR nar-20261217-21-09 | strong_logistic_c010_v2 | S4_trio_leverage | ◎5 ムリムリカタツムリ 24.6% / ○3 ラモンパンサー 21.0% / ▲7 ツブアン 14.3% / △6 ソラニネガイヲ 11.8% / ★1 グレートエスケープ 10.1% | 1着:6番／2着:4番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 18:55 | NAR nar-20261217-21-09 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎5 ムリムリカタツムリ 24.6% / ○3 ラモンパンサー 21.0% / ▲7 ツブアン 14.3% / △6 ソラニネガイヲ 11.8% / ★1 グレートエスケープ 10.1% | 1着:6番／2着:4番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 18:55 | NAR nar-20261217-21-09 | strong_logistic_c010_v2 | S6_equalized_win | ◎5 ムリムリカタツムリ 24.6% / ○3 ラモンパンサー 21.0% / ▲7 ツブアン 14.3% / △6 ソラニネガイヲ 11.8% / ★1 グレートエスケープ 10.1% | 1着:6番／2着:4番／3着:7番 | 単勝 | 10000 | 0 | 7560 | -2440 |
| 12-17 18:25 | NAR nar-20261217-21-08 | race_relative_calibrated_v4 | S1_equal_5types | ◎8 サラサダンディー 29.3% / ○6 カルカンサン 12.1% / ▲5 アイビージーニー 11.0% / △2 マロンルピナス 10.6% / ★4 カレンメラメーラ 10.1% | 1着:8番／2着:4番／3着:3番 | 単勝／複勝 | 10000 | 0 | 5600 | -4400 |
| 12-17 18:25 | NAR nar-20261217-21-08 | race_relative_calibrated_v4 | S2_core_low_variance | ◎8 サラサダンディー 29.3% / ○6 カルカンサン 12.1% / ▲5 アイビージーニー 11.0% / △2 マロンルピナス 10.6% / ★4 カレンメラメーラ 10.1% | 1着:8番／2着:4番／3着:3番 | 複勝／単勝 | 10000 | 0 | 7600 | -2400 |
| 12-17 18:25 | NAR nar-20261217-21-08 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎8 サラサダンディー 29.3% / ○6 カルカンサン 12.1% / ▲5 アイビージーニー 11.0% / △2 マロンルピナス 10.6% / ★4 カレンメラメーラ 10.1% | 1着:8番／2着:4番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 18:25 | NAR nar-20261217-21-08 | race_relative_calibrated_v4 | S4_trio_leverage | ◎8 サラサダンディー 29.3% / ○6 カルカンサン 12.1% / ▲5 アイビージーニー 11.0% / △2 マロンルピナス 10.6% / ★4 カレンメラメーラ 10.1% | 1着:8番／2着:4番／3着:3番 | 単勝／複勝 | 10000 | 0 | 6600 | -3400 |
| 12-17 18:25 | NAR nar-20261217-21-08 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎8 サラサダンディー 29.3% / ○6 カルカンサン 12.1% / ▲5 アイビージーニー 11.0% / △2 マロンルピナス 10.6% / ★4 カレンメラメーラ 10.1% | 1着:8番／2着:4番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 18:25 | NAR nar-20261217-21-08 | race_relative_calibrated_v4 | S6_equalized_win | ◎8 サラサダンディー 29.3% / ○6 カルカンサン 12.1% / ▲5 アイビージーニー 11.0% / △2 マロンルピナス 10.6% / ★4 カレンメラメーラ 10.1% | 1着:8番／2着:4番／3着:3番 | 単勝 | 10000 | 0 | 8060 | -1940 |
| 12-17 18:25 | NAR nar-20261217-21-08 | strong_logistic_c010_v2 | S1_equal_5types | ◎11 ショックザワールド 14.0% / ○7 シナノフラッシュ 11.6% / ▲3 ベルレオーネ 10.2% / △6 カルカンサン 9.6% / ★5 アイビージーニー 9.4% | 1着:8番／2着:4番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 18:25 | NAR nar-20261217-21-08 | strong_logistic_c010_v2 | S2_core_low_variance | ◎11 ショックザワールド 14.0% / ○7 シナノフラッシュ 11.6% / ▲3 ベルレオーネ 10.2% / △6 カルカンサン 9.6% / ★5 アイビージーニー 9.4% | 1着:8番／2着:4番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 18:25 | NAR nar-20261217-21-08 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎11 ショックザワールド 14.0% / ○7 シナノフラッシュ 11.6% / ▲3 ベルレオーネ 10.2% / △6 カルカンサン 9.6% / ★5 アイビージーニー 9.4% | 1着:8番／2着:4番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 18:25 | NAR nar-20261217-21-08 | strong_logistic_c010_v2 | S4_trio_leverage | ◎11 ショックザワールド 14.0% / ○7 シナノフラッシュ 11.6% / ▲3 ベルレオーネ 10.2% / △6 カルカンサン 9.6% / ★5 アイビージーニー 9.4% | 1着:8番／2着:4番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 18:25 | NAR nar-20261217-21-08 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎11 ショックザワールド 14.0% / ○7 シナノフラッシュ 11.6% / ▲3 ベルレオーネ 10.2% / △6 カルカンサン 9.6% / ★5 アイビージーニー 9.4% | 1着:8番／2着:4番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 18:25 | NAR nar-20261217-21-08 | strong_logistic_c010_v2 | S6_equalized_win | ◎11 ショックザワールド 14.0% / ○7 シナノフラッシュ 11.6% / ▲3 ベルレオーネ 10.2% / △6 カルカンサン 9.6% / ★5 アイビージーニー 9.4% | 1着:8番／2着:4番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 17:55 | NAR nar-20261217-21-07 | race_relative_calibrated_v4 | S1_equal_5types | ◎8 パワポケウイング 20.9% / ○5 ギフテッドクィーン 16.5% / ▲1 ルージュフィーリア 15.9% / △10 ササキントモゴロウ 15.5% / ★3 ユイアングレイス 8.6% | 1着:3番／2着:1番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 17:55 | NAR nar-20261217-21-07 | race_relative_calibrated_v4 | S2_core_low_variance | ◎8 パワポケウイング 20.9% / ○5 ギフテッドクィーン 16.5% / ▲1 ルージュフィーリア 15.9% / △10 ササキントモゴロウ 15.5% / ★3 ユイアングレイス 8.6% | 1着:3番／2着:1番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 17:55 | NAR nar-20261217-21-07 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎8 パワポケウイング 20.9% / ○5 ギフテッドクィーン 16.5% / ▲1 ルージュフィーリア 15.9% / △10 ササキントモゴロウ 15.5% / ★3 ユイアングレイス 8.6% | 1着:3番／2着:1番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 17:55 | NAR nar-20261217-21-07 | race_relative_calibrated_v4 | S4_trio_leverage | ◎8 パワポケウイング 20.9% / ○5 ギフテッドクィーン 16.5% / ▲1 ルージュフィーリア 15.9% / △10 ササキントモゴロウ 15.5% / ★3 ユイアングレイス 8.6% | 1着:3番／2着:1番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 17:55 | NAR nar-20261217-21-07 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎8 パワポケウイング 20.9% / ○5 ギフテッドクィーン 16.5% / ▲1 ルージュフィーリア 15.9% / △10 ササキントモゴロウ 15.5% / ★3 ユイアングレイス 8.6% | 1着:3番／2着:1番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 17:55 | NAR nar-20261217-21-07 | race_relative_calibrated_v4 | S6_equalized_win | ◎8 パワポケウイング 20.9% / ○5 ギフテッドクィーン 16.5% / ▲1 ルージュフィーリア 15.9% / △10 ササキントモゴロウ 15.5% / ★3 ユイアングレイス 8.6% | 1着:3番／2着:1番／3着:5番 | 単勝 | 10000 | 0 | 14400 | 4400 |
| 12-17 17:55 | NAR nar-20261217-21-07 | strong_logistic_c010_v2 | S1_equal_5types | ◎10 ササキントモゴロウ 15.2% / ○8 パワポケウイング 13.6% / ▲4 アーサ 13.5% / △3 ユイアングレイス 12.9% / ★5 ギフテッドクィーン 12.0% | 1着:3番／2着:1番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 17:55 | NAR nar-20261217-21-07 | strong_logistic_c010_v2 | S2_core_low_variance | ◎10 ササキントモゴロウ 15.2% / ○8 パワポケウイング 13.6% / ▲4 アーサ 13.5% / △3 ユイアングレイス 12.9% / ★5 ギフテッドクィーン 12.0% | 1着:3番／2着:1番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 17:55 | NAR nar-20261217-21-07 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎10 ササキントモゴロウ 15.2% / ○8 パワポケウイング 13.6% / ▲4 アーサ 13.5% / △3 ユイアングレイス 12.9% / ★5 ギフテッドクィーン 12.0% | 1着:3番／2着:1番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 17:55 | NAR nar-20261217-21-07 | strong_logistic_c010_v2 | S4_trio_leverage | ◎10 ササキントモゴロウ 15.2% / ○8 パワポケウイング 13.6% / ▲4 アーサ 13.5% / △3 ユイアングレイス 12.9% / ★5 ギフテッドクィーン 12.0% | 1着:3番／2着:1番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 17:55 | NAR nar-20261217-21-07 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎10 ササキントモゴロウ 15.2% / ○8 パワポケウイング 13.6% / ▲4 アーサ 13.5% / △3 ユイアングレイス 12.9% / ★5 ギフテッドクィーン 12.0% | 1着:3番／2着:1番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 17:55 | NAR nar-20261217-21-07 | strong_logistic_c010_v2 | S6_equalized_win | ◎10 ササキントモゴロウ 15.2% / ○8 パワポケウイング 13.6% / ▲4 アーサ 13.5% / △3 ユイアングレイス 12.9% / ★5 ギフテッドクィーン 12.0% | 1着:3番／2着:1番／3着:5番 | 単勝 | 10000 | 0 | 21600 | 11600 |
| 12-17 17:25 | NAR nar-20261217-21-06 | race_relative_calibrated_v4 | S1_equal_5types | ◎6 フェイスカワサキ 25.1% / ○10 レイニングキング 13.4% / ▲7 クリノフローレンス 12.3% / △5 インフェルレーヴ 9.9% / ★4 アメリカンサンデー 8.0% | 1着:2番／2着:3番／3着:10番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 17:25 | NAR nar-20261217-21-06 | race_relative_calibrated_v4 | S2_core_low_variance | ◎6 フェイスカワサキ 25.1% / ○10 レイニングキング 13.4% / ▲7 クリノフローレンス 12.3% / △5 インフェルレーヴ 9.9% / ★4 アメリカンサンデー 8.0% | 1着:2番／2着:3番／3着:10番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 17:25 | NAR nar-20261217-21-06 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎6 フェイスカワサキ 25.1% / ○10 レイニングキング 13.4% / ▲7 クリノフローレンス 12.3% / △5 インフェルレーヴ 9.9% / ★4 アメリカンサンデー 8.0% | 1着:2番／2着:3番／3着:10番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 17:25 | NAR nar-20261217-21-06 | race_relative_calibrated_v4 | S4_trio_leverage | ◎6 フェイスカワサキ 25.1% / ○10 レイニングキング 13.4% / ▲7 クリノフローレンス 12.3% / △5 インフェルレーヴ 9.9% / ★4 アメリカンサンデー 8.0% | 1着:2番／2着:3番／3着:10番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 17:25 | NAR nar-20261217-21-06 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎6 フェイスカワサキ 25.1% / ○10 レイニングキング 13.4% / ▲7 クリノフローレンス 12.3% / △5 インフェルレーヴ 9.9% / ★4 アメリカンサンデー 8.0% | 1着:2番／2着:3番／3着:10番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 17:25 | NAR nar-20261217-21-06 | race_relative_calibrated_v4 | S6_equalized_win | ◎6 フェイスカワサキ 25.1% / ○10 レイニングキング 13.4% / ▲7 クリノフローレンス 12.3% / △5 インフェルレーヴ 9.9% / ★4 アメリカンサンデー 8.0% | 1着:2番／2着:3番／3着:10番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 17:25 | NAR nar-20261217-21-06 | strong_logistic_c010_v2 | S1_equal_5types | ◎6 フェイスカワサキ 13.8% / ○4 アメリカンサンデー 13.2% / ▲9 モメン 12.7% / △3 スナオナキモチ 10.0% / ★5 インフェルレーヴ 9.6% | 1着:2番／2着:3番／3着:10番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 17:25 | NAR nar-20261217-21-06 | strong_logistic_c010_v2 | S2_core_low_variance | ◎6 フェイスカワサキ 13.8% / ○4 アメリカンサンデー 13.2% / ▲9 モメン 12.7% / △3 スナオナキモチ 10.0% / ★5 インフェルレーヴ 9.6% | 1着:2番／2着:3番／3着:10番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 17:25 | NAR nar-20261217-21-06 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎6 フェイスカワサキ 13.8% / ○4 アメリカンサンデー 13.2% / ▲9 モメン 12.7% / △3 スナオナキモチ 10.0% / ★5 インフェルレーヴ 9.6% | 1着:2番／2着:3番／3着:10番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 17:25 | NAR nar-20261217-21-06 | strong_logistic_c010_v2 | S4_trio_leverage | ◎6 フェイスカワサキ 13.8% / ○4 アメリカンサンデー 13.2% / ▲9 モメン 12.7% / △3 スナオナキモチ 10.0% / ★5 インフェルレーヴ 9.6% | 1着:2番／2着:3番／3着:10番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 17:25 | NAR nar-20261217-21-06 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎6 フェイスカワサキ 13.8% / ○4 アメリカンサンデー 13.2% / ▲9 モメン 12.7% / △3 スナオナキモチ 10.0% / ★5 インフェルレーヴ 9.6% | 1着:2番／2着:3番／3着:10番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 17:25 | NAR nar-20261217-21-06 | strong_logistic_c010_v2 | S6_equalized_win | ◎6 フェイスカワサキ 13.8% / ○4 アメリカンサンデー 13.2% / ▲9 モメン 12.7% / △3 スナオナキモチ 10.0% / ★5 インフェルレーヴ 9.6% | 1着:2番／2着:3番／3着:10番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 16:55 | NAR nar-20261217-21-05 | race_relative_calibrated_v4 | S1_equal_5types | ◎7 モコモコ 20.1% / ○4 ゴットランド 18.5% / ▲5 ブラックトルマリン 13.2% / △11 アマモト 10.6% / ★10 マッセダムール 10.4% | 1着:7番／2着:8番／3着:4番 | 単勝／複勝／ワイド | 10000 | 0 | 12450 | 2450 |
| 12-17 16:55 | NAR nar-20261217-21-05 | race_relative_calibrated_v4 | S2_core_low_variance | ◎7 モコモコ 20.1% / ○4 ゴットランド 18.5% / ▲5 ブラックトルマリン 13.2% / △11 アマモト 10.6% / ★10 マッセダムール 10.4% | 1着:7番／2着:8番／3着:4番 | 複勝／単勝／ワイド | 10000 | 0 | 14850 | 4850 |
| 12-17 16:55 | NAR nar-20261217-21-05 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎7 モコモコ 20.1% / ○4 ゴットランド 18.5% / ▲5 ブラックトルマリン 13.2% / △11 アマモト 10.6% / ★10 マッセダムール 10.4% | 1着:7番／2着:8番／3着:4番 | ワイド | 10000 | 0 | 5980 | -4020 |
| 12-17 16:55 | NAR nar-20261217-21-05 | race_relative_calibrated_v4 | S4_trio_leverage | ◎7 モコモコ 20.1% / ○4 ゴットランド 18.5% / ▲5 ブラックトルマリン 13.2% / △11 アマモト 10.6% / ★10 マッセダムール 10.4% | 1着:7番／2着:8番／3着:4番 | 単勝／複勝／ワイド | 10000 | 0 | 17100 | 7100 |
| 12-17 16:55 | NAR nar-20261217-21-05 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎7 モコモコ 20.1% / ○4 ゴットランド 18.5% / ▲5 ブラックトルマリン 13.2% / △11 アマモト 10.6% / ★10 マッセダムール 10.4% | 1着:7番／2着:8番／3着:4番 | ワイド | 10000 | 0 | 10580 | 580 |
| 12-17 16:55 | NAR nar-20261217-21-05 | race_relative_calibrated_v4 | S6_equalized_win | ◎7 モコモコ 20.1% / ○4 ゴットランド 18.5% / ▲5 ブラックトルマリン 13.2% / △11 アマモト 10.6% / ★10 マッセダムール 10.4% | 1着:7番／2着:8番／3着:4番 | 単勝 | 10000 | 0 | 9180 | -820 |
| 12-17 16:55 | NAR nar-20261217-21-05 | strong_logistic_c010_v2 | S1_equal_5types | ◎10 マッセダムール 17.2% / ○4 ゴットランド 15.2% / ▲5 ブラックトルマリン 14.2% / △11 アマモト 9.9% / ★2 ルージュアマリア 9.3% | 1着:7番／2着:8番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 16:55 | NAR nar-20261217-21-05 | strong_logistic_c010_v2 | S2_core_low_variance | ◎10 マッセダムール 17.2% / ○4 ゴットランド 15.2% / ▲5 ブラックトルマリン 14.2% / △11 アマモト 9.9% / ★2 ルージュアマリア 9.3% | 1着:7番／2着:8番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 16:55 | NAR nar-20261217-21-05 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎10 マッセダムール 17.2% / ○4 ゴットランド 15.2% / ▲5 ブラックトルマリン 14.2% / △11 アマモト 9.9% / ★2 ルージュアマリア 9.3% | 1着:7番／2着:8番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 16:55 | NAR nar-20261217-21-05 | strong_logistic_c010_v2 | S4_trio_leverage | ◎10 マッセダムール 17.2% / ○4 ゴットランド 15.2% / ▲5 ブラックトルマリン 14.2% / △11 アマモト 9.9% / ★2 ルージュアマリア 9.3% | 1着:7番／2着:8番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 16:55 | NAR nar-20261217-21-05 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎10 マッセダムール 17.2% / ○4 ゴットランド 15.2% / ▲5 ブラックトルマリン 14.2% / △11 アマモト 9.9% / ★2 ルージュアマリア 9.3% | 1着:7番／2着:8番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 16:55 | NAR nar-20261217-21-05 | strong_logistic_c010_v2 | S6_equalized_win | ◎10 マッセダムール 17.2% / ○4 ゴットランド 15.2% / ▲5 ブラックトルマリン 14.2% / △11 アマモト 9.9% / ★2 ルージュアマリア 9.3% | 1着:7番／2着:8番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 16:40 | NAR nar-20261217-27-12 | race_relative_calibrated_v4 | S1_equal_5types | ◎1 ホウオウファラオ 25.6% / ○12 スナークホクサイ 15.9% / ▲9 エムザックドリーム 12.1% / △7 ウェンロック 8.5% / ★11 ジュラトリー 6.8% | 1着:1番／2着:5番／3着:2番 | 単勝／複勝 | 10000 | 0 | 6800 | -3200 |
| 12-17 16:40 | NAR nar-20261217-27-12 | race_relative_calibrated_v4 | S2_core_low_variance | ◎1 ホウオウファラオ 25.6% / ○12 スナークホクサイ 15.9% / ▲9 エムザックドリーム 12.1% / △7 ウェンロック 8.5% / ★11 ジュラトリー 6.8% | 1着:1番／2着:5番／3着:2番 | 複勝／単勝 | 10000 | 0 | 9200 | -800 |
| 12-17 16:40 | NAR nar-20261217-27-12 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎1 ホウオウファラオ 25.6% / ○12 スナークホクサイ 15.9% / ▲9 エムザックドリーム 12.1% / △7 ウェンロック 8.5% / ★11 ジュラトリー 6.8% | 1着:1番／2着:5番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 16:40 | NAR nar-20261217-27-12 | race_relative_calibrated_v4 | S4_trio_leverage | ◎1 ホウオウファラオ 25.6% / ○12 スナークホクサイ 15.9% / ▲9 エムザックドリーム 12.1% / △7 ウェンロック 8.5% / ★11 ジュラトリー 6.8% | 1着:1番／2着:5番／3着:2番 | 単勝／複勝 | 10000 | 0 | 8000 | -2000 |
| 12-17 16:40 | NAR nar-20261217-27-12 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎1 ホウオウファラオ 25.6% / ○12 スナークホクサイ 15.9% / ▲9 エムザックドリーム 12.1% / △7 ウェンロック 8.5% / ★11 ジュラトリー 6.8% | 1着:1番／2着:5番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 16:40 | NAR nar-20261217-27-12 | race_relative_calibrated_v4 | S6_equalized_win | ◎1 ホウオウファラオ 25.6% / ○12 スナークホクサイ 15.9% / ▲9 エムザックドリーム 12.1% / △7 ウェンロック 8.5% / ★11 ジュラトリー 6.8% | 1着:1番／2着:5番／3着:2番 | 単勝 | 10000 | 0 | 9120 | -880 |
| 12-17 16:40 | NAR nar-20261217-27-12 | strong_logistic_c010_v2 | S1_equal_5types | ◎1 ホウオウファラオ 16.5% / ○3 テイムキッド 11.4% / ▲7 ウェンロック 10.8% / △5 シギーコルエンド 9.8% / ★11 ジュラトリー 9.3% | 1着:1番／2着:5番／3着:2番 | 単勝／複勝／馬連 | 10000 | 0 | 9860 | -140 |
| 12-17 16:40 | NAR nar-20261217-27-12 | strong_logistic_c010_v2 | S2_core_low_variance | ◎1 ホウオウファラオ 16.5% / ○3 テイムキッド 11.4% / ▲7 ウェンロック 10.8% / △5 シギーコルエンド 9.8% / ★11 ジュラトリー 9.3% | 1着:1番／2着:5番／3着:2番 | 複勝／単勝 | 10000 | 0 | 9200 | -800 |
| 12-17 16:40 | NAR nar-20261217-27-12 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎1 ホウオウファラオ 16.5% / ○3 テイムキッド 11.4% / ▲7 ウェンロック 10.8% / △5 シギーコルエンド 9.8% / ★11 ジュラトリー 9.3% | 1着:1番／2着:5番／3着:2番 | 馬連／ワイド | 10000 | 0 | 11630 | 1630 |
| 12-17 16:40 | NAR nar-20261217-27-12 | strong_logistic_c010_v2 | S4_trio_leverage | ◎1 ホウオウファラオ 16.5% / ○3 テイムキッド 11.4% / ▲7 ウェンロック 10.8% / △5 シギーコルエンド 9.8% / ★11 ジュラトリー 9.3% | 1着:1番／2着:5番／3着:2番 | 単勝／複勝 | 10000 | 0 | 8000 | -2000 |
| 12-17 16:40 | NAR nar-20261217-27-12 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎1 ホウオウファラオ 16.5% / ○3 テイムキッド 11.4% / ▲7 ウェンロック 10.8% / △5 シギーコルエンド 9.8% / ★11 ジュラトリー 9.3% | 1着:1番／2着:5番／3着:2番 | 馬連 | 10000 | 0 | 3060 | -6940 |
| 12-17 16:40 | NAR nar-20261217-27-12 | strong_logistic_c010_v2 | S6_equalized_win | ◎1 ホウオウファラオ 16.5% / ○3 テイムキッド 11.4% / ▲7 ウェンロック 10.8% / △5 シギーコルエンド 9.8% / ★11 ジュラトリー 9.3% | 1着:1番／2着:5番／3着:2番 | 単勝 | 10000 | 0 | 10400 | 400 |
| 12-17 16:25 | NAR nar-20261217-21-04 | race_relative_calibrated_v4 | S1_equal_5types | ◎6 ドンレミラピュセル 32.5% / ○9 スカイハピネス 20.8% / ▲10 シュクルリー 15.1% / △11 ラップサイディング 6.7% / ★5 シアワセカプチーノ 5.8% | 1着:6番／2着:10番／3着:9番 | 単勝／複勝／馬連／ワイド | 10000 | 0 | 16290 | 6290 |
| 12-17 16:25 | NAR nar-20261217-21-04 | race_relative_calibrated_v4 | S2_core_low_variance | ◎6 ドンレミラピュセル 32.5% / ○9 スカイハピネス 20.8% / ▲10 シュクルリー 15.1% / △11 ラップサイディング 6.7% / ★5 シアワセカプチーノ 5.8% | 1着:6番／2着:10番／3着:9番 | 複勝／単勝／ワイド | 10000 | 0 | 17300 | 7300 |
| 12-17 16:25 | NAR nar-20261217-21-04 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎6 ドンレミラピュセル 32.5% / ○9 スカイハピネス 20.8% / ▲10 シュクルリー 15.1% / △11 ラップサイディング 6.7% / ★5 シアワセカプチーノ 5.8% | 1着:6番／2着:10番／3着:9番 | 馬連／ワイド | 10000 | 0 | 14980 | 4980 |
| 12-17 16:25 | NAR nar-20261217-21-04 | race_relative_calibrated_v4 | S4_trio_leverage | ◎6 ドンレミラピュセル 32.5% / ○9 スカイハピネス 20.8% / ▲10 シュクルリー 15.1% / △11 ラップサイディング 6.7% / ★5 シアワセカプチーノ 5.8% | 1着:6番／2着:10番／3着:9番 | 単勝／複勝／ワイド | 10000 | 0 | 20600 | 10600 |
| 12-17 16:25 | NAR nar-20261217-21-04 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎6 ドンレミラピュセル 32.5% / ○9 スカイハピネス 20.8% / ▲10 シュクルリー 15.1% / △11 ラップサイディング 6.7% / ★5 シアワセカプチーノ 5.8% | 1着:6番／2着:10番／3着:9番 | ワイド／馬連 | 10000 | 0 | 14980 | 4980 |
| 12-17 16:25 | NAR nar-20261217-21-04 | race_relative_calibrated_v4 | S6_equalized_win | ◎6 ドンレミラピュセル 32.5% / ○9 スカイハピネス 20.8% / ▲10 シュクルリー 15.1% / △11 ラップサイディング 6.7% / ★5 シアワセカプチーノ 5.8% | 1着:6番／2着:10番／3着:9番 | 単勝 | 10000 | 0 | 9200 | -800 |
| 12-17 16:25 | NAR nar-20261217-21-04 | strong_logistic_c010_v2 | S1_equal_5types | ◎6 ドンレミラピュセル 14.0% / ○8 マッドチェイサー 12.7% / ▲10 シュクルリー 12.5% / △9 スカイハピネス 9.2% / ★5 シアワセカプチーノ 8.9% | 1着:6番／2着:10番／3着:9番 | 単勝／複勝／馬連／ワイド | 10000 | 0 | 11190 | 1190 |
| 12-17 16:25 | NAR nar-20261217-21-04 | strong_logistic_c010_v2 | S2_core_low_variance | ◎6 ドンレミラピュセル 14.0% / ○8 マッドチェイサー 12.7% / ▲10 シュクルリー 12.5% / △9 スカイハピネス 9.2% / ★5 シアワセカプチーノ 8.9% | 1着:6番／2着:10番／3着:9番 | 複勝／単勝／ワイド | 10000 | 0 | 12200 | 2200 |
| 12-17 16:25 | NAR nar-20261217-21-04 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎6 ドンレミラピュセル 14.0% / ○8 マッドチェイサー 12.7% / ▲10 シュクルリー 12.5% / △9 スカイハピネス 9.2% / ★5 シアワセカプチーノ 8.9% | 1着:6番／2着:10番／3着:9番 | 馬連／ワイド | 10000 | 0 | 11070 | 1070 |
| 12-17 16:25 | NAR nar-20261217-21-04 | strong_logistic_c010_v2 | S4_trio_leverage | ◎6 ドンレミラピュセル 14.0% / ○8 マッドチェイサー 12.7% / ▲10 シュクルリー 12.5% / △9 スカイハピネス 9.2% / ★5 シアワセカプチーノ 8.9% | 1着:6番／2着:10番／3着:9番 | 単勝／複勝／ワイド | 10000 | 0 | 10400 | 400 |
| 12-17 16:25 | NAR nar-20261217-21-04 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎6 ドンレミラピュセル 14.0% / ○8 マッドチェイサー 12.7% / ▲10 シュクルリー 12.5% / △9 スカイハピネス 9.2% / ★5 シアワセカプチーノ 8.9% | 1着:6番／2着:10番／3着:9番 | 複勝／ワイド／単勝 | 10000 | 0 | 11000 | 1000 |
| 12-17 16:25 | NAR nar-20261217-21-04 | strong_logistic_c010_v2 | S6_equalized_win | ◎6 ドンレミラピュセル 14.0% / ○8 マッドチェイサー 12.7% / ▲10 シュクルリー 12.5% / △9 スカイハピネス 9.2% / ★5 シアワセカプチーノ 8.9% | 1着:6番／2着:10番／3着:9番 | 単勝 | 10000 | 0 | 9200 | -800 |
| 12-17 16:15 | NAR nar-20261217-23-11 | race_relative_calibrated_v4 | S1_equal_5types | ◎4 ワナカ 29.9% / ○8 トゥレイス 26.4% / ▲9 エイシンディアマン 21.6% / △3 パレットフレイバー 7.9% / ★5 ファセット 3.9% | 1着:3番／2着:8番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 16:15 | NAR nar-20261217-23-11 | race_relative_calibrated_v4 | S2_core_low_variance | ◎4 ワナカ 29.9% / ○8 トゥレイス 26.4% / ▲9 エイシンディアマン 21.6% / △3 パレットフレイバー 7.9% / ★5 ファセット 3.9% | 1着:3番／2着:8番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 16:15 | NAR nar-20261217-23-11 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎4 ワナカ 29.9% / ○8 トゥレイス 26.4% / ▲9 エイシンディアマン 21.6% / △3 パレットフレイバー 7.9% / ★5 ファセット 3.9% | 1着:3番／2着:8番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 16:15 | NAR nar-20261217-23-11 | race_relative_calibrated_v4 | S4_trio_leverage | ◎4 ワナカ 29.9% / ○8 トゥレイス 26.4% / ▲9 エイシンディアマン 21.6% / △3 パレットフレイバー 7.9% / ★5 ファセット 3.9% | 1着:3番／2着:8番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 16:15 | NAR nar-20261217-23-11 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎4 ワナカ 29.9% / ○8 トゥレイス 26.4% / ▲9 エイシンディアマン 21.6% / △3 パレットフレイバー 7.9% / ★5 ファセット 3.9% | 1着:3番／2着:8番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 16:15 | NAR nar-20261217-23-11 | race_relative_calibrated_v4 | S6_equalized_win | ◎4 ワナカ 29.9% / ○8 トゥレイス 26.4% / ▲9 エイシンディアマン 21.6% / △3 パレットフレイバー 7.9% / ★5 ファセット 3.9% | 1着:3番／2着:8番／3着:7番 | 単勝 | 10000 | 0 | 3960 | -6040 |
| 12-17 16:15 | NAR nar-20261217-23-11 | strong_logistic_c010_v2 | S1_equal_5types | ◎8 トゥレイス 18.1% / ○9 エイシンディアマン 17.2% / ▲3 パレットフレイバー 15.8% / △4 ワナカ 13.3% / ★6 シャンドゥルン 9.2% | 1着:3番／2着:8番／3着:7番 | 複勝／馬連／ワイド | 10000 | 0 | 8570 | -1430 |
| 12-17 16:15 | NAR nar-20261217-23-11 | strong_logistic_c010_v2 | S2_core_low_variance | ◎8 トゥレイス 18.1% / ○9 エイシンディアマン 17.2% / ▲3 パレットフレイバー 15.8% / △4 ワナカ 13.3% / ★6 シャンドゥルン 9.2% | 1着:3番／2着:8番／3着:7番 | 複勝／ワイド | 10000 | 0 | 9150 | -850 |
| 12-17 16:15 | NAR nar-20261217-23-11 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎8 トゥレイス 18.1% / ○9 エイシンディアマン 17.2% / ▲3 パレットフレイバー 15.8% / △4 ワナカ 13.3% / ★6 シャンドゥルン 9.2% | 1着:3番／2着:8番／3着:7番 | 馬連／ワイド | 10000 | 0 | 7840 | -2160 |
| 12-17 16:15 | NAR nar-20261217-23-11 | strong_logistic_c010_v2 | S4_trio_leverage | ◎8 トゥレイス 18.1% / ○9 エイシンディアマン 17.2% / ▲3 パレットフレイバー 15.8% / △4 ワナカ 13.3% / ★6 シャンドゥルン 9.2% | 1着:3番／2着:8番／3着:7番 | 複勝／ワイド | 10000 | 0 | 6900 | -3100 |
| 12-17 16:15 | NAR nar-20261217-23-11 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎8 トゥレイス 18.1% / ○9 エイシンディアマン 17.2% / ▲3 パレットフレイバー 15.8% / △4 ワナカ 13.3% / ★6 シャンドゥルン 9.2% | 1着:3番／2着:8番／3着:7番 | 複勝／ワイド | 10000 | 0 | 10140 | 140 |
| 12-17 16:15 | NAR nar-20261217-23-11 | strong_logistic_c010_v2 | S6_equalized_win | ◎8 トゥレイス 18.1% / ○9 エイシンディアマン 17.2% / ▲3 パレットフレイバー 15.8% / △4 ワナカ 13.3% / ★6 シャンドゥルン 9.2% | 1着:3番／2着:8番／3着:7番 | 単勝 | 10000 | 0 | 3960 | -6040 |
| 12-17 16:05 | NAR nar-20261217-27-11 | race_relative_calibrated_v4 | S1_equal_5types | ◎5 アングレ 39.0% / ○2 ボンズドゥッカ 19.1% / ▲10 マイネルアラウダ 14.8% / △3 シェナマックス 9.8% / ★7 フセノオーロラ 6.8% | 1着:3番／2着:2番／3着:5番 | 複勝／ワイド | 10000 | 0 | 4800 | -5200 |
| 12-17 16:05 | NAR nar-20261217-27-11 | race_relative_calibrated_v4 | S2_core_low_variance | ◎5 アングレ 39.0% / ○2 ボンズドゥッカ 19.1% / ▲10 マイネルアラウダ 14.8% / △3 シェナマックス 9.8% / ★7 フセノオーロラ 6.8% | 1着:3番／2着:2番／3着:5番 | 複勝／ワイド | 10000 | 0 | 6800 | -3200 |
| 12-17 16:05 | NAR nar-20261217-27-11 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎5 アングレ 39.0% / ○2 ボンズドゥッカ 19.1% / ▲10 マイネルアラウダ 14.8% / △3 シェナマックス 9.8% / ★7 フセノオーロラ 6.8% | 1着:3番／2着:2番／3着:5番 | ワイド | 10000 | 0 | 6500 | -3500 |
| 12-17 16:05 | NAR nar-20261217-27-11 | race_relative_calibrated_v4 | S4_trio_leverage | ◎5 アングレ 39.0% / ○2 ボンズドゥッカ 19.1% / ▲10 マイネルアラウダ 14.8% / △3 シェナマックス 9.8% / ★7 フセノオーロラ 6.8% | 1着:3番／2着:2番／3着:5番 | 複勝／ワイド | 10000 | 0 | 7600 | -2400 |
| 12-17 16:05 | NAR nar-20261217-27-11 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎5 アングレ 39.0% / ○2 ボンズドゥッカ 19.1% / ▲10 マイネルアラウダ 14.8% / △3 シェナマックス 9.8% / ★7 フセノオーロラ 6.8% | 1着:3番／2着:2番／3着:5番 | 複勝 | 10000 | 0 | 2000 | -8000 |
| 12-17 16:05 | NAR nar-20261217-27-11 | strong_logistic_c010_v2 | S1_equal_5types | ◎5 アングレ 19.6% / ○2 ボンズドゥッカ 14.5% / ▲10 マイネルアラウダ 12.5% / △11 プレジールミノル 8.5% / ★7 フセノオーロラ 7.8% | 1着:3番／2着:2番／3着:5番 | 複勝／ワイド | 10000 | 0 | 4800 | -5200 |
| 12-17 16:05 | NAR nar-20261217-27-11 | strong_logistic_c010_v2 | S2_core_low_variance | ◎5 アングレ 19.6% / ○2 ボンズドゥッカ 14.5% / ▲10 マイネルアラウダ 12.5% / △11 プレジールミノル 8.5% / ★7 フセノオーロラ 7.8% | 1着:3番／2着:2番／3着:5番 | 複勝／ワイド | 10000 | 0 | 6800 | -3200 |
| 12-17 16:05 | NAR nar-20261217-27-11 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎5 アングレ 19.6% / ○2 ボンズドゥッカ 14.5% / ▲10 マイネルアラウダ 12.5% / △11 プレジールミノル 8.5% / ★7 フセノオーロラ 7.8% | 1着:3番／2着:2番／3着:5番 | ワイド | 10000 | 0 | 2880 | -7120 |
| 12-17 16:05 | NAR nar-20261217-27-11 | strong_logistic_c010_v2 | S4_trio_leverage | ◎5 アングレ 19.6% / ○2 ボンズドゥッカ 14.5% / ▲10 マイネルアラウダ 12.5% / △11 プレジールミノル 8.5% / ★7 フセノオーロラ 7.8% | 1着:3番／2着:2番／3着:5番 | 複勝／ワイド | 10000 | 0 | 7600 | -2400 |
| 12-17 16:05 | NAR nar-20261217-27-11 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎5 アングレ 19.6% / ○2 ボンズドゥッカ 14.5% / ▲10 マイネルアラウダ 12.5% / △11 プレジールミノル 8.5% / ★7 フセノオーロラ 7.8% | 1着:3番／2着:2番／3着:5番 | ワイド | 10000 | 0 | 5160 | -4840 |
| 12-17 15:45 | NAR nar-20261217-21-03 | race_relative_calibrated_v4 | S1_equal_5types | ◎5 スマイルチェーン 23.8% / ○4 サウスフォーチュン 22.6% / ▲3 アマミコ 18.1% / △7 ファルヴェロ 12.0% / ★2 プレディレット 9.7% | 1着:5番／2着:2番／3着:3番 | 単勝／複勝／ワイド | 10000 | 0 | 10650 | 650 |
| 12-17 15:45 | NAR nar-20261217-21-03 | race_relative_calibrated_v4 | S2_core_low_variance | ◎5 スマイルチェーン 23.8% / ○4 サウスフォーチュン 22.6% / ▲3 アマミコ 18.1% / △7 ファルヴェロ 12.0% / ★2 プレディレット 9.7% | 1着:5番／2着:2番／3着:3番 | 複勝／単勝／ワイド | 10000 | 0 | 13250 | 3250 |
| 12-17 15:45 | NAR nar-20261217-21-03 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎5 スマイルチェーン 23.8% / ○4 サウスフォーチュン 22.6% / ▲3 アマミコ 18.1% / △7 ファルヴェロ 12.0% / ★2 プレディレット 9.7% | 1着:5番／2着:2番／3着:3番 | ワイド | 10000 | 0 | 3570 | -6430 |
| 12-17 15:45 | NAR nar-20261217-21-03 | race_relative_calibrated_v4 | S4_trio_leverage | ◎5 スマイルチェーン 23.8% / ○4 サウスフォーチュン 22.6% / ▲3 アマミコ 18.1% / △7 ファルヴェロ 12.0% / ★2 プレディレット 9.7% | 1着:5番／2着:2番／3着:3番 | 単勝／複勝／ワイド | 10000 | 0 | 11100 | 1100 |
| 12-17 15:45 | NAR nar-20261217-21-03 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎5 スマイルチェーン 23.8% / ○4 サウスフォーチュン 22.6% / ▲3 アマミコ 18.1% / △7 ファルヴェロ 12.0% / ★2 プレディレット 9.7% | 1着:5番／2着:2番／3着:3番 | ワイド | 10000 | 0 | 6290 | -3710 |
| 12-17 15:45 | NAR nar-20261217-21-03 | race_relative_calibrated_v4 | S6_equalized_win | ◎5 スマイルチェーン 23.8% / ○4 サウスフォーチュン 22.6% / ▲3 アマミコ 18.1% / △7 ファルヴェロ 12.0% / ★2 プレディレット 9.7% | 1着:5番／2着:2番／3着:3番 | 単勝 | 10000 | 0 | 6300 | -3700 |
| 12-17 15:45 | NAR nar-20261217-21-03 | strong_logistic_c010_v2 | S1_equal_5types | ◎4 サウスフォーチュン 21.9% / ○5 スマイルチェーン 15.2% / ▲7 ファルヴェロ 14.3% / △6 テルケンユミツバキ 13.9% / ★1 ベアブレーズ 13.8% | 1着:5番／2着:2番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 15:45 | NAR nar-20261217-21-03 | strong_logistic_c010_v2 | S2_core_low_variance | ◎4 サウスフォーチュン 21.9% / ○5 スマイルチェーン 15.2% / ▲7 ファルヴェロ 14.3% / △6 テルケンユミツバキ 13.9% / ★1 ベアブレーズ 13.8% | 1着:5番／2着:2番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 15:45 | NAR nar-20261217-21-03 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎4 サウスフォーチュン 21.9% / ○5 スマイルチェーン 15.2% / ▲7 ファルヴェロ 14.3% / △6 テルケンユミツバキ 13.9% / ★1 ベアブレーズ 13.8% | 1着:5番／2着:2番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 15:45 | NAR nar-20261217-21-03 | strong_logistic_c010_v2 | S4_trio_leverage | ◎4 サウスフォーチュン 21.9% / ○5 スマイルチェーン 15.2% / ▲7 ファルヴェロ 14.3% / △6 テルケンユミツバキ 13.9% / ★1 ベアブレーズ 13.8% | 1着:5番／2着:2番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 15:45 | NAR nar-20261217-21-03 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎4 サウスフォーチュン 21.9% / ○5 スマイルチェーン 15.2% / ▲7 ファルヴェロ 14.3% / △6 テルケンユミツバキ 13.9% / ★1 ベアブレーズ 13.8% | 1着:5番／2着:2番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 15:45 | NAR nar-20261217-21-03 | strong_logistic_c010_v2 | S6_equalized_win | ◎4 サウスフォーチュン 21.9% / ○5 スマイルチェーン 15.2% / ▲7 ファルヴェロ 14.3% / △6 テルケンユミツバキ 13.9% / ★1 ベアブレーズ 13.8% | 1着:5番／2着:2番／3着:3番 | 単勝 | 10000 | 0 | 9240 | -760 |
| 12-17 15:40 | NAR nar-20261217-23-10 | race_relative_calibrated_v4 | S1_equal_5types | ◎3 サラニキケン 29.7% / ○2 デアルーチェ 29.1% / ▲1 ハイエストランク 16.4% / △5 プエルタアスール 6.9% / ★6 モーモーレインボー 5.6% | 1着:4番／2着:7番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 15:40 | NAR nar-20261217-23-10 | race_relative_calibrated_v4 | S2_core_low_variance | ◎3 サラニキケン 29.7% / ○2 デアルーチェ 29.1% / ▲1 ハイエストランク 16.4% / △5 プエルタアスール 6.9% / ★6 モーモーレインボー 5.6% | 1着:4番／2着:7番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 15:40 | NAR nar-20261217-23-10 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎3 サラニキケン 29.7% / ○2 デアルーチェ 29.1% / ▲1 ハイエストランク 16.4% / △5 プエルタアスール 6.9% / ★6 モーモーレインボー 5.6% | 1着:4番／2着:7番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 15:40 | NAR nar-20261217-23-10 | race_relative_calibrated_v4 | S4_trio_leverage | ◎3 サラニキケン 29.7% / ○2 デアルーチェ 29.1% / ▲1 ハイエストランク 16.4% / △5 プエルタアスール 6.9% / ★6 モーモーレインボー 5.6% | 1着:4番／2着:7番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 15:40 | NAR nar-20261217-23-10 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎3 サラニキケン 29.7% / ○2 デアルーチェ 29.1% / ▲1 ハイエストランク 16.4% / △5 プエルタアスール 6.9% / ★6 モーモーレインボー 5.6% | 1着:4番／2着:7番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 15:40 | NAR nar-20261217-23-10 | race_relative_calibrated_v4 | S6_equalized_win | ◎3 サラニキケン 29.7% / ○2 デアルーチェ 29.1% / ▲1 ハイエストランク 16.4% / △5 プエルタアスール 6.9% / ★6 モーモーレインボー 5.6% | 1着:4番／2着:7番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 15:40 | NAR nar-20261217-23-10 | strong_logistic_c010_v2 | S1_equal_5types | ◎3 サラニキケン 20.4% / ○1 ハイエストランク 16.4% / ▲2 デアルーチェ 13.7% / △5 プエルタアスール 12.7% / ★7 ウィステリアベル 11.1% | 1着:4番／2着:7番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 15:40 | NAR nar-20261217-23-10 | strong_logistic_c010_v2 | S2_core_low_variance | ◎3 サラニキケン 20.4% / ○1 ハイエストランク 16.4% / ▲2 デアルーチェ 13.7% / △5 プエルタアスール 12.7% / ★7 ウィステリアベル 11.1% | 1着:4番／2着:7番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 15:40 | NAR nar-20261217-23-10 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎3 サラニキケン 20.4% / ○1 ハイエストランク 16.4% / ▲2 デアルーチェ 13.7% / △5 プエルタアスール 12.7% / ★7 ウィステリアベル 11.1% | 1着:4番／2着:7番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 15:40 | NAR nar-20261217-23-10 | strong_logistic_c010_v2 | S4_trio_leverage | ◎3 サラニキケン 20.4% / ○1 ハイエストランク 16.4% / ▲2 デアルーチェ 13.7% / △5 プエルタアスール 12.7% / ★7 ウィステリアベル 11.1% | 1着:4番／2着:7番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 15:40 | NAR nar-20261217-23-10 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎3 サラニキケン 20.4% / ○1 ハイエストランク 16.4% / ▲2 デアルーチェ 13.7% / △5 プエルタアスール 12.7% / ★7 ウィステリアベル 11.1% | 1着:4番／2着:7番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 15:40 | NAR nar-20261217-23-10 | strong_logistic_c010_v2 | S6_equalized_win | ◎3 サラニキケン 20.4% / ○1 ハイエストランク 16.4% / ▲2 デアルーチェ 13.7% / △5 プエルタアスール 12.7% / ★7 ウィステリアベル 11.1% | 1着:4番／2着:7番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 15:30 | NAR nar-20261217-27-10 | race_relative_calibrated_v4 | S1_equal_5types | ◎9 ラガークイン 29.4% / ○8 ユニバーサルラヴ 24.1% / ▲10 ギユウ 13.6% / △2 ソッコータルマカ 10.4% / ★11 フラッシュケリー 7.1% | 1着:9番／2着:4番／3着:11番 | 単勝／複勝 | 10000 | 0 | 5600 | -4400 |
| 12-17 15:30 | NAR nar-20261217-27-10 | race_relative_calibrated_v4 | S2_core_low_variance | ◎9 ラガークイン 29.4% / ○8 ユニバーサルラヴ 24.1% / ▲10 ギユウ 13.6% / △2 ソッコータルマカ 10.4% / ★11 フラッシュケリー 7.1% | 1着:9番／2着:4番／3着:11番 | 複勝／単勝 | 10000 | 0 | 7600 | -2400 |
| 12-17 15:30 | NAR nar-20261217-27-10 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎9 ラガークイン 29.4% / ○8 ユニバーサルラヴ 24.1% / ▲10 ギユウ 13.6% / △2 ソッコータルマカ 10.4% / ★11 フラッシュケリー 7.1% | 1着:9番／2着:4番／3着:11番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 15:30 | NAR nar-20261217-27-10 | race_relative_calibrated_v4 | S4_trio_leverage | ◎9 ラガークイン 29.4% / ○8 ユニバーサルラヴ 24.1% / ▲10 ギユウ 13.6% / △2 ソッコータルマカ 10.4% / ★11 フラッシュケリー 7.1% | 1着:9番／2着:4番／3着:11番 | 単勝／複勝 | 10000 | 0 | 6600 | -3400 |
| 12-17 15:30 | NAR nar-20261217-27-10 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎9 ラガークイン 29.4% / ○8 ユニバーサルラヴ 24.1% / ▲10 ギユウ 13.6% / △2 ソッコータルマカ 10.4% / ★11 フラッシュケリー 7.1% | 1着:9番／2着:4番／3着:11番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 15:30 | NAR nar-20261217-27-10 | strong_logistic_c010_v2 | S1_equal_5types | ◎10 ギユウ 18.9% / ○8 ユニバーサルラヴ 13.9% / ▲2 ソッコータルマカ 12.8% / △9 ラガークイン 12.3% / ★11 フラッシュケリー 8.1% | 1着:9番／2着:4番／3着:11番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 15:30 | NAR nar-20261217-27-10 | strong_logistic_c010_v2 | S2_core_low_variance | ◎10 ギユウ 18.9% / ○8 ユニバーサルラヴ 13.9% / ▲2 ソッコータルマカ 12.8% / △9 ラガークイン 12.3% / ★11 フラッシュケリー 8.1% | 1着:9番／2着:4番／3着:11番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 15:30 | NAR nar-20261217-27-10 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎10 ギユウ 18.9% / ○8 ユニバーサルラヴ 13.9% / ▲2 ソッコータルマカ 12.8% / △9 ラガークイン 12.3% / ★11 フラッシュケリー 8.1% | 1着:9番／2着:4番／3着:11番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 15:30 | NAR nar-20261217-27-10 | strong_logistic_c010_v2 | S4_trio_leverage | ◎10 ギユウ 18.9% / ○8 ユニバーサルラヴ 13.9% / ▲2 ソッコータルマカ 12.8% / △9 ラガークイン 12.3% / ★11 フラッシュケリー 8.1% | 1着:9番／2着:4番／3着:11番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 15:30 | NAR nar-20261217-27-10 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎10 ギユウ 18.9% / ○8 ユニバーサルラヴ 13.9% / ▲2 ソッコータルマカ 12.8% / △9 ラガークイン 12.3% / ★11 フラッシュケリー 8.1% | 1着:9番／2着:4番／3着:11番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 15:15 | NAR nar-20261217-21-02 | race_relative_calibrated_v4 | S1_equal_5types | ◎4 ピースオブノース 29.3% / ○3 マルサンシクスティ 18.5% / ▲6 エニーネ 14.3% / △7 フィリアス 13.6% / ★2 チークアイ 11.1% | 1着:6番／2着:3番／3着:4番 | ワイド | 10000 | 0 | 3900 | -6100 |
| 12-17 15:15 | NAR nar-20261217-21-02 | race_relative_calibrated_v4 | S2_core_low_variance | ◎4 ピースオブノース 29.3% / ○3 マルサンシクスティ 18.5% / ▲6 エニーネ 14.3% / △7 フィリアス 13.6% / ★2 チークアイ 11.1% | 1着:6番／2着:3番／3着:4番 | ワイド | 10000 | 0 | 3900 | -6100 |
| 12-17 15:15 | NAR nar-20261217-21-02 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎4 ピースオブノース 29.3% / ○3 マルサンシクスティ 18.5% / ▲6 エニーネ 14.3% / △7 フィリアス 13.6% / ★2 チークアイ 11.1% | 1着:6番／2着:3番／3着:4番 | ワイド | 10000 | 0 | 5460 | -4540 |
| 12-17 15:15 | NAR nar-20261217-21-02 | race_relative_calibrated_v4 | S4_trio_leverage | ◎4 ピースオブノース 29.3% / ○3 マルサンシクスティ 18.5% / ▲6 エニーネ 14.3% / △7 フィリアス 13.6% / ★2 チークアイ 11.1% | 1着:6番／2着:3番／3着:4番 | ワイド | 10000 | 0 | 5200 | -4800 |
| 12-17 15:15 | NAR nar-20261217-21-02 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎4 ピースオブノース 29.3% / ○3 マルサンシクスティ 18.5% / ▲6 エニーネ 14.3% / △7 フィリアス 13.6% / ★2 チークアイ 11.1% | 1着:6番／2着:3番／3着:4番 | ワイド | 10000 | 0 | 10400 | 400 |
| 12-17 15:15 | NAR nar-20261217-21-02 | race_relative_calibrated_v4 | S6_equalized_win | ◎4 ピースオブノース 29.3% / ○3 マルサンシクスティ 18.5% / ▲6 エニーネ 14.3% / △7 フィリアス 13.6% / ★2 チークアイ 11.1% | 1着:6番／2着:3番／3着:4番 | 単勝 | 10000 | 0 | 4560 | -5440 |
| 12-17 15:15 | NAR nar-20261217-21-02 | strong_logistic_c010_v2 | S1_equal_5types | ◎4 ピースオブノース 19.4% / ○5 モンゲーコール 18.5% / ▲3 マルサンシクスティ 14.8% / △2 チークアイ 12.5% / ★7 フィリアス 12.2% | 1着:6番／2着:3番／3着:4番 | ワイド | 10000 | 0 | 1950 | -8050 |
| 12-17 15:15 | NAR nar-20261217-21-02 | strong_logistic_c010_v2 | S2_core_low_variance | ◎4 ピースオブノース 19.4% / ○5 モンゲーコール 18.5% / ▲3 マルサンシクスティ 14.8% / △2 チークアイ 12.5% / ★7 フィリアス 12.2% | 1着:6番／2着:3番／3着:4番 | ワイド | 10000 | 0 | 1950 | -8050 |
| 12-17 15:15 | NAR nar-20261217-21-02 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎4 ピースオブノース 19.4% / ○5 モンゲーコール 18.5% / ▲3 マルサンシクスティ 14.8% / △2 チークアイ 12.5% / ★7 フィリアス 12.2% | 1着:6番／2着:3番／3着:4番 | ワイド | 10000 | 0 | 2470 | -7530 |
| 12-17 15:15 | NAR nar-20261217-21-02 | strong_logistic_c010_v2 | S4_trio_leverage | ◎4 ピースオブノース 19.4% / ○5 モンゲーコール 18.5% / ▲3 マルサンシクスティ 14.8% / △2 チークアイ 12.5% / ★7 フィリアス 12.2% | 1着:6番／2着:3番／3着:4番 | ワイド | 10000 | 0 | 1300 | -8700 |
| 12-17 15:15 | NAR nar-20261217-21-02 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎4 ピースオブノース 19.4% / ○5 モンゲーコール 18.5% / ▲3 マルサンシクスティ 14.8% / △2 チークアイ 12.5% / ★7 フィリアス 12.2% | 1着:6番／2着:3番／3着:4番 | ワイド | 10000 | 0 | 1820 | -8180 |
| 12-17 15:15 | NAR nar-20261217-21-02 | strong_logistic_c010_v2 | S6_equalized_win | ◎4 ピースオブノース 19.4% / ○5 モンゲーコール 18.5% / ▲3 マルサンシクスティ 14.8% / △2 チークアイ 12.5% / ★7 フィリアス 12.2% | 1着:6番／2着:3番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 15:05 | NAR nar-20261217-23-09 | race_relative_calibrated_v4 | S1_equal_5types | ◎7 トーセンシーギリヤ 34.5% / ○5 レーヴドクロンヌ 27.7% / ▲3 ニホンピロベスパー 8.3% / △4 メイショウトサンコ 6.4% / ★8 ネクタリス 6.2% | 1着:3番／2着:7番／3着:9番 | 複勝／馬連／ワイド | 10000 | 0 | 10730 | 730 |
| 12-17 15:05 | NAR nar-20261217-23-09 | race_relative_calibrated_v4 | S2_core_low_variance | ◎7 トーセンシーギリヤ 34.5% / ○5 レーヴドクロンヌ 27.7% / ▲3 ニホンピロベスパー 8.3% / △4 メイショウトサンコ 6.4% / ★8 ネクタリス 6.2% | 1着:3番／2着:7番／3着:9番 | 複勝／ワイド | 10000 | 0 | 10050 | 50 |
| 12-17 15:05 | NAR nar-20261217-23-09 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎7 トーセンシーギリヤ 34.5% / ○5 レーヴドクロンヌ 27.7% / ▲3 ニホンピロベスパー 8.3% / △4 メイショウトサンコ 6.4% / ★8 ネクタリス 6.2% | 1着:3番／2着:7番／3着:9番 | 馬連／ワイド | 10000 | 0 | 6860 | -3140 |
| 12-17 15:05 | NAR nar-20261217-23-09 | race_relative_calibrated_v4 | S4_trio_leverage | ◎7 トーセンシーギリヤ 34.5% / ○5 レーヴドクロンヌ 27.7% / ▲3 ニホンピロベスパー 8.3% / △4 メイショウトサンコ 6.4% / ★8 ネクタリス 6.2% | 1着:3番／2着:7番／3着:9番 | 複勝／ワイド | 10000 | 0 | 7500 | -2500 |
| 12-17 15:05 | NAR nar-20261217-23-09 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎7 トーセンシーギリヤ 34.5% / ○5 レーヴドクロンヌ 27.7% / ▲3 ニホンピロベスパー 8.3% / △4 メイショウトサンコ 6.4% / ★8 ネクタリス 6.2% | 1着:3番／2着:7番／3着:9番 | ワイド／馬連 | 10000 | 0 | 6860 | -3140 |
| 12-17 15:05 | NAR nar-20261217-23-09 | race_relative_calibrated_v4 | S6_equalized_win | ◎7 トーセンシーギリヤ 34.5% / ○5 レーヴドクロンヌ 27.7% / ▲3 ニホンピロベスパー 8.3% / △4 メイショウトサンコ 6.4% / ★8 ネクタリス 6.2% | 1着:3番／2着:7番／3着:9番 | 単勝 | 10000 | 0 | 8500 | -1500 |
| 12-17 15:05 | NAR nar-20261217-23-09 | strong_logistic_c010_v2 | S1_equal_5types | ◎7 トーセンシーギリヤ 20.8% / ○5 レーヴドクロンヌ 16.4% / ▲8 ネクタリス 13.5% / △3 ニホンピロベスパー 13.3% / ★2 ビートルジュース 9.6% | 1着:3番／2着:7番／3着:9番 | 複勝／馬連 | 10000 | 0 | 6240 | -3760 |
| 12-17 15:05 | NAR nar-20261217-23-09 | strong_logistic_c010_v2 | S2_core_low_variance | ◎7 トーセンシーギリヤ 20.8% / ○5 レーヴドクロンヌ 16.4% / ▲8 ネクタリス 13.5% / △3 ニホンピロベスパー 13.3% / ★2 ビートルジュース 9.6% | 1着:3番／2着:7番／3着:9番 | 複勝 | 10000 | 0 | 6000 | -4000 |
| 12-17 15:05 | NAR nar-20261217-23-09 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎7 トーセンシーギリヤ 20.8% / ○5 レーヴドクロンヌ 16.4% / ▲8 ネクタリス 13.5% / △3 ニホンピロベスパー 13.3% / ★2 ビートルジュース 9.6% | 1着:3番／2着:7番／3着:9番 | 馬連／ワイド | 10000 | 0 | 10410 | 410 |
| 12-17 15:05 | NAR nar-20261217-23-09 | strong_logistic_c010_v2 | S4_trio_leverage | ◎7 トーセンシーギリヤ 20.8% / ○5 レーヴドクロンヌ 16.4% / ▲8 ネクタリス 13.5% / △3 ニホンピロベスパー 13.3% / ★2 ビートルジュース 9.6% | 1着:3番／2着:7番／3着:9番 | 複勝 | 10000 | 0 | 4800 | -5200 |
| 12-17 15:05 | NAR nar-20261217-23-09 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎7 トーセンシーギリヤ 20.8% / ○5 レーヴドクロンヌ 16.4% / ▲8 ネクタリス 13.5% / △3 ニホンピロベスパー 13.3% / ★2 ビートルジュース 9.6% | 1着:3番／2着:7番／3着:9番 | 複勝 | 10000 | 0 | 7200 | -2800 |
| 12-17 15:05 | NAR nar-20261217-23-09 | strong_logistic_c010_v2 | S6_equalized_win | ◎7 トーセンシーギリヤ 20.8% / ○5 レーヴドクロンヌ 16.4% / ▲8 ネクタリス 13.5% / △3 ニホンピロベスパー 13.3% / ★2 ビートルジュース 9.6% | 1着:3番／2着:7番／3着:9番 | 単勝 | 10000 | 0 | 8500 | -1500 |
| 12-17 14:55 | NAR nar-20261217-27-09 | race_relative_calibrated_v4 | S1_equal_5types | ◎8 エバイダンス 50.6% / ○5 メイショウドキョウ 17.2% / ▲12 メイショウライズ 8.1% / △2 キーベスト 7.7% / ★9 レベッカレインボー 3.7% | 1着:5番／2着:8番／3着:12番 | 複勝／馬連／ワイド | 10000 | 0 | 9020 | -980 |
| 12-17 14:55 | NAR nar-20261217-27-09 | race_relative_calibrated_v4 | S2_core_low_variance | ◎8 エバイダンス 50.6% / ○5 メイショウドキョウ 17.2% / ▲12 メイショウライズ 8.1% / △2 キーベスト 7.7% / ★9 レベッカレインボー 3.7% | 1着:5番／2着:8番／3着:12番 | 複勝／ワイド | 10000 | 0 | 9200 | -800 |
| 12-17 14:55 | NAR nar-20261217-27-09 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎8 エバイダンス 50.6% / ○5 メイショウドキョウ 17.2% / ▲12 メイショウライズ 8.1% / △2 キーベスト 7.7% / ★9 レベッカレインボー 3.7% | 1着:5番／2着:8番／3着:12番 | 馬連／ワイド | 10000 | 0 | 11630 | 1630 |
| 12-17 14:55 | NAR nar-20261217-27-09 | race_relative_calibrated_v4 | S4_trio_leverage | ◎8 エバイダンス 50.6% / ○5 メイショウドキョウ 17.2% / ▲12 メイショウライズ 8.1% / △2 キーベスト 7.7% / ★9 レベッカレインボー 3.7% | 1着:5番／2着:8番／3着:12番 | 複勝／ワイド | 10000 | 0 | 9400 | -600 |
| 12-17 14:55 | NAR nar-20261217-27-09 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎8 エバイダンス 50.6% / ○5 メイショウドキョウ 17.2% / ▲12 メイショウライズ 8.1% / △2 キーベスト 7.7% / ★9 レベッカレインボー 3.7% | 1着:5番／2着:8番／3着:12番 | 馬連／複勝 | 10000 | 0 | 6160 | -3840 |
| 12-17 14:55 | NAR nar-20261217-27-09 | race_relative_calibrated_v4 | S6_equalized_win | ◎8 エバイダンス 50.6% / ○5 メイショウドキョウ 17.2% / ▲12 メイショウライズ 8.1% / △2 キーベスト 7.7% / ★9 レベッカレインボー 3.7% | 1着:5番／2着:8番／3着:12番 | 単勝 | 10000 | 0 | 5100 | -4900 |
| 12-17 14:55 | NAR nar-20261217-27-09 | strong_logistic_c010_v2 | S1_equal_5types | ◎12 メイショウライズ 14.1% / ○8 エバイダンス 11.7% / ▲2 キーベスト 10.9% / △6 ララモンドール 10.4% / ★9 レベッカレインボー 9.2% | 1着:5番／2着:8番／3着:12番 | 複勝／ワイド | 10000 | 0 | 5550 | -4450 |
| 12-17 14:55 | NAR nar-20261217-27-09 | strong_logistic_c010_v2 | S2_core_low_variance | ◎12 メイショウライズ 14.1% / ○8 エバイダンス 11.7% / ▲2 キーベスト 10.9% / △6 ララモンドール 10.4% / ★9 レベッカレインボー 9.2% | 1着:5番／2着:8番／3着:12番 | 複勝／ワイド | 10000 | 0 | 7750 | -2250 |
| 12-17 14:55 | NAR nar-20261217-27-09 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎12 メイショウライズ 14.1% / ○8 エバイダンス 11.7% / ▲2 キーベスト 10.9% / △6 ララモンドール 10.4% / ★9 レベッカレインボー 9.2% | 1着:5番／2着:8番／3着:12番 | ワイド | 10000 | 0 | 3150 | -6850 |
| 12-17 14:55 | NAR nar-20261217-27-09 | strong_logistic_c010_v2 | S4_trio_leverage | ◎12 メイショウライズ 14.1% / ○8 エバイダンス 11.7% / ▲2 キーベスト 10.9% / △6 ララモンドール 10.4% / ★9 レベッカレインボー 9.2% | 1着:5番／2着:8番／3着:12番 | 複勝／ワイド | 10000 | 0 | 8900 | -1100 |
| 12-17 14:55 | NAR nar-20261217-27-09 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎12 メイショウライズ 14.1% / ○8 エバイダンス 11.7% / ▲2 キーベスト 10.9% / △6 ララモンドール 10.4% / ★9 レベッカレインボー 9.2% | 1着:5番／2着:8番／3着:12番 | 複勝／ワイド | 10000 | 0 | 9000 | -1000 |
| 12-17 14:55 | NAR nar-20261217-27-09 | strong_logistic_c010_v2 | S6_equalized_win | ◎12 メイショウライズ 14.1% / ○8 エバイダンス 11.7% / ▲2 キーベスト 10.9% / △6 ララモンドール 10.4% / ★9 レベッカレインボー 9.2% | 1着:5番／2着:8番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 14:45 | NAR nar-20261217-21-01 | race_relative_calibrated_v4 | S1_equal_5types | ◎4 クリップクロップ 23.7% / ○6 ヒデガミティアラ 15.7% / ▲3 ブルーラジカル 11.7% / △9 フォレバーアイヤ 11.2% / ★12 フェアリーキャット 10.2% | 1着:7番／2着:12番／3着:11番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 14:45 | NAR nar-20261217-21-01 | race_relative_calibrated_v4 | S2_core_low_variance | ◎4 クリップクロップ 23.7% / ○6 ヒデガミティアラ 15.7% / ▲3 ブルーラジカル 11.7% / △9 フォレバーアイヤ 11.2% / ★12 フェアリーキャット 10.2% | 1着:7番／2着:12番／3着:11番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 14:45 | NAR nar-20261217-21-01 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎4 クリップクロップ 23.7% / ○6 ヒデガミティアラ 15.7% / ▲3 ブルーラジカル 11.7% / △9 フォレバーアイヤ 11.2% / ★12 フェアリーキャット 10.2% | 1着:7番／2着:12番／3着:11番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 14:45 | NAR nar-20261217-21-01 | race_relative_calibrated_v4 | S4_trio_leverage | ◎4 クリップクロップ 23.7% / ○6 ヒデガミティアラ 15.7% / ▲3 ブルーラジカル 11.7% / △9 フォレバーアイヤ 11.2% / ★12 フェアリーキャット 10.2% | 1着:7番／2着:12番／3着:11番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 14:45 | NAR nar-20261217-21-01 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎4 クリップクロップ 23.7% / ○6 ヒデガミティアラ 15.7% / ▲3 ブルーラジカル 11.7% / △9 フォレバーアイヤ 11.2% / ★12 フェアリーキャット 10.2% | 1着:7番／2着:12番／3着:11番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 14:45 | NAR nar-20261217-21-01 | race_relative_calibrated_v4 | S6_equalized_win | ◎4 クリップクロップ 23.7% / ○6 ヒデガミティアラ 15.7% / ▲3 ブルーラジカル 11.7% / △9 フォレバーアイヤ 11.2% / ★12 フェアリーキャット 10.2% | 1着:7番／2着:12番／3着:11番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 14:45 | NAR nar-20261217-21-01 | strong_logistic_c010_v2 | S1_equal_5types | ◎8 ミュークティアラ 12.2% / ○1 ティンガティンガ 10.5% / ▲9 フォレバーアイヤ 10.4% / △4 クリップクロップ 9.8% / ★2 セクレトウェポン 8.6% | 1着:7番／2着:12番／3着:11番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 14:45 | NAR nar-20261217-21-01 | strong_logistic_c010_v2 | S2_core_low_variance | ◎8 ミュークティアラ 12.2% / ○1 ティンガティンガ 10.5% / ▲9 フォレバーアイヤ 10.4% / △4 クリップクロップ 9.8% / ★2 セクレトウェポン 8.6% | 1着:7番／2着:12番／3着:11番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 14:45 | NAR nar-20261217-21-01 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎8 ミュークティアラ 12.2% / ○1 ティンガティンガ 10.5% / ▲9 フォレバーアイヤ 10.4% / △4 クリップクロップ 9.8% / ★2 セクレトウェポン 8.6% | 1着:7番／2着:12番／3着:11番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 14:45 | NAR nar-20261217-21-01 | strong_logistic_c010_v2 | S4_trio_leverage | ◎8 ミュークティアラ 12.2% / ○1 ティンガティンガ 10.5% / ▲9 フォレバーアイヤ 10.4% / △4 クリップクロップ 9.8% / ★2 セクレトウェポン 8.6% | 1着:7番／2着:12番／3着:11番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 14:45 | NAR nar-20261217-21-01 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎8 ミュークティアラ 12.2% / ○1 ティンガティンガ 10.5% / ▲9 フォレバーアイヤ 10.4% / △4 クリップクロップ 9.8% / ★2 セクレトウェポン 8.6% | 1着:7番／2着:12番／3着:11番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 14:45 | NAR nar-20261217-21-01 | strong_logistic_c010_v2 | S6_equalized_win | ◎8 ミュークティアラ 12.2% / ○1 ティンガティンガ 10.5% / ▲9 フォレバーアイヤ 10.4% / △4 クリップクロップ 9.8% / ★2 セクレトウェポン 8.6% | 1着:7番／2着:12番／3着:11番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 14:35 | NAR nar-20261217-23-08 | race_relative_calibrated_v4 | S1_equal_5types | ◎5 デルマレッドスター 27.5% / ○8 カセノソレイユ 23.9% / ▲7 サートゥルチェア 22.6% / △6 ホウライショウ 9.9% / ★4 ミズノミヤコ 6.2% | 1着:8番／2着:7番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 14:35 | NAR nar-20261217-23-08 | race_relative_calibrated_v4 | S2_core_low_variance | ◎5 デルマレッドスター 27.5% / ○8 カセノソレイユ 23.9% / ▲7 サートゥルチェア 22.6% / △6 ホウライショウ 9.9% / ★4 ミズノミヤコ 6.2% | 1着:8番／2着:7番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 14:35 | NAR nar-20261217-23-08 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎5 デルマレッドスター 27.5% / ○8 カセノソレイユ 23.9% / ▲7 サートゥルチェア 22.6% / △6 ホウライショウ 9.9% / ★4 ミズノミヤコ 6.2% | 1着:8番／2着:7番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 14:35 | NAR nar-20261217-23-08 | race_relative_calibrated_v4 | S4_trio_leverage | ◎5 デルマレッドスター 27.5% / ○8 カセノソレイユ 23.9% / ▲7 サートゥルチェア 22.6% / △6 ホウライショウ 9.9% / ★4 ミズノミヤコ 6.2% | 1着:8番／2着:7番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 14:35 | NAR nar-20261217-23-08 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎5 デルマレッドスター 27.5% / ○8 カセノソレイユ 23.9% / ▲7 サートゥルチェア 22.6% / △6 ホウライショウ 9.9% / ★4 ミズノミヤコ 6.2% | 1着:8番／2着:7番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-17 14:35 | NAR nar-20261217-23-08 | race_relative_calibrated_v4 | S6_equalized_win | ◎5 デルマレッドスター 27.5% / ○8 カセノソレイユ 23.9% / ▲7 サートゥルチェア 22.6% / △6 ホウライショウ 9.9% / ★4 ミズノミヤコ 6.2% | 1着:8番／2着:7番／3着:1番 | 単勝 | 10000 | 0 | 8500 | -1500 |
| 12-17 14:35 | NAR nar-20261217-23-08 | strong_logistic_c010_v2 | S1_equal_5types | ◎8 カセノソレイユ 26.5% / ○5 デルマレッドスター 20.3% / ▲6 ホウライショウ 11.7% / △7 サートゥルチェア 11.1% / ★1 スッサンファースト 9.1% | 1着:8番／2着:7番／3着:1番 | 単勝／複勝／馬連 | 10000 | 0 | 6500 | -3500 |
| 12-17 14:35 | NAR nar-20261217-23-08 | strong_logistic_c010_v2 | S2_core_low_variance | ◎8 カセノソレイユ 26.5% / ○5 デルマレッドスター 20.3% / ▲6 ホウライショウ 11.7% / △7 サートゥルチェア 11.1% / ★1 スッサンファースト 9.1% | 1着:8番／2着:7番／3着:1番 | 複勝／単勝 | 10000 | 0 | 7000 | -3000 |
| 12-17 14:35 | NAR nar-20261217-23-08 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎8 カセノソレイユ 26.5% / ○5 デルマレッドスター 20.3% / ▲6 ホウライショウ 11.7% / △7 サートゥルチェア 11.1% / ★1 スッサンファースト 9.1% | 1着:8番／2着:7番／3着:1番 | 馬連／ワイド | 10000 | 0 | 4900 | -5100 |
| 12-17 14:35 | NAR nar-20261217-23-08 | strong_logistic_c010_v2 | S4_trio_leverage | ◎8 カセノソレイユ 26.5% / ○5 デルマレッドスター 20.3% / ▲6 ホウライショウ 11.7% / △7 サートゥルチェア 11.1% / ★1 スッサンファースト 9.1% | 1着:8番／2着:7番／3着:1番 | 単勝／複勝 | 10000 | 0 | 6000 | -4000 |
| 12-17 14:35 | NAR nar-20261217-23-08 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎8 カセノソレイユ 26.5% / ○5 デルマレッドスター 20.3% / ▲6 ホウライショウ 11.7% / △7 サートゥルチェア 11.1% / ★1 スッサンファースト 9.1% | 1着:8番／2着:7番／3着:1番 | 馬連 | 10000 | 0 | 1250 | -8750 |
| 12-17 14:35 | NAR nar-20261217-23-08 | strong_logistic_c010_v2 | S6_equalized_win | ◎8 カセノソレイユ 26.5% / ○5 デルマレッドスター 20.3% / ▲6 ホウライショウ 11.7% / △7 サートゥルチェア 11.1% / ★1 スッサンファースト 9.1% | 1着:8番／2着:7番／3着:1番 | 単勝 | 10000 | 0 | 8500 | -1500 |


## 事後の定量診断研究（Layer A/B）
独立した事後診断。事前封印された昇格用レースを除外し、本番判定や配分を書き換えません。
診断入力コミット: de91db04464ebe4573950005cf179633280c5a59。候補取得 106 R、封印済み除外 407 R。
定量診断データSHA: b1274806cad37747d1d8db87d45445cb074110a3defc60a70444dae5464f83e2
JRA: 適格精算 20 R、採点 0 R / 0 開催日。判定なし（標本不足または未計測）。
NAR: 適格精算 86 R、採点 29 R / 4 開催日。判定なし（標本不足または未計測）。
仮説 6 件、PR候補 0 件。


[統合研究モニターへ戻る](UNIFIED_MONITOR.md)
