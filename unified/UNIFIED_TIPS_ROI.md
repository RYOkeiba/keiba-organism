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
NAR: 稼働モデル race_relative_calibrated_v4。適格学習 384件（学習済み）、候補 なし、比較 0件。新候補なし。
前の試験: race_relative_calibrated_v4 対 非公開の研究対照、300件。
昇格後監視: 標本不足（10件）。自動切戻しなし。前版の保存済み証跡と再現結果の照合が必要。

## 当日・今後の予想（JST）
| 発走 | 場コード・レース | 状態 | モデル | 印・馬名・勝率 | S5の仮想配分・理由／S1の対照 |
|---|---|---|---|---|---|
| 12-16 10:30 | NAR 11 / 1R | 発走前ロック | race_relative_calibrated_v4 / S1_equal_5types | ◎6 ラスティングボイス 31.1% / ○4 カイノマクアケ 19.0% / ▲7 カラーウィール 14.9% / △3 レオーネ 9.5% / ★9 マルケイルピナス 7.3% | 単勝 6 ¥2,000 / 複勝 6 ¥3,000 / 馬連 4-6 ¥700 / 馬連 6-7 ¥700 / 馬連 3-6 ¥600 / ワイド 4-6 ¥1,500 / ワイド 6-7 ¥1,500。未投資 ¥0。三連複を外し、単勝2,000円・複勝3,000円・馬連2,000円・ワイド3,000円。 |
| 12-16 10:30 | NAR 11 / 1R | 発走前ロック | race_relative_calibrated_v4 / S5_adaptive_allocator | ◎6 ラスティングボイス 31.1% / ○4 カイノマクアケ 19.0% / ▲7 カラーウィール 14.9% / △3 レオーネ 9.5% / ★9 マルケイルピナス 7.3% | ワイド 4-6 ¥2,500 / ワイド 6-7 ¥2,100 / ワイド 3-6 ¥1,400 / 馬連 4-6 ¥1,800 / 馬連 6-7 ¥1,400 / 馬連 3-6 ¥800。未投資 ¥0。上位が競るためワイド・馬連へ配分。 p1=0.311、上位差=0.121、エントロピー=0.852。 |
| 12-16 10:30 | NAR 11 / 1R | 発走前ロック | strong_logistic_c010_v2 / S1_equal_5types | ◎4 カイノマクアケ 22.8% / ○6 ラスティングボイス 22.2% / ▲7 カラーウィール 13.5% / △9 マルケイルピナス 10.9% / ★3 レオーネ 6.1% | 単勝 4 ¥2,000 / 複勝 4 ¥3,000 / 馬連 4-6 ¥700 / 馬連 4-7 ¥700 / 馬連 4-9 ¥600 / ワイド 4-6 ¥1,500 / ワイド 4-7 ¥1,500。未投資 ¥0。三連複を外し、単勝2,000円・複勝3,000円・馬連2,000円・ワイド3,000円。 |
| 12-16 10:30 | NAR 11 / 1R | 発走前ロック | strong_logistic_c010_v2 / S5_adaptive_allocator | ◎4 カイノマクアケ 22.8% / ○6 ラスティングボイス 22.2% / ▲7 カラーウィール 13.5% / △9 マルケイルピナス 10.9% / ★3 レオーネ 6.1% | ワイド 4-6 ¥4,800 / ワイド 4-7 ¥3,200 / 馬連 4-6 ¥1,000 / 馬連 4-7 ¥600 / 馬連 4-9 ¥400。未投資 ¥0。予測が分散しているため、ワイド8,000円・馬連2,000円を仮想配分。 p1=0.228、上位差=0.006、エントロピー=0.908。 |
| 12-16 10:40 | NAR 27 / 1R | 発走前ロック | race_relative_calibrated_v4 / S1_equal_5types | ◎5 メイショウマグナ 29.9% / ○8 ピーチクパーチク 25.4% / ▲4 メエメエ 10.6% / △1 フィフスドア 10.2% / ★9 シンプウコエド 5.5% | 単勝 5 ¥2,000 / 複勝 5 ¥3,000 / 馬連 5-8 ¥700 / 馬連 4-5 ¥700 / 馬連 1-5 ¥600 / ワイド 5-8 ¥1,500 / ワイド 4-5 ¥1,500。未投資 ¥0。三連複を外し、単勝2,000円・複勝3,000円・馬連2,000円・ワイド3,000円。 |
| 12-16 10:40 | NAR 27 / 1R | 発走前ロック | race_relative_calibrated_v4 / S5_adaptive_allocator | ◎5 メイショウマグナ 29.9% / ○8 ピーチクパーチク 25.4% / ▲4 メエメエ 10.6% / △1 フィフスドア 10.2% / ★9 シンプウコエド 5.5% | ワイド 5-8 ¥3,000 / ワイド 4-5 ¥1,500 / ワイド 1-5 ¥1,500 / 馬連 5-8 ¥2,300 / 馬連 4-5 ¥900 / 馬連 1-5 ¥800。未投資 ¥0。上位が競るためワイド・馬連へ配分。 p1=0.299、上位差=0.044、エントロピー=0.843。 |
| 12-16 10:40 | NAR 27 / 1R | 発走前ロック | strong_logistic_c010_v2 / S1_equal_5types | ◎4 メエメエ 16.0% / ○8 ピーチクパーチク 13.9% / ▲1 フィフスドア 13.3% / △7 メイプルディープ 12.0% / ★9 シンプウコエド 11.6% | 単勝 4 ¥2,000 / 複勝 4 ¥3,000 / 馬連 4-8 ¥700 / 馬連 1-4 ¥700 / 馬連 4-7 ¥600 / ワイド 4-8 ¥1,500 / ワイド 1-4 ¥1,500。未投資 ¥0。三連複を外し、単勝2,000円・複勝3,000円・馬連2,000円・ワイド3,000円。 |
| 12-16 10:40 | NAR 27 / 1R | 発走前ロック | strong_logistic_c010_v2 / S5_adaptive_allocator | ◎4 メエメエ 16.0% / ○8 ピーチクパーチク 13.9% / ▲1 フィフスドア 13.3% / △7 メイプルディープ 12.0% / ★9 シンプウコエド 11.6% | 複勝 4 ¥6,000 / ワイド 4-8 ¥1,500 / ワイド 1-4 ¥1,500 / 単勝 4 ¥1,000。未投資 ¥0。一様・横並びなので、複勝6,000円・ワイド3,000円・単勝1,000円を仮想配分。 p1=0.160、上位差=0.021、エントロピー=0.965。 |
| 12-16 10:55 | NAR 23 / 1R | 未ロック | ― | ― | ― |
| 12-16 11:05 | NAR 11 / 2R | 未ロック | ― | ― | ― |
| 12-16 11:10 | NAR 27 / 2R | 未ロック | ― | ― | ― |
| 12-16 11:25 | NAR 23 / 2R | 未ロック | ― | ― | ― |
| 12-16 11:40 | NAR 11 / 3R | 未ロック | ― | ― | ― |
| 12-16 11:40 | NAR 27 / 3R | 未ロック | ― | ― | ― |
| 12-16 11:55 | NAR 23 / 3R | 未ロック | ― | ― | ― |
| 12-16 12:10 | NAR 27 / 4R | 未ロック | ― | ― | ― |
| 12-16 12:15 | NAR 11 / 4R | 未ロック | ― | ― | ― |
| 12-16 12:25 | NAR 23 / 4R | 未ロック | ― | ― | ― |
| 12-16 12:40 | NAR 27 / 5R | 未ロック | ― | ― | ― |
| 12-16 12:50 | NAR 11 / 5R | 未ロック | ― | ― | ― |
| 12-16 13:00 | NAR 23 / 5R | 未ロック | ― | ― | ― |
| 12-16 13:10 | NAR 27 / 6R | 未ロック | ― | ― | ― |
| 12-16 13:25 | NAR 11 / 6R | 未ロック | ― | ― | ― |
| 12-16 13:30 | NAR 23 / 6R | 未ロック | ― | ― | ― |
| 12-16 13:45 | NAR 27 / 7R | 未ロック | ― | ― | ― |
| 12-16 14:00 | NAR 11 / 7R | 未ロック | ― | ― | ― |
| 12-16 14:00 | NAR 23 / 7R | 未ロック | ― | ― | ― |
| 12-16 14:20 | NAR 27 / 8R | 未ロック | ― | ― | ― |
| 12-16 14:30 | NAR 23 / 8R | 未ロック | ― | ― | ― |
| 12-16 14:35 | NAR 11 / 8R | 未ロック | ― | ― | ― |
| 12-16 14:45 | NAR 21 / 1R | 未ロック | ― | ― | ― |
| 12-16 14:55 | NAR 27 / 9R | 未ロック | ― | ― | ― |
| 12-16 15:05 | NAR 23 / 9R | 未ロック | ― | ― | ― |
| 12-16 15:10 | NAR 11 / 9R | 未ロック | ― | ― | ― |
| 12-16 15:15 | NAR 21 / 2R | 未ロック | ― | ― | ― |
| 12-16 15:25 | NAR 27 / 10R | 未ロック | ― | ― | ― |
| 12-16 15:35 | NAR 23 / 10R | 未ロック | ― | ― | ― |
| 12-16 15:45 | NAR 21 / 3R | 未ロック | ― | ― | ― |
| 12-16 15:50 | NAR 11 / 10R | 未ロック | ― | ― | ― |
| 12-16 16:00 | NAR 27 / 11R | 未ロック | ― | ― | ― |
| 12-16 16:10 | NAR 23 / 11R | 未ロック | ― | ― | ― |
| 12-16 16:15 | NAR 21 / 4R | 未ロック | ― | ― | ― |
| 12-16 16:25 | NAR 11 / 11R | 未ロック | ― | ― | ― |
| 12-16 16:35 | NAR 27 / 12R | 未ロック | ― | ― | ― |
| 12-16 16:45 | NAR 21 / 5R | 未ロック | ― | ― | ― |
| 12-16 17:00 | NAR 11 / 12R | 未ロック | ― | ― | ― |
| 12-16 17:15 | NAR 21 / 6R | 未ロック | ― | ― | ― |
| 12-16 17:45 | NAR 21 / 7R | 未ロック | ― | ― | ― |
| 12-16 18:20 | NAR 21 / 8R | 未ロック | ― | ― | ― |
| 12-16 18:55 | NAR 21 / 9R | 未ロック | ― | ― | ― |
| 12-16 19:30 | NAR 21 / 10R | 未ロック | ― | ― | ― |
| 12-16 20:10 | NAR 21 / 11R | 未ロック | ― | ― | ― |
| 12-16 20:50 | NAR 21 / 12R | 未ロック | ― | ― | ― |
| 12-17 10:40 | NAR 27 / 1R | 未ロック | ― | ― | ― |
| 12-17 10:55 | NAR 23 / 1R | 未ロック | ― | ― | ― |
| 12-17 11:10 | NAR 27 / 2R | 未ロック | ― | ― | ― |
| 12-17 11:25 | NAR 23 / 2R | 未ロック | ― | ― | ― |
| 12-17 11:40 | NAR 27 / 3R | 未ロック | ― | ― | ― |
| 12-17 11:55 | NAR 23 / 3R | 未ロック | ― | ― | ― |
| 12-17 12:10 | NAR 27 / 4R | 未ロック | ― | ― | ― |
| 12-17 12:25 | NAR 23 / 4R | 未ロック | ― | ― | ― |
| 12-17 12:40 | NAR 27 / 5R | 未ロック | ― | ― | ― |
| 12-17 12:55 | NAR 23 / 5R | 未ロック | ― | ― | ― |
| 12-17 13:10 | NAR 27 / 6R | 未ロック | ― | ― | ― |
| 12-17 13:30 | NAR 23 / 6R | 未ロック | ― | ― | ― |
| 12-17 13:45 | NAR 27 / 7R | 未ロック | ― | ― | ― |
| 12-17 14:05 | NAR 23 / 7R | 未ロック | ― | ― | ― |
| 12-17 14:20 | NAR 27 / 8R | 未ロック | ― | ― | ― |
| 12-17 14:35 | NAR 23 / 8R | 未ロック | ― | ― | ― |
| 12-17 14:45 | NAR 21 / 1R | 未ロック | ― | ― | ― |
| 12-17 14:55 | NAR 27 / 9R | 未ロック | ― | ― | ― |
| 12-17 15:05 | NAR 23 / 9R | 未ロック | ― | ― | ― |
| 12-17 15:15 | NAR 21 / 2R | 未ロック | ― | ― | ― |
| 12-17 15:30 | NAR 27 / 10R | 未ロック | ― | ― | ― |
| 12-17 15:40 | NAR 23 / 10R | 未ロック | ― | ― | ― |
| 12-17 15:45 | NAR 21 / 3R | 未ロック | ― | ― | ― |
| 12-17 16:05 | NAR 27 / 11R | 未ロック | ― | ― | ― |
| 12-17 16:15 | NAR 23 / 11R | 未ロック | ― | ― | ― |
| 12-17 16:25 | NAR 21 / 4R | 未ロック | ― | ― | ― |
| 12-17 16:40 | NAR 27 / 12R | 未ロック | ― | ― | ― |
| 12-17 16:55 | NAR 21 / 5R | 未ロック | ― | ― | ― |
| 12-17 17:25 | NAR 21 / 6R | 未ロック | ― | ― | ― |
| 12-17 17:55 | NAR 21 / 7R | 未ロック | ― | ― | ― |
| 12-17 18:25 | NAR 21 / 8R | 未ロック | ― | ― | ― |
| 12-17 18:55 | NAR 21 / 9R | 未ロック | ― | ― | ― |
| 12-17 19:30 | NAR 21 / 10R | 未ロック | ― | ― | ― |
| 12-17 20:10 | NAR 21 / 11R | 未ロック | ― | ― | ― |
| 12-17 20:50 | NAR 21 / 12R | 未ロック | ― | ― | ― |
| 12-18 10:25 | NAR 23 / 1R | 未ロック | ― | ― | ― |
| 12-18 10:40 | NAR 27 / 1R | 未ロック | ― | ― | ― |
| 12-18 10:55 | NAR 23 / 2R | 未ロック | ― | ― | ― |
| 12-18 11:10 | NAR 27 / 2R | 未ロック | ― | ― | ― |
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
| 12-19 15:05 | JRA 06 / 10R | 未ロック | ― | ― | ― |
| 12-19 15:20 | JRA 07 / 11R | 未ロック | ― | ― | ― |
| 12-19 15:30 | JRA 09 / 11R | 未ロック | ― | ― | ― |
| 12-19 15:45 | JRA 06 / 11R | 未ロック | ― | ― | ― |
| 12-19 16:00 | JRA 07 / 12R | 未ロック | ― | ― | ― |
| 12-19 16:10 | JRA 09 / 12R | 未ロック | ― | ― | ― |
| 12-19 16:20 | JRA 06 / 12R | 未ロック | ― | ― | ― |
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
| 12-20 15:40 | JRA 09 / 11R | 未ロック | ― | ― | ― |
| 12-20 16:00 | JRA 07 / 12R | 未ロック | ― | ― | ― |
| 12-20 16:15 | JRA 06 / 12R | 未ロック | ― | ― | ― |
| 12-20 16:25 | JRA 09 / 12R | 未ロック | ― | ― | ― |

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
| NAR | baseline | S1_equal_5types | 11 | 0.0% | 45.5% | 18.2% | 110000 | 0 | 68340 | -41660 | -37.9%（版混在・区間なし） | 55640 | 81.80 | -0.463 |
| NAR | baseline | S2_core_low_variance | 11 | 0.0% | 45.5% | 27.3% | 110000 | 0 | 65850 | -44150 | -40.1%（版混在・区間なし） | 58250 | 81.61 | -0.492 |
| NAR | baseline | S3_quinella_wide_focus | 11 | 0.0% | 45.5% | 18.2% | 110000 | 0 | 87090 | -22910 | -20.8%（版混在・区間なし） | 44490 | 121.02 | -0.172 |
| NAR | baseline | S4_trio_leverage | 11 | 0.0% | 45.5% | 18.2% | 110000 | 0 | 77900 | -32100 | -29.2%（版混在・区間なし） | 55700 | 104.23 | -0.280 |
| NAR | baseline | S5_adaptive_allocator | 11 | 0.0% | 45.5% | 36.4% | 110000 | 0 | 62970 | -47030 | -42.8%（版混在・区間なし） | 65830 | 87.95 | -0.486 |
| NAR | shadow | S1_equal_5types | 380 | 0.0% | 59.3% | 35.0% | 3800000 | 112800 | 2486970 | -1200230 | -32.6%（版混在・区間なし） | 1217890 | 89.41 | -0.365 |
| NAR | shadow | S2_core_low_variance | 380 | 0.0% | 59.3% | 29.8% | 3800000 | 111500 | 2688550 | -999950 | -27.1%（版混在・区間なし） | 1056750 | 92.03 | -0.295 |
| NAR | shadow | S3_quinella_wide_focus | 380 | 0.0% | 50.4% | 27.6% | 3800000 | 116200 | 2416460 | -1267340 | -34.4%（版混在・区間なし） | 1340170 | 109.26 | -0.316 |
| NAR | shadow | S4_trio_leverage | 380 | 0.0% | 59.3% | 28.7% | 3800000 | 111000 | 2789540 | -899460 | -24.4%（版混在・区間なし） | 1099100 | 129.09 | -0.189 |
| NAR | shadow | S5_adaptive_allocator | 380 | 0.0% | 50.1% | 24.7% | 3800000 | 114900 | 2364510 | -1320590 | -35.8%（版混在・区間なし） | 1355240 | 103.51 | -0.347 |
| TOTAL | baseline | S1_equal_5types | 11 | 0.0% | 45.5% | 18.2% | 110000 | 0 | 68340 | -41660 | -37.9%（版混在・区間なし） | 55640 | 81.80 | -0.463 |
| TOTAL | baseline | S2_core_low_variance | 11 | 0.0% | 45.5% | 27.3% | 110000 | 0 | 65850 | -44150 | -40.1%（版混在・区間なし） | 58250 | 81.61 | -0.492 |
| TOTAL | baseline | S3_quinella_wide_focus | 11 | 0.0% | 45.5% | 18.2% | 110000 | 0 | 87090 | -22910 | -20.8%（版混在・区間なし） | 44490 | 121.02 | -0.172 |
| TOTAL | baseline | S4_trio_leverage | 11 | 0.0% | 45.5% | 18.2% | 110000 | 0 | 77900 | -32100 | -29.2%（版混在・区間なし） | 55700 | 104.23 | -0.280 |
| TOTAL | baseline | S5_adaptive_allocator | 11 | 0.0% | 45.5% | 36.4% | 110000 | 0 | 62970 | -47030 | -42.8%（版混在・区間なし） | 65830 | 87.95 | -0.486 |
| TOTAL | shadow | S1_equal_5types | 416 | 0.0% | 57.8% | 32.8% | 4160000 | 112800 | 2810700 | -1236500 | -30.6%（版混在・区間なし） | 1274990 | 103.17 | -0.297 |
| TOTAL | shadow | S2_core_low_variance | 416 | 0.0% | 57.8% | 27.9% | 4160000 | 111500 | 3032350 | -1016150 | -25.1%（版混在・区間なし） | 1056750 | 98.34 | -0.256 |
| TOTAL | shadow | S3_quinella_wide_focus | 416 | 0.0% | 48.9% | 25.7% | 4160000 | 116200 | 2931120 | -1112680 | -27.5%（版混在・区間なし） | 1349930 | 162.03 | -0.171 |
| TOTAL | shadow | S4_trio_leverage | 416 | 0.0% | 55.6% | 26.9% | 4160000 | 111000 | 2845740 | -1203260 | -29.7%（版混在・区間なし） | 1203260 | 124.89 | -0.238 |
| TOTAL | shadow | S5_adaptive_allocator | 416 | 0.0% | 48.6% | 23.0% | 4160000 | 114900 | 2761250 | -1283850 | -31.7%（版混在・区間なし） | 1375310 | 128.23 | -0.248 |
| JRA | shadow | S6_equalized_win | 23 | 0.0% | 52.2% | 17.4% | 230000 | 0 | 238650 | 8650 | 3.8%（標本不足） | 70240 | 176.74 | 0.021 |
| NAR | baseline | S6_equalized_win | 10 | 0.0% | 90.0% | 60.0% | 100000 | 0 | 74820 | -25180 | -25.2%（標本不足） | 29460 | 41.98 | -0.600 |
| NAR | shadow | S6_equalized_win | 326 | 0.0% | 81.6% | 57.9% | 3260000 | 55200 | 2553030 | -651770 | -20.3%（版混在・区間なし） | 731710 | 84.51 | -0.242 |
| TOTAL | baseline | S6_equalized_win | 10 | 0.0% | 90.0% | 60.0% | 100000 | 0 | 74820 | -25180 | -25.2%（標本不足） | 29460 | 41.98 | -0.600 |
| TOTAL | shadow | S6_equalized_win | 349 | 0.0% | 79.7% | 55.2% | 3490000 | 55200 | 2791680 | -643120 | -18.7%（版混在・区間なし） | 731710 | 93.29 | -0.202 |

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
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v2 | S2_core_low_variance | 11 | 0.0% | 45.5% | 27.3% | 110000 | 0 | 65850 | -44150 | -40.1%（標本不足） | 58250 | 81.61 | -0.492 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v2 | S3_quinella_wide_focus | 11 | 0.0% | 45.5% | 18.2% | 110000 | 0 | 87090 | -22910 | -20.8%（標本不足） | 44490 | 121.02 | -0.172 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v2 | S4_trio_leverage | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v2 | S5_adaptive_allocator | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v3 | S1_equal_5types | 11 | 0.0% | 45.5% | 18.2% | 110000 | 0 | 68340 | -41660 | -37.9%（標本不足） | 55640 | 81.80 | -0.463 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v3 | S2_core_low_variance | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v3 | S3_quinella_wide_focus | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v3 | S4_trio_leverage | 11 | 0.0% | 45.5% | 18.2% | 110000 | 0 | 77900 | -32100 | -29.2%（標本不足） | 55700 | 104.23 | -0.280 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v3 | S5_adaptive_allocator | 11 | 0.0% | 45.5% | 36.4% | 110000 | 0 | 62970 | -47030 | -42.8%（標本不足） | 65830 | 87.95 | -0.486 |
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
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v2 | S2_core_low_variance | 11 | 0.0% | 36.4% | 36.4% | 110000 | 0 | 28450 | -81550 | -74.1%（標本不足） | 81550 | 37.41 | -1.982 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v2 | S3_quinella_wide_focus | 11 | 0.0% | 27.3% | 27.3% | 110000 | 0 | 13980 | -96020 | -87.3%（標本不足） | 96020 | 22.20 | -3.932 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v2 | S4_trio_leverage | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v2 | S5_adaptive_allocator | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v3 | S1_equal_5types | 11 | 0.0% | 36.4% | 36.4% | 110000 | 0 | 20430 | -89570 | -81.4%（標本不足） | 89570 | 27.00 | -3.016 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v3 | S2_core_low_variance | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v3 | S3_quinella_wide_focus | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v3 | S4_trio_leverage | 11 | 0.0% | 36.4% | 27.3% | 110000 | 0 | 28700 | -81300 | -73.9%（標本不足） | 81300 | 40.45 | -1.827 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v3 | S5_adaptive_allocator | 11 | 0.0% | 27.3% | 27.3% | 110000 | 0 | 16190 | -93810 | -85.3%（標本不足） | 93810 | 30.59 | -2.788 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v2 | S1_equal_5types | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v2 | S2_core_low_variance | 11 | 0.0% | 45.5% | 27.3% | 110000 | 0 | 65850 | -44150 | -40.1%（標本不足） | 58250 | 81.61 | -0.492 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v2 | S3_quinella_wide_focus | 11 | 0.0% | 45.5% | 18.2% | 110000 | 0 | 87090 | -22910 | -20.8%（標本不足） | 44490 | 121.02 | -0.172 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v2 | S4_trio_leverage | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v2 | S5_adaptive_allocator | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v3 | S1_equal_5types | 11 | 0.0% | 45.5% | 18.2% | 110000 | 0 | 68340 | -41660 | -37.9%（標本不足） | 55640 | 81.80 | -0.463 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v3 | S2_core_low_variance | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v3 | S3_quinella_wide_focus | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v3 | S4_trio_leverage | 11 | 0.0% | 45.5% | 18.2% | 110000 | 0 | 77900 | -32100 | -29.2%（標本不足） | 55700 | 104.23 | -0.280 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v3 | S5_adaptive_allocator | 11 | 0.0% | 45.5% | 36.4% | 110000 | 0 | 62970 | -47030 | -42.8%（標本不足） | 65830 | 87.95 | -0.486 |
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
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v2 | S2_core_low_variance | 11 | 0.0% | 36.4% | 36.4% | 110000 | 0 | 28450 | -81550 | -74.1%（標本不足） | 81550 | 37.41 | -1.982 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v2 | S3_quinella_wide_focus | 11 | 0.0% | 27.3% | 27.3% | 110000 | 0 | 13980 | -96020 | -87.3%（標本不足） | 96020 | 22.20 | -3.932 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v2 | S4_trio_leverage | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v2 | S5_adaptive_allocator | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v3 | S1_equal_5types | 11 | 0.0% | 36.4% | 36.4% | 110000 | 0 | 20430 | -89570 | -81.4%（標本不足） | 89570 | 27.00 | -3.016 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v3 | S2_core_low_variance | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v3 | S3_quinella_wide_focus | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v3 | S4_trio_leverage | 11 | 0.0% | 36.4% | 27.3% | 110000 | 0 | 28700 | -81300 | -73.9%（標本不足） | 81300 | 40.45 | -1.827 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v3 | S5_adaptive_allocator | 11 | 0.0% | 27.3% | 27.3% | 110000 | 0 | 16190 | -93810 | -85.3%（標本不足） | 93810 | 30.59 | -2.788 |
| JRA | shadow | race_relative_calibrated_v4 | win_odds_equalized_v1 | S6_equalized_win | 23 | 0.0% | 52.2% | 17.4% | 230000 | 0 | 238650 | 8650 | 3.8%（標本不足） | 70240 | 176.74 | 0.021 |
| NAR | baseline | race_relative_calibrated_v4 | win_odds_equalized_v1 | S6_equalized_win | 10 | 0.0% | 90.0% | 60.0% | 100000 | 0 | 74820 | -25180 | -25.2%（標本不足） | 29460 | 41.98 | -0.600 |
| NAR | shadow | race_relative_calibrated_v4 | win_odds_equalized_v1 | S6_equalized_win | 316 | 0.0% | 82.3% | 59.5% | 3160000 | 55200 | 2478050 | -626750 | -20.2%（-29.4%〜-9.6%） | 722020 | 84.72 | -0.240 |
| NAR | shadow | strong_logistic_c010_v2 | win_odds_equalized_v1 | S6_equalized_win | 10 | 0.0% | 60.0% | 10.0% | 100000 | 0 | 74980 | -25020 | -25.0%（標本不足） | 35030 | 81.55 | -0.307 |
| TOTAL | baseline | race_relative_calibrated_v4 | win_odds_equalized_v1 | S6_equalized_win | 10 | 0.0% | 90.0% | 60.0% | 100000 | 0 | 74820 | -25180 | -25.2%（標本不足） | 29460 | 41.98 | -0.600 |
| TOTAL | shadow | race_relative_calibrated_v4 | win_odds_equalized_v1 | S6_equalized_win | 339 | 0.0% | 80.2% | 56.6% | 3390000 | 55200 | 2716700 | -618100 | -18.5%（-28.0%〜-8.0%） | 722020 | 93.72 | -0.199 |
| TOTAL | shadow | strong_logistic_c010_v2 | win_odds_equalized_v1 | S6_equalized_win | 10 | 0.0% | 60.0% | 10.0% | 100000 | 0 | 74980 | -25020 | -25.0%（標本不足） | 35030 | 81.55 | -0.307 |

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
| NAR | baseline | race_relative_calibrated_v4 | 複勝 | 11 | 5 | 45.5% | 1100 | 0 | 640 | -460 | -41.8% | 490 |
| NAR | baseline | race_relative_calibrated_v4 | 馬連 | 11 | 3 | 27.3% | 3300 | 0 | 2510 | -790 | -23.9% | 1870 |
| NAR | baseline | race_relative_calibrated_v4 | 三連複 | 11 | 2 | 18.2% | 3300 | 0 | 5430 | 2130 | 64.5% | 1500 |
| NAR | baseline | race_relative_calibrated_v4 | ワイド | 11 | 4 | 36.4% | 2200 | 0 | 1230 | -970 | -44.1% | 1490 |
| NAR | baseline | race_relative_calibrated_v4 | 単勝 | 11 | 2 | 18.2% | 1100 | 0 | 770 | -330 | -30.0% | 800 |
| NAR | shadow | race_relative_calibrated_v4 | 複勝 | 369 | 213 | 59.5% | 36900 | 1100 | 29180 | -6620 | -18.5% | 7560 |
| NAR | shadow | race_relative_calibrated_v4 | 馬連 | 369 | 101 | 28.2% | 110700 | 3500 | 59990 | -47210 | -44.0% | 50860 |
| NAR | shadow | race_relative_calibrated_v4 | 三連複 | 369 | 65 | 18.2% | 110700 | 3800 | 61390 | -45510 | -42.6% | 45510 |
| NAR | shadow | race_relative_calibrated_v4 | ワイド | 369 | 146 | 40.8% | 73800 | 2300 | 52300 | -19200 | -26.9% | 22510 |
| NAR | shadow | race_relative_calibrated_v4 | 単勝 | 369 | 108 | 30.2% | 36900 | 1100 | 20830 | -14970 | -41.8% | 15140 |
| NAR | shadow | strong_logistic_c010_v2 | 複勝 | 11 | 4 | 36.4% | 1100 | 0 | 470 | -630 | -57.3% | 630 |
| NAR | shadow | strong_logistic_c010_v2 | 馬連 | 11 | 1 | 9.1% | 3300 | 0 | 230 | -3070 | -93.0% | 3070 |
| NAR | shadow | strong_logistic_c010_v2 | 三連複 | 11 | 1 | 9.1% | 3300 | 0 | 1260 | -2040 | -61.8% | 2400 |
| NAR | shadow | strong_logistic_c010_v2 | ワイド | 11 | 2 | 18.2% | 2200 | 0 | 330 | -1870 | -85.0% | 1870 |
| NAR | shadow | strong_logistic_c010_v2 | 単勝 | 11 | 0 | 0.0% | 1100 | 0 | 0 | -1100 | -100.0% | 1100 |
| TOTAL | baseline | race_relative_calibrated_v4 | 複勝 | 11 | 5 | 45.5% | 1100 | 0 | 640 | -460 | -41.8% | 490 |
| TOTAL | baseline | race_relative_calibrated_v4 | 馬連 | 11 | 3 | 27.3% | 3300 | 0 | 2510 | -790 | -23.9% | 1870 |
| TOTAL | baseline | race_relative_calibrated_v4 | 三連複 | 11 | 2 | 18.2% | 3300 | 0 | 5430 | 2130 | 64.5% | 1500 |
| TOTAL | baseline | race_relative_calibrated_v4 | ワイド | 11 | 4 | 36.4% | 2200 | 0 | 1230 | -970 | -44.1% | 1490 |
| TOTAL | baseline | race_relative_calibrated_v4 | 単勝 | 11 | 2 | 18.2% | 1100 | 0 | 770 | -330 | -30.0% | 800 |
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
| TOTAL | shadow | strong_logistic_c010_v2 | 複勝 | 11 | 4 | 36.4% | 1100 | 0 | 470 | -630 | -57.3% | 630 |
| TOTAL | shadow | strong_logistic_c010_v2 | 馬連 | 11 | 1 | 9.1% | 3300 | 0 | 230 | -3070 | -93.0% | 3070 |
| TOTAL | shadow | strong_logistic_c010_v2 | 三連複 | 11 | 1 | 9.1% | 3300 | 0 | 1260 | -2040 | -61.8% | 2400 |
| TOTAL | shadow | strong_logistic_c010_v2 | ワイド | 11 | 2 | 18.2% | 2200 | 0 | 330 | -1870 | -85.0% | 1870 |
| TOTAL | shadow | strong_logistic_c010_v2 | 単勝 | 11 | 0 | 0.0% | 1100 | 0 | 0 | -1100 | -100.0% | 1100 |

## 直近の精算（20レースまで）

| 発走 | レース | モデル | 戦略 | 印 | 確定上位 | 的中券種 | 投資 | 返還 | 払戻 | 純損益 |
|---|---|---|---|---|---|---|---|---|---|---|
| 12-15 20:50 | NAR nar-20261215-21-12 | race_relative_calibrated_v4 | S1_equal_5types | ◎14 ガルバナム 21.5% / ○3 ビルドラポール 14.9% / ▲2 ワタシデイイデスカ 11.7% / △12 マイネルボス 8.7% / ★5 ハクシュ 8.2% | 1着:12番／2着:1番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 20:50 | NAR nar-20261215-21-12 | race_relative_calibrated_v4 | S2_core_low_variance | ◎14 ガルバナム 21.5% / ○3 ビルドラポール 14.9% / ▲2 ワタシデイイデスカ 11.7% / △12 マイネルボス 8.7% / ★5 ハクシュ 8.2% | 1着:12番／2着:1番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 20:50 | NAR nar-20261215-21-12 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎14 ガルバナム 21.5% / ○3 ビルドラポール 14.9% / ▲2 ワタシデイイデスカ 11.7% / △12 マイネルボス 8.7% / ★5 ハクシュ 8.2% | 1着:12番／2着:1番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 20:50 | NAR nar-20261215-21-12 | race_relative_calibrated_v4 | S4_trio_leverage | ◎14 ガルバナム 21.5% / ○3 ビルドラポール 14.9% / ▲2 ワタシデイイデスカ 11.7% / △12 マイネルボス 8.7% / ★5 ハクシュ 8.2% | 1着:12番／2着:1番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 20:50 | NAR nar-20261215-21-12 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎14 ガルバナム 21.5% / ○3 ビルドラポール 14.9% / ▲2 ワタシデイイデスカ 11.7% / △12 マイネルボス 8.7% / ★5 ハクシュ 8.2% | 1着:12番／2着:1番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 20:50 | NAR nar-20261215-21-12 | race_relative_calibrated_v4 | S6_equalized_win | ◎14 ガルバナム 21.5% / ○3 ビルドラポール 14.9% / ▲2 ワタシデイイデスカ 11.7% / △12 マイネルボス 8.7% / ★5 ハクシュ 8.2% | 1着:12番／2着:1番／3着:3番 | 単勝 | 10000 | 0 | 7280 | -2720 |
| 12-15 20:50 | NAR nar-20261215-21-12 | strong_logistic_c010_v2 | S1_equal_5types | ◎11 ベルノレイズ 13.2% / ○5 ハクシュ 12.4% / ▲13 キタサンシデン 12.3% / △12 マイネルボス 8.7% / ★14 ガルバナム 7.7% | 1着:12番／2着:1番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 20:50 | NAR nar-20261215-21-12 | strong_logistic_c010_v2 | S2_core_low_variance | ◎11 ベルノレイズ 13.2% / ○5 ハクシュ 12.4% / ▲13 キタサンシデン 12.3% / △12 マイネルボス 8.7% / ★14 ガルバナム 7.7% | 1着:12番／2着:1番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 20:50 | NAR nar-20261215-21-12 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎11 ベルノレイズ 13.2% / ○5 ハクシュ 12.4% / ▲13 キタサンシデン 12.3% / △12 マイネルボス 8.7% / ★14 ガルバナム 7.7% | 1着:12番／2着:1番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 20:50 | NAR nar-20261215-21-12 | strong_logistic_c010_v2 | S4_trio_leverage | ◎11 ベルノレイズ 13.2% / ○5 ハクシュ 12.4% / ▲13 キタサンシデン 12.3% / △12 マイネルボス 8.7% / ★14 ガルバナム 7.7% | 1着:12番／2着:1番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 20:50 | NAR nar-20261215-21-12 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎11 ベルノレイズ 13.2% / ○5 ハクシュ 12.4% / ▲13 キタサンシデン 12.3% / △12 マイネルボス 8.7% / ★14 ガルバナム 7.7% | 1着:12番／2着:1番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 20:50 | NAR nar-20261215-21-12 | strong_logistic_c010_v2 | S6_equalized_win | ◎11 ベルノレイズ 13.2% / ○5 ハクシュ 12.4% / ▲13 キタサンシデン 12.3% / △12 マイネルボス 8.7% / ★14 ガルバナム 7.7% | 1着:12番／2着:1番／3着:3番 | 単勝 | 10000 | 0 | 13260 | 3260 |
| 12-15 20:40 | NAR nar-20261215-22-12 | race_relative_calibrated_v4 | S1_equal_5types | ◎8 リュウノアメリカン 55.0% / ○3 カリーノソフィア 9.7% / ▲6 モーモーセオリー 7.5% / △1 ジーティーエナジー 6.6% / ★7 レインボーツリー 5.9% | 1着:9番／2着:4番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 20:40 | NAR nar-20261215-22-12 | race_relative_calibrated_v4 | S2_core_low_variance | ◎8 リュウノアメリカン 55.0% / ○3 カリーノソフィア 9.7% / ▲6 モーモーセオリー 7.5% / △1 ジーティーエナジー 6.6% / ★7 レインボーツリー 5.9% | 1着:9番／2着:4番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 20:40 | NAR nar-20261215-22-12 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎8 リュウノアメリカン 55.0% / ○3 カリーノソフィア 9.7% / ▲6 モーモーセオリー 7.5% / △1 ジーティーエナジー 6.6% / ★7 レインボーツリー 5.9% | 1着:9番／2着:4番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 20:40 | NAR nar-20261215-22-12 | race_relative_calibrated_v4 | S4_trio_leverage | ◎8 リュウノアメリカン 55.0% / ○3 カリーノソフィア 9.7% / ▲6 モーモーセオリー 7.5% / △1 ジーティーエナジー 6.6% / ★7 レインボーツリー 5.9% | 1着:9番／2着:4番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 20:40 | NAR nar-20261215-22-12 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎8 リュウノアメリカン 55.0% / ○3 カリーノソフィア 9.7% / ▲6 モーモーセオリー 7.5% / △1 ジーティーエナジー 6.6% / ★7 レインボーツリー 5.9% | 1着:9番／2着:4番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 20:40 | NAR nar-20261215-22-12 | race_relative_calibrated_v4 | S6_equalized_win | ◎8 リュウノアメリカン 55.0% / ○3 カリーノソフィア 9.7% / ▲6 モーモーセオリー 7.5% / △1 ジーティーエナジー 6.6% / ★7 レインボーツリー 5.9% | 1着:9番／2着:4番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 20:40 | NAR nar-20261215-22-12 | strong_logistic_c010_v2 | S1_equal_5types | ◎8 リュウノアメリカン 31.6% / ○3 カリーノソフィア 13.3% / ▲4 ハートサイン 10.4% / △10 ケーズグロリア 7.1% / ★11 ショウガドマンナカ 6.8% | 1着:9番／2着:4番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 20:40 | NAR nar-20261215-22-12 | strong_logistic_c010_v2 | S2_core_low_variance | ◎8 リュウノアメリカン 31.6% / ○3 カリーノソフィア 13.3% / ▲4 ハートサイン 10.4% / △10 ケーズグロリア 7.1% / ★11 ショウガドマンナカ 6.8% | 1着:9番／2着:4番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 20:40 | NAR nar-20261215-22-12 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎8 リュウノアメリカン 31.6% / ○3 カリーノソフィア 13.3% / ▲4 ハートサイン 10.4% / △10 ケーズグロリア 7.1% / ★11 ショウガドマンナカ 6.8% | 1着:9番／2着:4番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 20:40 | NAR nar-20261215-22-12 | strong_logistic_c010_v2 | S4_trio_leverage | ◎8 リュウノアメリカン 31.6% / ○3 カリーノソフィア 13.3% / ▲4 ハートサイン 10.4% / △10 ケーズグロリア 7.1% / ★11 ショウガドマンナカ 6.8% | 1着:9番／2着:4番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 20:40 | NAR nar-20261215-22-12 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎8 リュウノアメリカン 31.6% / ○3 カリーノソフィア 13.3% / ▲4 ハートサイン 10.4% / △10 ケーズグロリア 7.1% / ★11 ショウガドマンナカ 6.8% | 1着:9番／2着:4番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 20:40 | NAR nar-20261215-22-12 | strong_logistic_c010_v2 | S6_equalized_win | ◎8 リュウノアメリカン 31.6% / ○3 カリーノソフィア 13.3% / ▲4 ハートサイン 10.4% / △10 ケーズグロリア 7.1% / ★11 ショウガドマンナカ 6.8% | 1着:9番／2着:4番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 20:15 | NAR nar-20261215-21-11 | race_relative_calibrated_v4 | S1_equal_5types | ◎11 マイケルマキシマス 33.6% / ○12 アランバローズ 15.8% / ▲13 ベラール 8.5% / △9 パッションクライ 7.2% / ★2 ミラクルヴォイス 6.2% | 1着:12番／2着:1番／3着:11番 | 複勝／ワイド | 10000 | 0 | 6750 | -3250 |
| 12-15 20:15 | NAR nar-20261215-21-11 | race_relative_calibrated_v4 | S2_core_low_variance | ◎11 マイケルマキシマス 33.6% / ○12 アランバローズ 15.8% / ▲13 ベラール 8.5% / △9 パッションクライ 7.2% / ★2 ミラクルヴォイス 6.2% | 1着:12番／2着:1番／3着:11番 | 複勝／ワイド | 10000 | 0 | 9350 | -650 |
| 12-15 20:15 | NAR nar-20261215-21-11 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎11 マイケルマキシマス 33.6% / ○12 アランバローズ 15.8% / ▲13 ベラール 8.5% / △9 パッションクライ 7.2% / ★2 ミラクルヴォイス 6.2% | 1着:12番／2着:1番／3着:11番 | ワイド | 10000 | 0 | 5510 | -4490 |
| 12-15 20:15 | NAR nar-20261215-21-11 | race_relative_calibrated_v4 | S4_trio_leverage | ◎11 マイケルマキシマス 33.6% / ○12 アランバローズ 15.8% / ▲13 ベラール 8.5% / △9 パッションクライ 7.2% / ★2 ミラクルヴォイス 6.2% | 1着:12番／2着:1番／3着:11番 | 複勝／ワイド | 10000 | 0 | 10900 | 900 |
| 12-15 20:15 | NAR nar-20261215-21-11 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎11 マイケルマキシマス 33.6% / ○12 アランバローズ 15.8% / ▲13 ベラール 8.5% / △9 パッションクライ 7.2% / ★2 ミラクルヴォイス 6.2% | 1着:12番／2着:1番／3着:11番 | ワイド | 10000 | 0 | 5510 | -4490 |
| 12-15 20:15 | NAR nar-20261215-21-11 | race_relative_calibrated_v4 | S6_equalized_win | ◎11 マイケルマキシマス 33.6% / ○12 アランバローズ 15.8% / ▲13 ベラール 8.5% / △9 パッションクライ 7.2% / ★2 ミラクルヴォイス 6.2% | 1着:12番／2着:1番／3着:11番 | 単勝 | 10000 | 0 | 11050 | 1050 |
| 12-15 20:15 | NAR nar-20261215-21-11 | strong_logistic_c010_v2 | S1_equal_5types | ◎11 マイケルマキシマス 16.1% / ○12 アランバローズ 11.3% / ▲5 ゴールドレガシー 8.1% / △6 リコールガー 7.7% / ★1 ナイトオブファイア 7.6% | 1着:12番／2着:1番／3着:11番 | 複勝／ワイド | 10000 | 0 | 6750 | -3250 |
| 12-15 20:15 | NAR nar-20261215-21-11 | strong_logistic_c010_v2 | S2_core_low_variance | ◎11 マイケルマキシマス 16.1% / ○12 アランバローズ 11.3% / ▲5 ゴールドレガシー 8.1% / △6 リコールガー 7.7% / ★1 ナイトオブファイア 7.6% | 1着:12番／2着:1番／3着:11番 | 複勝／ワイド | 10000 | 0 | 9350 | -650 |
| 12-15 20:15 | NAR nar-20261215-21-11 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎11 マイケルマキシマス 16.1% / ○12 アランバローズ 11.3% / ▲5 ゴールドレガシー 8.1% / △6 リコールガー 7.7% / ★1 ナイトオブファイア 7.6% | 1着:12番／2着:1番／3着:11番 | ワイド | 10000 | 0 | 4750 | -5250 |
| 12-15 20:15 | NAR nar-20261215-21-11 | strong_logistic_c010_v2 | S4_trio_leverage | ◎11 マイケルマキシマス 16.1% / ○12 アランバローズ 11.3% / ▲5 ゴールドレガシー 8.1% / △6 リコールガー 7.7% / ★1 ナイトオブファイア 7.6% | 1着:12番／2着:1番／3着:11番 | 複勝／ワイド | 10000 | 0 | 10900 | 900 |
| 12-15 20:15 | NAR nar-20261215-21-11 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎11 マイケルマキシマス 16.1% / ○12 アランバローズ 11.3% / ▲5 ゴールドレガシー 8.1% / △6 リコールガー 7.7% / ★1 ナイトオブファイア 7.6% | 1着:12番／2着:1番／3着:11番 | ワイド | 10000 | 0 | 8740 | -1260 |
| 12-15 20:15 | NAR nar-20261215-21-11 | strong_logistic_c010_v2 | S6_equalized_win | ◎11 マイケルマキシマス 16.1% / ○12 アランバローズ 11.3% / ▲5 ゴールドレガシー 8.1% / △6 リコールガー 7.7% / ★1 ナイトオブファイア 7.6% | 1着:12番／2着:1番／3着:11番 | 単勝 | 10000 | 0 | 10030 | 30 |
| 12-15 20:05 | NAR nar-20261215-22-11 | race_relative_calibrated_v4 | S1_equal_5types | ◎11 ミラコロエクラ 26.0% / ○2 ジーティーユウビ 19.9% / ▲10 ミヅルーラー 12.6% / △3 ライズタイガ 10.8% / ★9 ドーンコスモ 9.1% | 1着:10番／2着:3番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 20:05 | NAR nar-20261215-22-11 | race_relative_calibrated_v4 | S2_core_low_variance | ◎11 ミラコロエクラ 26.0% / ○2 ジーティーユウビ 19.9% / ▲10 ミヅルーラー 12.6% / △3 ライズタイガ 10.8% / ★9 ドーンコスモ 9.1% | 1着:10番／2着:3番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 20:05 | NAR nar-20261215-22-11 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎11 ミラコロエクラ 26.0% / ○2 ジーティーユウビ 19.9% / ▲10 ミヅルーラー 12.6% / △3 ライズタイガ 10.8% / ★9 ドーンコスモ 9.1% | 1着:10番／2着:3番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 20:05 | NAR nar-20261215-22-11 | race_relative_calibrated_v4 | S4_trio_leverage | ◎11 ミラコロエクラ 26.0% / ○2 ジーティーユウビ 19.9% / ▲10 ミヅルーラー 12.6% / △3 ライズタイガ 10.8% / ★9 ドーンコスモ 9.1% | 1着:10番／2着:3番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 20:05 | NAR nar-20261215-22-11 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎11 ミラコロエクラ 26.0% / ○2 ジーティーユウビ 19.9% / ▲10 ミヅルーラー 12.6% / △3 ライズタイガ 10.8% / ★9 ドーンコスモ 9.1% | 1着:10番／2着:3番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 20:05 | NAR nar-20261215-22-11 | race_relative_calibrated_v4 | S6_equalized_win | ◎11 ミラコロエクラ 26.0% / ○2 ジーティーユウビ 19.9% / ▲10 ミヅルーラー 12.6% / △3 ライズタイガ 10.8% / ★9 ドーンコスモ 9.1% | 1着:10番／2着:3番／3着:7番 | 単勝 | 10000 | 0 | 5460 | -4540 |
| 12-15 20:05 | NAR nar-20261215-22-11 | strong_logistic_c010_v2 | S1_equal_5types | ◎11 ミラコロエクラ 23.1% / ○3 ライズタイガ 16.6% / ▲5 シントーツバキ 10.8% / △7 レギウス 9.6% / ★4 ゼローソ 7.8% | 1着:10番／2着:3番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 20:05 | NAR nar-20261215-22-11 | strong_logistic_c010_v2 | S2_core_low_variance | ◎11 ミラコロエクラ 23.1% / ○3 ライズタイガ 16.6% / ▲5 シントーツバキ 10.8% / △7 レギウス 9.6% / ★4 ゼローソ 7.8% | 1着:10番／2着:3番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 20:05 | NAR nar-20261215-22-11 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎11 ミラコロエクラ 23.1% / ○3 ライズタイガ 16.6% / ▲5 シントーツバキ 10.8% / △7 レギウス 9.6% / ★4 ゼローソ 7.8% | 1着:10番／2着:3番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 20:05 | NAR nar-20261215-22-11 | strong_logistic_c010_v2 | S4_trio_leverage | ◎11 ミラコロエクラ 23.1% / ○3 ライズタイガ 16.6% / ▲5 シントーツバキ 10.8% / △7 レギウス 9.6% / ★4 ゼローソ 7.8% | 1着:10番／2着:3番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 20:05 | NAR nar-20261215-22-11 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎11 ミラコロエクラ 23.1% / ○3 ライズタイガ 16.6% / ▲5 シントーツバキ 10.8% / △7 レギウス 9.6% / ★4 ゼローソ 7.8% | 1着:10番／2着:3番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 20:05 | NAR nar-20261215-22-11 | strong_logistic_c010_v2 | S6_equalized_win | ◎11 ミラコロエクラ 23.1% / ○3 ライズタイガ 16.6% / ▲5 シントーツバキ 10.8% / △7 レギウス 9.6% / ★4 ゼローソ 7.8% | 1着:10番／2着:3番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 19:40 | NAR nar-20261215-21-10 | race_relative_calibrated_v4 | S1_equal_5types | ◎8 ヴィトーリアヘーザ 30.6% / ○7 エンゲルリート 21.2% / ▲4 カルダモンロール 15.9% / △1 ゴールデンカガヤ 8.8% / ★9 タッカーバリアント 8.5% | 1着:4番／2着:7番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 19:40 | NAR nar-20261215-21-10 | race_relative_calibrated_v4 | S2_core_low_variance | ◎8 ヴィトーリアヘーザ 30.6% / ○7 エンゲルリート 21.2% / ▲4 カルダモンロール 15.9% / △1 ゴールデンカガヤ 8.8% / ★9 タッカーバリアント 8.5% | 1着:4番／2着:7番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 19:40 | NAR nar-20261215-21-10 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎8 ヴィトーリアヘーザ 30.6% / ○7 エンゲルリート 21.2% / ▲4 カルダモンロール 15.9% / △1 ゴールデンカガヤ 8.8% / ★9 タッカーバリアント 8.5% | 1着:4番／2着:7番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 19:40 | NAR nar-20261215-21-10 | race_relative_calibrated_v4 | S4_trio_leverage | ◎8 ヴィトーリアヘーザ 30.6% / ○7 エンゲルリート 21.2% / ▲4 カルダモンロール 15.9% / △1 ゴールデンカガヤ 8.8% / ★9 タッカーバリアント 8.5% | 1着:4番／2着:7番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 19:40 | NAR nar-20261215-21-10 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎8 ヴィトーリアヘーザ 30.6% / ○7 エンゲルリート 21.2% / ▲4 カルダモンロール 15.9% / △1 ゴールデンカガヤ 8.8% / ★9 タッカーバリアント 8.5% | 1着:4番／2着:7番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 19:40 | NAR nar-20261215-21-10 | strong_logistic_c010_v2 | S1_equal_5types | ◎7 エンゲルリート 22.4% / ○9 タッカーバリアント 14.0% / ▲8 ヴィトーリアヘーザ 11.4% / △3 ミスフォルテ 9.5% / ★10 サダージ 9.3% | 1着:4番／2着:7番／3着:1番 | 複勝 | 10000 | 0 | 3300 | -6700 |
| 12-15 19:40 | NAR nar-20261215-21-10 | strong_logistic_c010_v2 | S2_core_low_variance | ◎7 エンゲルリート 22.4% / ○9 タッカーバリアント 14.0% / ▲8 ヴィトーリアヘーザ 11.4% / △3 ミスフォルテ 9.5% / ★10 サダージ 9.3% | 1着:4番／2着:7番／3着:1番 | 複勝 | 10000 | 0 | 5500 | -4500 |
| 12-15 19:40 | NAR nar-20261215-21-10 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎7 エンゲルリート 22.4% / ○9 タッカーバリアント 14.0% / ▲8 ヴィトーリアヘーザ 11.4% / △3 ミスフォルテ 9.5% / ★10 サダージ 9.3% | 1着:4番／2着:7番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 19:40 | NAR nar-20261215-21-10 | strong_logistic_c010_v2 | S4_trio_leverage | ◎7 エンゲルリート 22.4% / ○9 タッカーバリアント 14.0% / ▲8 ヴィトーリアヘーザ 11.4% / △3 ミスフォルテ 9.5% / ★10 サダージ 9.3% | 1着:4番／2着:7番／3着:1番 | 複勝 | 10000 | 0 | 4400 | -5600 |
| 12-15 19:40 | NAR nar-20261215-21-10 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎7 エンゲルリート 22.4% / ○9 タッカーバリアント 14.0% / ▲8 ヴィトーリアヘーザ 11.4% / △3 ミスフォルテ 9.5% / ★10 サダージ 9.3% | 1着:4番／2着:7番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 19:30 | NAR nar-20261215-22-10 | race_relative_calibrated_v4 | S1_equal_5types | ◎4 フェリーニ 27.6% / ○8 ジェッディンデデン 10.4% / ▲2 シュガーシャック 8.2% / △5 ダイユウアドバンス 8.1% / ★1 シルバーニース 7.2% | 1着:8番／2着:4番／3着:5番 | 複勝／馬連／ワイド | 10000 | 0 | 7610 | -2390 |
| 12-15 19:30 | NAR nar-20261215-22-10 | race_relative_calibrated_v4 | S2_core_low_variance | ◎4 フェリーニ 27.6% / ○8 ジェッディンデデン 10.4% / ▲2 シュガーシャック 8.2% / △5 ダイユウアドバンス 8.1% / ★1 シルバーニース 7.2% | 1着:8番／2着:4番／3着:5番 | 複勝／ワイド | 10000 | 0 | 8200 | -1800 |
| 12-15 19:30 | NAR nar-20261215-22-10 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎4 フェリーニ 27.6% / ○8 ジェッディンデデン 10.4% / ▲2 シュガーシャック 8.2% / △5 ダイユウアドバンス 8.1% / ★1 シルバーニース 7.2% | 1着:8番／2着:4番／3着:5番 | 馬連／ワイド | 10000 | 0 | 38240 | 28240 |
| 12-15 19:30 | NAR nar-20261215-22-10 | race_relative_calibrated_v4 | S4_trio_leverage | ◎4 フェリーニ 27.6% / ○8 ジェッディンデデン 10.4% / ▲2 シュガーシャック 8.2% / △5 ダイユウアドバンス 8.1% / ★1 シルバーニース 7.2% | 1着:8番／2着:4番／3着:5番 | 複勝／ワイド | 10000 | 0 | 9800 | -200 |
| 12-15 19:30 | NAR nar-20261215-22-10 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎4 フェリーニ 27.6% / ○8 ジェッディンデデン 10.4% / ▲2 シュガーシャック 8.2% / △5 ダイユウアドバンス 8.1% / ★1 シルバーニース 7.2% | 1着:8番／2着:4番／3着:5番 | ワイド／馬連 | 10000 | 0 | 9940 | -60 |
| 12-15 19:30 | NAR nar-20261215-22-10 | race_relative_calibrated_v4 | S6_equalized_win | ◎4 フェリーニ 27.6% / ○8 ジェッディンデデン 10.4% / ▲2 シュガーシャック 8.2% / △5 ダイユウアドバンス 8.1% / ★1 シルバーニース 7.2% | 1着:8番／2着:4番／3着:5番 | 単勝 | 10000 | 0 | 4140 | -5860 |
| 12-15 19:30 | NAR nar-20261215-22-10 | strong_logistic_c010_v2 | S1_equal_5types | ◎4 フェリーニ 18.3% / ○11 ハナイロマヒナ 12.7% / ▲9 モンロワイヤル 8.3% / △8 ジェッディンデデン 8.1% / ★2 シュガーシャック 8.0% | 1着:8番／2着:4番／3着:5番 | 複勝／馬連 | 10000 | 0 | 4680 | -5320 |
| 12-15 19:30 | NAR nar-20261215-22-10 | strong_logistic_c010_v2 | S2_core_low_variance | ◎4 フェリーニ 18.3% / ○11 ハナイロマヒナ 12.7% / ▲9 モンロワイヤル 8.3% / △8 ジェッディンデデン 8.1% / ★2 シュガーシャック 8.0% | 1着:8番／2着:4番／3着:5番 | 複勝 | 10000 | 0 | 5500 | -4500 |
| 12-15 19:30 | NAR nar-20261215-22-10 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎4 フェリーニ 18.3% / ○11 ハナイロマヒナ 12.7% / ▲9 モンロワイヤル 8.3% / △8 ジェッディンデデン 8.1% / ★2 シュガーシャック 8.0% | 1着:8番／2着:4番／3着:5番 | 馬連／ワイド | 10000 | 0 | 5590 | -4410 |
| 12-15 19:30 | NAR nar-20261215-22-10 | strong_logistic_c010_v2 | S4_trio_leverage | ◎4 フェリーニ 18.3% / ○11 ハナイロマヒナ 12.7% / ▲9 モンロワイヤル 8.3% / △8 ジェッディンデデン 8.1% / ★2 シュガーシャック 8.0% | 1着:8番／2着:4番／3着:5番 | 複勝 | 10000 | 0 | 4400 | -5600 |
| 12-15 19:30 | NAR nar-20261215-22-10 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎4 フェリーニ 18.3% / ○11 ハナイロマヒナ 12.7% / ▲9 モンロワイヤル 8.3% / △8 ジェッディンデデン 8.1% / ★2 シュガーシャック 8.0% | 1着:8番／2着:4番／3着:5番 | 馬連 | 10000 | 0 | 1150 | -8850 |
| 12-15 19:30 | NAR nar-20261215-22-10 | strong_logistic_c010_v2 | S6_equalized_win | ◎4 フェリーニ 18.3% / ○11 ハナイロマヒナ 12.7% / ▲9 モンロワイヤル 8.3% / △8 ジェッディンデデン 8.1% / ★2 シュガーシャック 8.0% | 1着:8番／2着:4番／3着:5番 | 単勝 | 10000 | 0 | 4140 | -5860 |
| 12-15 19:05 | NAR nar-20261215-21-09 | race_relative_calibrated_v4 | S1_equal_5types | ◎13 ダンタリオン 23.9% / ○5 テンクウノカガヤキ 21.1% / ▲1 コタダブル 8.2% / △4 ノーブルクリード 8.0% / ★14 コルネットロッソ 5.9% | 1着:5番／2着:4番／3着:10番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 19:05 | NAR nar-20261215-21-09 | race_relative_calibrated_v4 | S2_core_low_variance | ◎13 ダンタリオン 23.9% / ○5 テンクウノカガヤキ 21.1% / ▲1 コタダブル 8.2% / △4 ノーブルクリード 8.0% / ★14 コルネットロッソ 5.9% | 1着:5番／2着:4番／3着:10番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 19:05 | NAR nar-20261215-21-09 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎13 ダンタリオン 23.9% / ○5 テンクウノカガヤキ 21.1% / ▲1 コタダブル 8.2% / △4 ノーブルクリード 8.0% / ★14 コルネットロッソ 5.9% | 1着:5番／2着:4番／3着:10番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 19:05 | NAR nar-20261215-21-09 | race_relative_calibrated_v4 | S4_trio_leverage | ◎13 ダンタリオン 23.9% / ○5 テンクウノカガヤキ 21.1% / ▲1 コタダブル 8.2% / △4 ノーブルクリード 8.0% / ★14 コルネットロッソ 5.9% | 1着:5番／2着:4番／3着:10番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 19:05 | NAR nar-20261215-21-09 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎13 ダンタリオン 23.9% / ○5 テンクウノカガヤキ 21.1% / ▲1 コタダブル 8.2% / △4 ノーブルクリード 8.0% / ★14 コルネットロッソ 5.9% | 1着:5番／2着:4番／3着:10番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 19:05 | NAR nar-20261215-21-09 | race_relative_calibrated_v4 | S6_equalized_win | ◎13 ダンタリオン 23.9% / ○5 テンクウノカガヤキ 21.1% / ▲1 コタダブル 8.2% / △4 ノーブルクリード 8.0% / ★14 コルネットロッソ 5.9% | 1着:5番／2着:4番／3着:10番 | 単勝 | 10000 | 0 | 7680 | -2320 |
| 12-15 19:05 | NAR nar-20261215-21-09 | strong_logistic_c010_v2 | S1_equal_5types | ◎13 ダンタリオン 20.2% / ○14 コルネットロッソ 10.6% / ▲5 テンクウノカガヤキ 10.2% / △4 ノーブルクリード 8.9% / ★8 シゲルオトコギ 7.9% | 1着:5番／2着:4番／3着:10番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 19:05 | NAR nar-20261215-21-09 | strong_logistic_c010_v2 | S2_core_low_variance | ◎13 ダンタリオン 20.2% / ○14 コルネットロッソ 10.6% / ▲5 テンクウノカガヤキ 10.2% / △4 ノーブルクリード 8.9% / ★8 シゲルオトコギ 7.9% | 1着:5番／2着:4番／3着:10番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 19:05 | NAR nar-20261215-21-09 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎13 ダンタリオン 20.2% / ○14 コルネットロッソ 10.6% / ▲5 テンクウノカガヤキ 10.2% / △4 ノーブルクリード 8.9% / ★8 シゲルオトコギ 7.9% | 1着:5番／2着:4番／3着:10番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 19:05 | NAR nar-20261215-21-09 | strong_logistic_c010_v2 | S4_trio_leverage | ◎13 ダンタリオン 20.2% / ○14 コルネットロッソ 10.6% / ▲5 テンクウノカガヤキ 10.2% / △4 ノーブルクリード 8.9% / ★8 シゲルオトコギ 7.9% | 1着:5番／2着:4番／3着:10番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 19:05 | NAR nar-20261215-21-09 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎13 ダンタリオン 20.2% / ○14 コルネットロッソ 10.6% / ▲5 テンクウノカガヤキ 10.2% / △4 ノーブルクリード 8.9% / ★8 シゲルオトコギ 7.9% | 1着:5番／2着:4番／3着:10番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 19:05 | NAR nar-20261215-21-09 | strong_logistic_c010_v2 | S6_equalized_win | ◎13 ダンタリオン 20.2% / ○14 コルネットロッソ 10.6% / ▲5 テンクウノカガヤキ 10.2% / △4 ノーブルクリード 8.9% / ★8 シゲルオトコギ 7.9% | 1着:5番／2着:4番／3着:10番 | 単勝 | 10000 | 0 | 10800 | 800 |
| 12-15 18:55 | NAR nar-20261215-22-09 | race_relative_calibrated_v4 | S1_equal_5types | ◎5 ピストルスター 52.6% / ○1 ハングローズ 25.0% / ▲6 リュウジンオー 5.3% / △10 ブエノスオプティマ 4.9% / ★2 ユイノコキュウ 3.4% | 1着:10番／2着:5番／3着:1番 | 複勝／馬連／ワイド | 10000 | 0 | 15780 | 5780 |
| 12-15 18:55 | NAR nar-20261215-22-09 | race_relative_calibrated_v4 | S2_core_low_variance | ◎5 ピストルスター 52.6% / ○1 ハングローズ 25.0% / ▲6 リュウジンオー 5.3% / △10 ブエノスオプティマ 4.9% / ★2 ユイノコキュウ 3.4% | 1着:10番／2着:5番／3着:1番 | 複勝／ワイド | 10000 | 0 | 8100 | -1900 |
| 12-15 18:55 | NAR nar-20261215-22-09 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎5 ピストルスター 52.6% / ○1 ハングローズ 25.0% / ▲6 リュウジンオー 5.3% / △10 ブエノスオプティマ 4.9% / ★2 ユイノコキュウ 3.4% | 1着:10番／2着:5番／3着:1番 | 馬連／ワイド | 10000 | 0 | 17180 | 7180 |
| 12-15 18:55 | NAR nar-20261215-22-09 | race_relative_calibrated_v4 | S4_trio_leverage | ◎5 ピストルスター 52.6% / ○1 ハングローズ 25.0% / ▲6 リュウジンオー 5.3% / △10 ブエノスオプティマ 4.9% / ★2 ユイノコキュウ 3.4% | 1着:10番／2着:5番／3着:1番 | 複勝／ワイド | 10000 | 0 | 9000 | -1000 |
| 12-15 18:55 | NAR nar-20261215-22-09 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎5 ピストルスター 52.6% / ○1 ハングローズ 25.0% / ▲6 リュウジンオー 5.3% / △10 ブエノスオプティマ 4.9% / ★2 ユイノコキュウ 3.4% | 1着:10番／2着:5番／3着:1番 | 馬連／複勝 | 10000 | 0 | 9120 | -880 |
| 12-15 18:55 | NAR nar-20261215-22-09 | race_relative_calibrated_v4 | S6_equalized_win | ◎5 ピストルスター 52.6% / ○1 ハングローズ 25.0% / ▲6 リュウジンオー 5.3% / △10 ブエノスオプティマ 4.9% / ★2 ユイノコキュウ 3.4% | 1着:10番／2着:5番／3着:1番 | 単勝 | 10000 | 0 | 5810 | -4190 |
| 12-15 18:55 | NAR nar-20261215-22-09 | strong_logistic_c010_v2 | S1_equal_5types | ◎5 ピストルスター 18.9% / ○1 ハングローズ 18.8% / ▲2 ユイノコキュウ 14.5% / △8 セッカチケーン 9.5% / ★7 ソウルユニバンス 8.0% | 1着:10番／2着:5番／3着:1番 | 複勝／ワイド | 10000 | 0 | 5700 | -4300 |
| 12-15 18:55 | NAR nar-20261215-22-09 | strong_logistic_c010_v2 | S2_core_low_variance | ◎5 ピストルスター 18.9% / ○1 ハングローズ 18.8% / ▲2 ユイノコキュウ 14.5% / △8 セッカチケーン 9.5% / ★7 ソウルユニバンス 8.0% | 1着:10番／2着:5番／3着:1番 | 複勝／ワイド | 10000 | 0 | 8100 | -1900 |
| 12-15 18:55 | NAR nar-20261215-22-09 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎5 ピストルスター 18.9% / ○1 ハングローズ 18.8% / ▲2 ユイノコキュウ 14.5% / △8 セッカチケーン 9.5% / ★7 ソウルユニバンス 8.0% | 1着:10番／2着:5番／3着:1番 | ワイド | 10000 | 0 | 3640 | -6360 |
| 12-15 18:55 | NAR nar-20261215-22-09 | strong_logistic_c010_v2 | S4_trio_leverage | ◎5 ピストルスター 18.9% / ○1 ハングローズ 18.8% / ▲2 ユイノコキュウ 14.5% / △8 セッカチケーン 9.5% / ★7 ソウルユニバンス 8.0% | 1着:10番／2着:5番／3着:1番 | 複勝／ワイド | 10000 | 0 | 9000 | -1000 |
| 12-15 18:55 | NAR nar-20261215-22-09 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎5 ピストルスター 18.9% / ○1 ハングローズ 18.8% / ▲2 ユイノコキュウ 14.5% / △8 セッカチケーン 9.5% / ★7 ソウルユニバンス 8.0% | 1着:10番／2着:5番／3着:1番 | ワイド | 10000 | 0 | 6300 | -3700 |
| 12-15 18:55 | NAR nar-20261215-22-09 | strong_logistic_c010_v2 | S6_equalized_win | ◎5 ピストルスター 18.9% / ○1 ハングローズ 18.8% / ▲2 ユイノコキュウ 14.5% / △8 セッカチケーン 9.5% / ★7 ソウルユニバンス 8.0% | 1着:10番／2着:5番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 18:30 | NAR nar-20261215-21-08 | race_relative_calibrated_v4 | S1_equal_5types | ◎10 ロックマイソウル 22.6% / ○8 ギガントマキア 18.9% / ▲5 プレストヴィーナス 17.3% / △3 ゴーオールザウェイ 10.8% / ★9 サウンドプリモ 6.8% | 1着:10番／2着:3番／3着:9番 | 単勝／複勝／馬連 | 10000 | 0 | 16700 | 6700 |
| 12-15 18:30 | NAR nar-20261215-21-08 | race_relative_calibrated_v4 | S2_core_low_variance | ◎10 ロックマイソウル 22.6% / ○8 ギガントマキア 18.9% / ▲5 プレストヴィーナス 17.3% / △3 ゴーオールザウェイ 10.8% / ★9 サウンドプリモ 6.8% | 1着:10番／2着:3番／3着:9番 | 複勝／単勝 | 10000 | 0 | 16100 | 6100 |
| 12-15 18:30 | NAR nar-20261215-21-08 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎10 ロックマイソウル 22.6% / ○8 ギガントマキア 18.9% / ▲5 プレストヴィーナス 17.3% / △3 ゴーオールザウェイ 10.8% / ★9 サウンドプリモ 6.8% | 1着:10番／2着:3番／3着:9番 | 馬連／ワイド | 10000 | 0 | 9600 | -400 |
| 12-15 18:30 | NAR nar-20261215-21-08 | race_relative_calibrated_v4 | S4_trio_leverage | ◎10 ロックマイソウル 22.6% / ○8 ギガントマキア 18.9% / ▲5 プレストヴィーナス 17.3% / △3 ゴーオールザウェイ 10.8% / ★9 サウンドプリモ 6.8% | 1着:10番／2着:3番／3着:9番 | 単勝／複勝 | 10000 | 0 | 14600 | 4600 |
| 12-15 18:30 | NAR nar-20261215-21-08 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎10 ロックマイソウル 22.6% / ○8 ギガントマキア 18.9% / ▲5 プレストヴィーナス 17.3% / △3 ゴーオールザウェイ 10.8% / ★9 サウンドプリモ 6.8% | 1着:10番／2着:3番／3着:9番 | ワイド／馬連 | 10000 | 0 | 9600 | -400 |
| 12-15 18:30 | NAR nar-20261215-21-08 | race_relative_calibrated_v4 | S6_equalized_win | ◎10 ロックマイソウル 22.6% / ○8 ギガントマキア 18.9% / ▲5 プレストヴィーナス 17.3% / △3 ゴーオールザウェイ 10.8% / ★9 サウンドプリモ 6.8% | 1着:10番／2着:3番／3着:9番 | 単勝 | 10000 | 0 | 12470 | 2470 |
| 12-15 18:30 | NAR nar-20261215-21-08 | strong_logistic_c010_v2 | S1_equal_5types | ◎8 ギガントマキア 15.3% / ○12 フラワーガールエス 11.9% / ▲4 ベストツッキー 10.7% / △10 ロックマイソウル 10.3% / ★9 サウンドプリモ 9.0% | 1着:10番／2着:3番／3着:9番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 18:30 | NAR nar-20261215-21-08 | strong_logistic_c010_v2 | S2_core_low_variance | ◎8 ギガントマキア 15.3% / ○12 フラワーガールエス 11.9% / ▲4 ベストツッキー 10.7% / △10 ロックマイソウル 10.3% / ★9 サウンドプリモ 9.0% | 1着:10番／2着:3番／3着:9番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 18:30 | NAR nar-20261215-21-08 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎8 ギガントマキア 15.3% / ○12 フラワーガールエス 11.9% / ▲4 ベストツッキー 10.7% / △10 ロックマイソウル 10.3% / ★9 サウンドプリモ 9.0% | 1着:10番／2着:3番／3着:9番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 18:30 | NAR nar-20261215-21-08 | strong_logistic_c010_v2 | S4_trio_leverage | ◎8 ギガントマキア 15.3% / ○12 フラワーガールエス 11.9% / ▲4 ベストツッキー 10.7% / △10 ロックマイソウル 10.3% / ★9 サウンドプリモ 9.0% | 1着:10番／2着:3番／3着:9番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 18:30 | NAR nar-20261215-21-08 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎8 ギガントマキア 15.3% / ○12 フラワーガールエス 11.9% / ▲4 ベストツッキー 10.7% / △10 ロックマイソウル 10.3% / ★9 サウンドプリモ 9.0% | 1着:10番／2着:3番／3着:9番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 18:30 | NAR nar-20261215-21-08 | strong_logistic_c010_v2 | S6_equalized_win | ◎8 ギガントマキア 15.3% / ○12 フラワーガールエス 11.9% / ▲4 ベストツッキー 10.7% / △10 ロックマイソウル 10.3% / ★9 サウンドプリモ 9.0% | 1着:10番／2着:3番／3着:9番 | 単勝 | 10000 | 0 | 24510 | 14510 |
| 12-15 18:20 | NAR nar-20261215-22-08 | race_relative_calibrated_v4 | S1_equal_5types | ◎7 ウレシイゴサン 26.9% / ○2 デルマニンフ 20.9% / ▲8 プレストバローズ 18.4% / △3 ピカピカピロコ 8.2% / ★5 ドリームスパート 7.5% | 1着:2番／2着:3番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 18:20 | NAR nar-20261215-22-08 | race_relative_calibrated_v4 | S2_core_low_variance | ◎7 ウレシイゴサン 26.9% / ○2 デルマニンフ 20.9% / ▲8 プレストバローズ 18.4% / △3 ピカピカピロコ 8.2% / ★5 ドリームスパート 7.5% | 1着:2番／2着:3番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 18:20 | NAR nar-20261215-22-08 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎7 ウレシイゴサン 26.9% / ○2 デルマニンフ 20.9% / ▲8 プレストバローズ 18.4% / △3 ピカピカピロコ 8.2% / ★5 ドリームスパート 7.5% | 1着:2番／2着:3番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 18:20 | NAR nar-20261215-22-08 | race_relative_calibrated_v4 | S4_trio_leverage | ◎7 ウレシイゴサン 26.9% / ○2 デルマニンフ 20.9% / ▲8 プレストバローズ 18.4% / △3 ピカピカピロコ 8.2% / ★5 ドリームスパート 7.5% | 1着:2番／2着:3番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 18:20 | NAR nar-20261215-22-08 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎7 ウレシイゴサン 26.9% / ○2 デルマニンフ 20.9% / ▲8 プレストバローズ 18.4% / △3 ピカピカピロコ 8.2% / ★5 ドリームスパート 7.5% | 1着:2番／2着:3番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 18:20 | NAR nar-20261215-22-08 | race_relative_calibrated_v4 | S6_equalized_win | ◎7 ウレシイゴサン 26.9% / ○2 デルマニンフ 20.9% / ▲8 プレストバローズ 18.4% / △3 ピカピカピロコ 8.2% / ★5 ドリームスパート 7.5% | 1着:2番／2着:3番／3着:4番 | 単勝 | 10000 | 0 | 6650 | -3350 |
| 12-15 18:20 | NAR nar-20261215-22-08 | strong_logistic_c010_v2 | S1_equal_5types | ◎8 プレストバローズ 24.5% / ○5 ドリームスパート 19.5% / ▲9 マイラブジャック 11.4% / △7 ウレシイゴサン 10.2% / ★3 ピカピカピロコ 9.6% | 1着:2番／2着:3番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 18:20 | NAR nar-20261215-22-08 | strong_logistic_c010_v2 | S2_core_low_variance | ◎8 プレストバローズ 24.5% / ○5 ドリームスパート 19.5% / ▲9 マイラブジャック 11.4% / △7 ウレシイゴサン 10.2% / ★3 ピカピカピロコ 9.6% | 1着:2番／2着:3番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 18:20 | NAR nar-20261215-22-08 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎8 プレストバローズ 24.5% / ○5 ドリームスパート 19.5% / ▲9 マイラブジャック 11.4% / △7 ウレシイゴサン 10.2% / ★3 ピカピカピロコ 9.6% | 1着:2番／2着:3番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 18:20 | NAR nar-20261215-22-08 | strong_logistic_c010_v2 | S4_trio_leverage | ◎8 プレストバローズ 24.5% / ○5 ドリームスパート 19.5% / ▲9 マイラブジャック 11.4% / △7 ウレシイゴサン 10.2% / ★3 ピカピカピロコ 9.6% | 1着:2番／2着:3番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 18:20 | NAR nar-20261215-22-08 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎8 プレストバローズ 24.5% / ○5 ドリームスパート 19.5% / ▲9 マイラブジャック 11.4% / △7 ウレシイゴサン 10.2% / ★3 ピカピカピロコ 9.6% | 1着:2番／2着:3番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 18:20 | NAR nar-20261215-22-08 | strong_logistic_c010_v2 | S6_equalized_win | ◎8 プレストバローズ 24.5% / ○5 ドリームスパート 19.5% / ▲9 マイラブジャック 11.4% / △7 ウレシイゴサン 10.2% / ★3 ピカピカピロコ 9.6% | 1着:2番／2着:3番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 18:00 | NAR nar-20261215-21-07 | race_relative_calibrated_v4 | S1_equal_5types | ◎1 リコータイフォン 20.3% / ○8 ヤマニンエボルブ 17.0% / ▲11 ヒソカ 16.8% / △9 フクシマジンロッソ 10.4% / ★3 バーヴァンシー 8.1% | 1着:1番／2着:4番／3着:8番 | 単勝／複勝／ワイド | 10000 | 0 | 21500 | 11500 |
| 12-15 18:00 | NAR nar-20261215-21-07 | race_relative_calibrated_v4 | S2_core_low_variance | ◎1 リコータイフォン 20.3% / ○8 ヤマニンエボルブ 17.0% / ▲11 ヒソカ 16.8% / △9 フクシマジンロッソ 10.4% / ★3 バーヴァンシー 8.1% | 1着:1番／2着:4番／3着:8番 | 複勝／単勝／ワイド | 10000 | 0 | 24100 | 14100 |
| 12-15 18:00 | NAR nar-20261215-21-07 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎1 リコータイフォン 20.3% / ○8 ヤマニンエボルブ 17.0% / ▲11 ヒソカ 16.8% / △9 フクシマジンロッソ 10.4% / ★3 バーヴァンシー 8.1% | 1着:1番／2着:4番／3着:8番 | ワイド | 10000 | 0 | 16560 | 6560 |
| 12-15 18:00 | NAR nar-20261215-21-07 | race_relative_calibrated_v4 | S4_trio_leverage | ◎1 リコータイフォン 20.3% / ○8 ヤマニンエボルブ 17.0% / ▲11 ヒソカ 16.8% / △9 フクシマジンロッソ 10.4% / ★3 バーヴァンシー 8.1% | 1着:1番／2着:4番／3着:8番 | 単勝／複勝／ワイド | 10000 | 0 | 33600 | 23600 |
| 12-15 18:00 | NAR nar-20261215-21-07 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎1 リコータイフォン 20.3% / ○8 ヤマニンエボルブ 17.0% / ▲11 ヒソカ 16.8% / △9 フクシマジンロッソ 10.4% / ★3 バーヴァンシー 8.1% | 1着:1番／2着:4番／3着:8番 | ワイド | 10000 | 0 | 28800 | 18800 |
| 12-15 18:00 | NAR nar-20261215-21-07 | race_relative_calibrated_v4 | S6_equalized_win | ◎1 リコータイフォン 20.3% / ○8 ヤマニンエボルブ 17.0% / ▲11 ヒソカ 16.8% / △9 フクシマジンロッソ 10.4% / ★3 バーヴァンシー 8.1% | 1着:1番／2着:4番／3着:8番 | 単勝 | 10000 | 0 | 14280 | 4280 |
| 12-15 18:00 | NAR nar-20261215-21-07 | strong_logistic_c010_v2 | S1_equal_5types | ◎3 バーヴァンシー 26.4% / ○1 リコータイフォン 9.1% / ▲8 ヤマニンエボルブ 8.9% / △11 ヒソカ 8.4% / ★4 ポッドデスペア 8.3% | 1着:1番／2着:4番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 18:00 | NAR nar-20261215-21-07 | strong_logistic_c010_v2 | S2_core_low_variance | ◎3 バーヴァンシー 26.4% / ○1 リコータイフォン 9.1% / ▲8 ヤマニンエボルブ 8.9% / △11 ヒソカ 8.4% / ★4 ポッドデスペア 8.3% | 1着:1番／2着:4番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 18:00 | NAR nar-20261215-21-07 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎3 バーヴァンシー 26.4% / ○1 リコータイフォン 9.1% / ▲8 ヤマニンエボルブ 8.9% / △11 ヒソカ 8.4% / ★4 ポッドデスペア 8.3% | 1着:1番／2着:4番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 18:00 | NAR nar-20261215-21-07 | strong_logistic_c010_v2 | S4_trio_leverage | ◎3 バーヴァンシー 26.4% / ○1 リコータイフォン 9.1% / ▲8 ヤマニンエボルブ 8.9% / △11 ヒソカ 8.4% / ★4 ポッドデスペア 8.3% | 1着:1番／2着:4番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 18:00 | NAR nar-20261215-21-07 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎3 バーヴァンシー 26.4% / ○1 リコータイフォン 9.1% / ▲8 ヤマニンエボルブ 8.9% / △11 ヒソカ 8.4% / ★4 ポッドデスペア 8.3% | 1着:1番／2着:4番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 18:00 | NAR nar-20261215-21-07 | strong_logistic_c010_v2 | S6_equalized_win | ◎3 バーヴァンシー 26.4% / ○1 リコータイフォン 9.1% / ▲8 ヤマニンエボルブ 8.9% / △11 ヒソカ 8.4% / ★4 ポッドデスペア 8.3% | 1着:1番／2着:4番／3着:8番 | 単勝 | 10000 | 0 | 12240 | 2240 |
| 12-15 17:45 | NAR nar-20261215-22-07 | race_relative_calibrated_v4 | S1_equal_5types | ◎6 ハクサンスオーノ 45.6% / ○4 ハンターワディー 14.9% / ▲7 イルクオーレ 14.0% / △1 リンテンリュウ 7.6% / ★5 トサノセレナーデ 7.4% | 1着:6番／2着:1番／3着:7番 | 単勝／複勝／馬連／ワイド | 10000 | 0 | 21150 | 11150 |
| 12-15 17:45 | NAR nar-20261215-22-07 | race_relative_calibrated_v4 | S2_core_low_variance | ◎6 ハクサンスオーノ 45.6% / ○4 ハンターワディー 14.9% / ▲7 イルクオーレ 14.0% / △1 リンテンリュウ 7.6% / ★5 トサノセレナーデ 7.4% | 1着:6番／2着:1番／3着:7番 | 複勝／単勝／ワイド | 10000 | 0 | 18650 | 8650 |
| 12-15 17:45 | NAR nar-20261215-22-07 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎6 ハクサンスオーノ 45.6% / ○4 ハンターワディー 14.9% / ▲7 イルクオーレ 14.0% / △1 リンテンリュウ 7.6% / ★5 トサノセレナーデ 7.4% | 1着:6番／2着:1番／3着:7番 | 馬連／ワイド | 10000 | 0 | 20070 | 10070 |
| 12-15 17:45 | NAR nar-20261215-22-07 | race_relative_calibrated_v4 | S4_trio_leverage | ◎6 ハクサンスオーノ 45.6% / ○4 ハンターワディー 14.9% / ▲7 イルクオーレ 14.0% / △1 リンテンリュウ 7.6% / ★5 トサノセレナーデ 7.4% | 1着:6番／2着:1番／3着:7番 | 単勝／複勝／ワイド | 10000 | 0 | 15300 | 5300 |
| 12-15 17:45 | NAR nar-20261215-22-07 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎6 ハクサンスオーノ 45.6% / ○4 ハンターワディー 14.9% / ▲7 イルクオーレ 14.0% / △1 リンテンリュウ 7.6% / ★5 トサノセレナーデ 7.4% | 1着:6番／2着:1番／3着:7番 | ワイド／馬連 | 10000 | 0 | 20070 | 10070 |
| 12-15 17:45 | NAR nar-20261215-22-07 | race_relative_calibrated_v4 | S6_equalized_win | ◎6 ハクサンスオーノ 45.6% / ○4 ハンターワディー 14.9% / ▲7 イルクオーレ 14.0% / △1 リンテンリュウ 7.6% / ★5 トサノセレナーデ 7.4% | 1着:6番／2着:1番／3着:7番 | 単勝 | 10000 | 0 | 3510 | -6490 |
| 12-15 17:30 | NAR nar-20261215-21-06 | race_relative_calibrated_v4 | S1_equal_5types | ◎9 トンヤイビーン 25.8% / ○11 ユウトザイシン 16.3% / ▲4 エクラドット 14.5% / △12 サトノフレア 10.4% / ★2 ブルームノーズ 6.8% | 1着:2番／2着:4番／3着:11番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 17:30 | NAR nar-20261215-21-06 | race_relative_calibrated_v4 | S2_core_low_variance | ◎9 トンヤイビーン 25.8% / ○11 ユウトザイシン 16.3% / ▲4 エクラドット 14.5% / △12 サトノフレア 10.4% / ★2 ブルームノーズ 6.8% | 1着:2番／2着:4番／3着:11番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 17:30 | NAR nar-20261215-21-06 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎9 トンヤイビーン 25.8% / ○11 ユウトザイシン 16.3% / ▲4 エクラドット 14.5% / △12 サトノフレア 10.4% / ★2 ブルームノーズ 6.8% | 1着:2番／2着:4番／3着:11番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 17:30 | NAR nar-20261215-21-06 | race_relative_calibrated_v4 | S4_trio_leverage | ◎9 トンヤイビーン 25.8% / ○11 ユウトザイシン 16.3% / ▲4 エクラドット 14.5% / △12 サトノフレア 10.4% / ★2 ブルームノーズ 6.8% | 1着:2番／2着:4番／3着:11番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 17:30 | NAR nar-20261215-21-06 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎9 トンヤイビーン 25.8% / ○11 ユウトザイシン 16.3% / ▲4 エクラドット 14.5% / △12 サトノフレア 10.4% / ★2 ブルームノーズ 6.8% | 1着:2番／2着:4番／3着:11番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 17:30 | NAR nar-20261215-21-06 | race_relative_calibrated_v4 | S6_equalized_win | ◎9 トンヤイビーン 25.8% / ○11 ユウトザイシン 16.3% / ▲4 エクラドット 14.5% / △12 サトノフレア 10.4% / ★2 ブルームノーズ 6.8% | 1着:2番／2着:4番／3着:11番 | 単勝 | 10000 | 0 | 29610 | 19610 |
| 12-15 17:10 | NAR nar-20261215-22-06 | race_relative_calibrated_v4 | S1_equal_5types | ◎7 バーストオブカラー 27.6% / ○4 ガリバタ 21.3% / ▲2 エレクトロン 13.8% / △5 マードラド 13.5% / ★1 サリーアン 8.9% | 1着:4番／2着:2番／3着:7番 | ワイド | 10000 | 0 | 7650 | -2350 |
| 12-15 17:10 | NAR nar-20261215-22-06 | race_relative_calibrated_v4 | S2_core_low_variance | ◎7 バーストオブカラー 27.6% / ○4 ガリバタ 21.3% / ▲2 エレクトロン 13.8% / △5 マードラド 13.5% / ★1 サリーアン 8.9% | 1着:4番／2着:2番／3着:7番 | ワイド | 10000 | 0 | 7650 | -2350 |
| 12-15 17:10 | NAR nar-20261215-22-06 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎7 バーストオブカラー 27.6% / ○4 ガリバタ 21.3% / ▲2 エレクトロン 13.8% / △5 マードラド 13.5% / ★1 サリーアン 8.9% | 1着:4番／2着:2番／3着:7番 | ワイド | 10000 | 0 | 10930 | 930 |
| 12-15 17:10 | NAR nar-20261215-22-06 | race_relative_calibrated_v4 | S4_trio_leverage | ◎7 バーストオブカラー 27.6% / ○4 ガリバタ 21.3% / ▲2 エレクトロン 13.8% / △5 マードラド 13.5% / ★1 サリーアン 8.9% | 1着:4番／2着:2番／3着:7番 | ワイド | 10000 | 0 | 10100 | 100 |
| 12-15 17:10 | NAR nar-20261215-22-06 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎7 バーストオブカラー 27.6% / ○4 ガリバタ 21.3% / ▲2 エレクトロン 13.8% / △5 マードラド 13.5% / ★1 サリーアン 8.9% | 1着:4番／2着:2番／3着:7番 | ワイド | 10000 | 0 | 20330 | 10330 |
| 12-15 17:10 | NAR nar-20261215-22-06 | race_relative_calibrated_v4 | S6_equalized_win | ◎7 バーストオブカラー 27.6% / ○4 ガリバタ 21.3% / ▲2 エレクトロン 13.8% / △5 マードラド 13.5% / ★1 サリーアン 8.9% | 1着:4番／2着:2番／3着:7番 | 単勝 | 10000 | 0 | 15470 | 5470 |
| 12-15 17:00 | NAR nar-20261215-21-05 | race_relative_calibrated_v4 | S1_equal_5types | ◎5 アリアファブラ 23.7% / ○11 ガウラサンダー 22.0% / ▲8 キューティパエトン 12.4% / △1 マリノリュミエール 8.1% / ★12 アンティシパル 7.9% | 1着:8番／2着:5番／3着:11番 | 複勝／馬連／ワイド | 10000 | 0 | 10410 | 410 |
| 12-15 17:00 | NAR nar-20261215-21-05 | race_relative_calibrated_v4 | S2_core_low_variance | ◎5 アリアファブラ 23.7% / ○11 ガウラサンダー 22.0% / ▲8 キューティパエトン 12.4% / △1 マリノリュミエール 8.1% / ★12 アンティシパル 7.9% | 1着:8番／2着:5番／3着:11番 | 複勝／ワイド | 10000 | 0 | 10300 | 300 |
| 12-15 17:00 | NAR nar-20261215-21-05 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎5 アリアファブラ 23.7% / ○11 ガウラサンダー 22.0% / ▲8 キューティパエトン 12.4% / △1 マリノリュミエール 8.1% / ★12 アンティシパル 7.9% | 1着:8番／2着:5番／3着:11番 | 馬連／ワイド | 10000 | 0 | 11640 | 1640 |
| 12-15 17:00 | NAR nar-20261215-21-05 | race_relative_calibrated_v4 | S4_trio_leverage | ◎5 アリアファブラ 23.7% / ○11 ガウラサンダー 22.0% / ▲8 キューティパエトン 12.4% / △1 マリノリュミエール 8.1% / ★12 アンティシパル 7.9% | 1着:8番／2着:5番／3着:11番 | 複勝／ワイド | 10000 | 0 | 10800 | 800 |
| 12-15 17:00 | NAR nar-20261215-21-05 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎5 アリアファブラ 23.7% / ○11 ガウラサンダー 22.0% / ▲8 キューティパエトン 12.4% / △1 マリノリュミエール 8.1% / ★12 アンティシパル 7.9% | 1着:8番／2着:5番／3着:11番 | ワイド／馬連 | 10000 | 0 | 11640 | 1640 |
| 12-15 16:50 | NAR nar-20261215-11-12 | race_relative_calibrated_v4 | S1_equal_5types | ◎5 ブラックトルネード 24.9% / ○8 マチカゼ 15.6% / ▲2 ゼットサンダー 14.3% / △9 ゲンパチプライド 11.7% / ★11 アメイジングスター 7.1% | 1着:10番／2着:5番／3着:9番 | 複勝 | 10000 | 0 | 3000 | -7000 |
| 12-15 16:50 | NAR nar-20261215-11-12 | race_relative_calibrated_v4 | S2_core_low_variance | ◎5 ブラックトルネード 24.9% / ○8 マチカゼ 15.6% / ▲2 ゼットサンダー 14.3% / △9 ゲンパチプライド 11.7% / ★11 アメイジングスター 7.1% | 1着:10番／2着:5番／3着:9番 | 複勝 | 10000 | 0 | 5000 | -5000 |
| 12-15 16:50 | NAR nar-20261215-11-12 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎5 ブラックトルネード 24.9% / ○8 マチカゼ 15.6% / ▲2 ゼットサンダー 14.3% / △9 ゲンパチプライド 11.7% / ★11 アメイジングスター 7.1% | 1着:10番／2着:5番／3着:9番 | ワイド | 10000 | 0 | 3740 | -6260 |
| 12-15 16:50 | NAR nar-20261215-11-12 | race_relative_calibrated_v4 | S4_trio_leverage | ◎5 ブラックトルネード 24.9% / ○8 マチカゼ 15.6% / ▲2 ゼットサンダー 14.3% / △9 ゲンパチプライド 11.7% / ★11 アメイジングスター 7.1% | 1着:10番／2着:5番／3着:9番 | 複勝 | 10000 | 0 | 4000 | -6000 |
| 12-15 16:50 | NAR nar-20261215-11-12 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎5 ブラックトルネード 24.9% / ○8 マチカゼ 15.6% / ▲2 ゼットサンダー 14.3% / △9 ゲンパチプライド 11.7% / ★11 アメイジングスター 7.1% | 1着:10番／2着:5番／3着:9番 | ワイド | 10000 | 0 | 3740 | -6260 |
| 12-15 16:50 | NAR nar-20261215-11-12 | race_relative_calibrated_v4 | S6_equalized_win | ◎5 ブラックトルネード 24.9% / ○8 マチカゼ 15.6% / ▲2 ゼットサンダー 14.3% / △9 ゲンパチプライド 11.7% / ★11 アメイジングスター 7.1% | 1着:10番／2着:5番／3着:9番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 16:35 | NAR nar-20261215-22-05 | race_relative_calibrated_v4 | S1_equal_5types | ◎4 インヴァリアンス 50.7% / ○3 セキレイ 12.8% / ▲8 ドライヴトウショウ 9.8% / △2 イサムダイヤモンド 8.9% / ★7 アンダーレ 5.0% | 1着:1番／2着:4番／3着:9番 | 複勝 | 10000 | 0 | 3000 | -7000 |
| 12-15 16:35 | NAR nar-20261215-22-05 | race_relative_calibrated_v4 | S2_core_low_variance | ◎4 インヴァリアンス 50.7% / ○3 セキレイ 12.8% / ▲8 ドライヴトウショウ 9.8% / △2 イサムダイヤモンド 8.9% / ★7 アンダーレ 5.0% | 1着:1番／2着:4番／3着:9番 | 複勝 | 10000 | 0 | 5000 | -5000 |
| 12-15 16:35 | NAR nar-20261215-22-05 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎4 インヴァリアンス 50.7% / ○3 セキレイ 12.8% / ▲8 ドライヴトウショウ 9.8% / △2 イサムダイヤモンド 8.9% / ★7 アンダーレ 5.0% | 1着:1番／2着:4番／3着:9番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 16:35 | NAR nar-20261215-22-05 | race_relative_calibrated_v4 | S4_trio_leverage | ◎4 インヴァリアンス 50.7% / ○3 セキレイ 12.8% / ▲8 ドライヴトウショウ 9.8% / △2 イサムダイヤモンド 8.9% / ★7 アンダーレ 5.0% | 1着:1番／2着:4番／3着:9番 | 複勝 | 10000 | 0 | 4000 | -6000 |
| 12-15 16:35 | NAR nar-20261215-22-05 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎4 インヴァリアンス 50.7% / ○3 セキレイ 12.8% / ▲8 ドライヴトウショウ 9.8% / △2 イサムダイヤモンド 8.9% / ★7 アンダーレ 5.0% | 1着:1番／2着:4番／3着:9番 | 複勝 | 10000 | 0 | 2000 | -8000 |
| 12-15 16:35 | NAR nar-20261215-22-05 | race_relative_calibrated_v4 | S6_equalized_win | ◎4 インヴァリアンス 50.7% / ○3 セキレイ 12.8% / ▲8 ドライヴトウショウ 9.8% / △2 イサムダイヤモンド 8.9% / ★7 アンダーレ 5.0% | 1着:1番／2着:4番／3着:9番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 16:30 | NAR nar-20261215-21-04 | race_relative_calibrated_v4 | S1_equal_5types | ◎12 エコロルキナ 27.2% / ○1 ヤマトカチドキ 15.1% / ▲4 ユイノガリクソン 12.1% / △5 エットトゥカム 11.2% / ★11 ハーシュミストレス 6.5% | 1着:4番／2着:3番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 16:30 | NAR nar-20261215-21-04 | race_relative_calibrated_v4 | S2_core_low_variance | ◎12 エコロルキナ 27.2% / ○1 ヤマトカチドキ 15.1% / ▲4 ユイノガリクソン 12.1% / △5 エットトゥカム 11.2% / ★11 ハーシュミストレス 6.5% | 1着:4番／2着:3番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 16:30 | NAR nar-20261215-21-04 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎12 エコロルキナ 27.2% / ○1 ヤマトカチドキ 15.1% / ▲4 ユイノガリクソン 12.1% / △5 エットトゥカム 11.2% / ★11 ハーシュミストレス 6.5% | 1着:4番／2着:3番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 16:30 | NAR nar-20261215-21-04 | race_relative_calibrated_v4 | S4_trio_leverage | ◎12 エコロルキナ 27.2% / ○1 ヤマトカチドキ 15.1% / ▲4 ユイノガリクソン 12.1% / △5 エットトゥカム 11.2% / ★11 ハーシュミストレス 6.5% | 1着:4番／2着:3番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 16:30 | NAR nar-20261215-21-04 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎12 エコロルキナ 27.2% / ○1 ヤマトカチドキ 15.1% / ▲4 ユイノガリクソン 12.1% / △5 エットトゥカム 11.2% / ★11 ハーシュミストレス 6.5% | 1着:4番／2着:3番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 16:30 | NAR nar-20261215-21-04 | race_relative_calibrated_v4 | S6_equalized_win | ◎12 エコロルキナ 27.2% / ○1 ヤマトカチドキ 15.1% / ▲4 ユイノガリクソン 12.1% / △5 エットトゥカム 11.2% / ★11 ハーシュミストレス 6.5% | 1着:4番／2着:3番／3着:1番 | 単勝 | 10000 | 0 | 7250 | -2750 |
| 12-15 16:20 | NAR nar-20261215-11-11 | race_relative_calibrated_v4 | S1_equal_5types | ◎4 ナイスカプチーノ 27.8% / ○5 プリンセスナイト 19.8% / ▲3 ミヤギシリウス 14.8% / △12 クイーンカード 8.8% / ★9 ペルルセレスト 7.4% | 1着:6番／2着:3番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 16:20 | NAR nar-20261215-11-11 | race_relative_calibrated_v4 | S2_core_low_variance | ◎4 ナイスカプチーノ 27.8% / ○5 プリンセスナイト 19.8% / ▲3 ミヤギシリウス 14.8% / △12 クイーンカード 8.8% / ★9 ペルルセレスト 7.4% | 1着:6番／2着:3番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 16:20 | NAR nar-20261215-11-11 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎4 ナイスカプチーノ 27.8% / ○5 プリンセスナイト 19.8% / ▲3 ミヤギシリウス 14.8% / △12 クイーンカード 8.8% / ★9 ペルルセレスト 7.4% | 1着:6番／2着:3番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 16:20 | NAR nar-20261215-11-11 | race_relative_calibrated_v4 | S4_trio_leverage | ◎4 ナイスカプチーノ 27.8% / ○5 プリンセスナイト 19.8% / ▲3 ミヤギシリウス 14.8% / △12 クイーンカード 8.8% / ★9 ペルルセレスト 7.4% | 1着:6番／2着:3番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 16:20 | NAR nar-20261215-11-11 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎4 ナイスカプチーノ 27.8% / ○5 プリンセスナイト 19.8% / ▲3 ミヤギシリウス 14.8% / △12 クイーンカード 8.8% / ★9 ペルルセレスト 7.4% | 1着:6番／2着:3番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 16:20 | NAR nar-20261215-11-11 | race_relative_calibrated_v4 | S6_equalized_win | ◎4 ナイスカプチーノ 27.8% / ○5 プリンセスナイト 19.8% / ▲3 ミヤギシリウス 14.8% / △12 クイーンカード 8.8% / ★9 ペルルセレスト 7.4% | 1着:6番／2着:3番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-15 16:15 | NAR nar-20261215-23-10 | race_relative_calibrated_v4 | S1_equal_5types | ◎6 ウィッシュリスト 20.2% / ○8 クリノジルバ 18.5% / ▲1 コンダクトヲハラエ 17.2% / △4 チュッカ 12.8% / ★3 スマイリングキング 12.8% | 1着:6番／2着:4番／3着:2番 | 単勝／複勝／馬連 | 10000 | 0 | 12520 | 2520 |
| 12-15 16:15 | NAR nar-20261215-23-10 | race_relative_calibrated_v4 | S2_core_low_variance | ◎6 ウィッシュリスト 20.2% / ○8 クリノジルバ 18.5% / ▲1 コンダクトヲハラエ 17.2% / △4 チュッカ 12.8% / ★3 スマイリングキング 12.8% | 1着:6番／2着:4番／3着:2番 | 複勝／単勝 | 10000 | 0 | 14400 | 4400 |
| 12-15 16:15 | NAR nar-20261215-23-10 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎6 ウィッシュリスト 20.2% / ○8 クリノジルバ 18.5% / ▲1 コンダクトヲハラエ 17.2% / △4 チュッカ 12.8% / ★3 スマイリングキング 12.8% | 1着:6番／2着:4番／3着:2番 | 馬連／ワイド | 10000 | 0 | 4440 | -5560 |
| 12-15 16:15 | NAR nar-20261215-23-10 | race_relative_calibrated_v4 | S4_trio_leverage | ◎6 ウィッシュリスト 20.2% / ○8 クリノジルバ 18.5% / ▲1 コンダクトヲハラエ 17.2% / △4 チュッカ 12.8% / ★3 スマイリングキング 12.8% | 1着:6番／2着:4番／3着:2番 | 単勝／複勝 | 10000 | 0 | 12800 | 2800 |
| 12-15 16:15 | NAR nar-20261215-23-10 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎6 ウィッシュリスト 20.2% / ○8 クリノジルバ 18.5% / ▲1 コンダクトヲハラエ 17.2% / △4 チュッカ 12.8% / ★3 スマイリングキング 12.8% | 1着:6番／2着:4番／3着:2番 | 馬連 | 10000 | 0 | 1100 | -8900 |


## 事後の定量診断研究（Layer A/B）
独立した事後診断。事前封印された昇格用レースを除外し、本番判定や配分を書き換えません。
診断入力コミット: e669de749aa62c1f674d9c9b2f7fbb0f0cc974e5。候補取得 92 R、封印済み除外 352 R。
定量診断データSHA: b736d97bffe310be0e8178bff5b5e9c6be5b691afe93fd7a82bd91acaf69ec6b
JRA: 適格精算 20 R、採点 0 R / 0 開催日。判定なし（標本不足または未計測）。
NAR: 適格精算 72 R、採点 15 R / 2 開催日。判定なし（標本不足または未計測）。
仮説 6 件、PR候補 0 件。


[統合研究モニターへ戻る](UNIFIED_MONITOR.md)
