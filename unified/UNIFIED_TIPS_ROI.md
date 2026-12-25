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
NAR: 稼働モデル race_relative_calibrated_v4。適格学習 737件（学習済み）、候補 なし、比較 0件。新候補なし。
前の試験: race_relative_calibrated_v4 対 非公開の研究対照、300件。
昇格後監視: 標本不足（293件）。自動切戻しなし。前版の保存済み証跡と再現結果の照合が必要。

## 当日・今後の予想（JST）
| 発走 | 場コード・レース | 状態 | モデル | 印・馬名・勝率 | S5の仮想配分・理由／S1の対照 |
|---|---|---|---|---|---|
| 12-25 12:05 | NAR 22 / 1R | 発走前ロック | race_relative_calibrated_v4 / S1_equal_5types | ◎9 アドバンスドリーム 34.8% / ○6 テーオートルネード 33.0% / ▲7 ラッキードラゴン 10.0% / △3 ソラムパレード 4.6% / ★11 ネムレスクイーン 4.6% | 単勝 9 ¥2,000 / 複勝 9 ¥3,000 / 馬連 6-9 ¥700 / 馬連 7-9 ¥700 / 馬連 3-9 ¥600 / ワイド 6-9 ¥1,500 / ワイド 7-9 ¥1,500。未投資 ¥0。三連複を外し、単勝2,000円・複勝3,000円・馬連2,000円・ワイド3,000円。 |
| 12-25 12:05 | NAR 22 / 1R | 発走前ロック | race_relative_calibrated_v4 / S5_adaptive_allocator | ◎9 アドバンスドリーム 34.8% / ○6 テーオートルネード 33.0% / ▲7 ラッキードラゴン 10.0% / △3 ソラムパレード 4.6% / ★11 ネムレスクイーン 4.6% | ワイド 6-9 ¥3,600 / ワイド 7-9 ¥1,600 / ワイド 3-9 ¥800 / 馬連 6-9 ¥2,900 / 馬連 7-9 ¥800 / 馬連 3-9 ¥300。未投資 ¥0。上位が競るためワイド・馬連へ配分。 p1=0.348、上位差=0.019、エントロピー=0.727。 |
| 12-25 12:05 | NAR 22 / 1R | 発走前ロック | strong_logistic_c010_v2 / S1_equal_5types | ◎6 テーオートルネード 25.6% / ○9 アドバンスドリーム 14.8% / ▲3 ソラムパレード 13.0% / △7 ラッキードラゴン 12.9% / ★2 グレイトムーン 5.9% | 単勝 6 ¥2,000 / 複勝 6 ¥3,000 / 馬連 6-9 ¥700 / 馬連 3-6 ¥700 / 馬連 6-7 ¥600 / ワイド 6-9 ¥1,500 / ワイド 3-6 ¥1,500。未投資 ¥0。三連複を外し、単勝2,000円・複勝3,000円・馬連2,000円・ワイド3,000円。 |
| 12-25 12:05 | NAR 22 / 1R | 発走前ロック | strong_logistic_c010_v2 / S5_adaptive_allocator | ◎6 テーオートルネード 25.6% / ○9 アドバンスドリーム 14.8% / ▲3 ソラムパレード 13.0% / △7 ラッキードラゴン 12.9% / ★2 グレイトムーン 5.9% | ワイド 6-9 ¥4,200 / ワイド 3-6 ¥3,800 / 馬連 6-9 ¥700 / 馬連 3-6 ¥700 / 馬連 6-7 ¥600。未投資 ¥0。予測が分散しているため、ワイド8,000円・馬連2,000円を仮想配分。 p1=0.256、上位差=0.108、エントロピー=0.908。 |
| 12-25 12:10 | NAR 18 / 1R | 発走前ロック | race_relative_calibrated_v4 / S1_equal_5types | ◎1 トワイライトレイ 21.2% / ○3 サフィレット 17.7% / ▲2 サンレヴァンテ 17.1% / △6 エムティアドニス 12.8% / ★10 ハッピーデイ 6.6% | 単勝 1 ¥2,000 / 複勝 1 ¥3,000 / 馬連 1-3 ¥700 / 馬連 1-2 ¥700 / 馬連 1-6 ¥600 / ワイド 1-3 ¥1,500 / ワイド 1-2 ¥1,500。未投資 ¥0。三連複を外し、単勝2,000円・複勝3,000円・馬連2,000円・ワイド3,000円。 |
| 12-25 12:10 | NAR 18 / 1R | 発走前ロック | race_relative_calibrated_v4 / S5_adaptive_allocator | ◎1 トワイライトレイ 21.2% / ○3 サフィレット 17.7% / ▲2 サンレヴァンテ 17.1% / △6 エムティアドニス 12.8% / ★10 ハッピーデイ 6.6% | ワイド 1-3 ¥4,100 / ワイド 1-2 ¥3,900 / 馬連 1-3 ¥800 / 馬連 1-2 ¥700 / 馬連 1-6 ¥500。未投資 ¥0。予測が分散しているため、ワイド8,000円・馬連2,000円を仮想配分。 p1=0.212、上位差=0.035、エントロピー=0.916。 |
| 12-25 12:10 | NAR 18 / 1R | 発走前ロック | strong_logistic_c010_v2 / S1_equal_5types | ◎1 トワイライトレイ 18.1% / ○3 サフィレット 11.9% / ▲7 ロンググッドバイ 11.5% / △10 ハッピーデイ 9.9% / ★2 サンレヴァンテ 9.3% | 単勝 1 ¥2,000 / 複勝 1 ¥3,000 / 馬連 1-3 ¥700 / 馬連 1-7 ¥700 / 馬連 1-10 ¥600 / ワイド 1-3 ¥1,500 / ワイド 1-7 ¥1,500。未投資 ¥0。三連複を外し、単勝2,000円・複勝3,000円・馬連2,000円・ワイド3,000円。 |
| 12-25 12:10 | NAR 18 / 1R | 発走前ロック | strong_logistic_c010_v2 / S5_adaptive_allocator | ◎1 トワイライトレイ 18.1% / ○3 サフィレット 11.9% / ▲7 ロンググッドバイ 11.5% / △10 ハッピーデイ 9.9% / ★2 サンレヴァンテ 9.3% | ワイド 1-3 ¥4,100 / ワイド 1-7 ¥3,900 / 馬連 1-3 ¥700 / 馬連 1-7 ¥700 / 馬連 1-10 ¥600。未投資 ¥0。予測が分散しているため、ワイド8,000円・馬連2,000円を仮想配分。 p1=0.181、上位差=0.063、エントロピー=0.981。 |
| 12-25 12:25 | NAR 24 / 1R | 未ロック | ― | ― | ― |
| 12-25 12:40 | NAR 18 / 2R | 未ロック | ― | ― | ― |
| 12-25 12:45 | NAR 22 / 2R | 未ロック | ― | ― | ― |
| 12-25 12:55 | NAR 24 / 2R | 未ロック | ― | ― | ― |
| 12-25 13:10 | NAR 18 / 3R | 未ロック | ― | ― | ― |
| 12-25 13:20 | NAR 22 / 3R | 未ロック | ― | ― | ― |
| 12-25 13:30 | NAR 24 / 3R | 未ロック | ― | ― | ― |
| 12-25 13:40 | NAR 18 / 4R | 未ロック | ― | ― | ― |
| 12-25 13:55 | NAR 22 / 4R | 未ロック | ― | ― | ― |
| 12-25 14:05 | NAR 24 / 4R | 未ロック | ― | ― | ― |
| 12-25 14:10 | NAR 18 / 5R | 未ロック | ― | ― | ― |
| 12-25 14:30 | NAR 22 / 5R | 未ロック | ― | ― | ― |
| 12-25 14:40 | NAR 18 / 6R | 未ロック | ― | ― | ― |
| 12-25 14:45 | NAR 24 / 5R | 未ロック | ― | ― | ― |
| 12-25 14:55 | NAR 20 / 1R | 未ロック | ― | ― | ― |
| 12-25 15:05 | NAR 22 / 6R | 未ロック | ― | ― | ― |
| 12-25 15:15 | NAR 18 / 7R | 未ロック | ― | ― | ― |
| 12-25 15:22 | NAR 24 / 6R | 未ロック | ― | ― | ― |
| 12-25 15:30 | NAR 20 / 2R | 未ロック | ― | ― | ― |
| 12-25 15:40 | NAR 22 / 7R | 未ロック | ― | ― | ― |
| 12-25 15:50 | NAR 18 / 8R | 未ロック | ― | ― | ― |
| 12-25 15:57 | NAR 24 / 7R | 未ロック | ― | ― | ― |
| 12-25 16:05 | NAR 20 / 3R | 未ロック | ― | ― | ― |
| 12-25 16:15 | NAR 22 / 8R | 未ロック | ― | ― | ― |
| 12-25 16:25 | NAR 18 / 9R | 未ロック | ― | ― | ― |
| 12-25 16:32 | NAR 24 / 8R | 未ロック | ― | ― | ― |
| 12-25 16:40 | NAR 20 / 4R | 未ロック | ― | ― | ― |
| 12-25 16:50 | NAR 22 / 9R | 未ロック | ― | ― | ― |
| 12-25 17:00 | NAR 18 / 10R | 未ロック | ― | ― | ― |
| 12-25 17:07 | NAR 24 / 9R | 未ロック | ― | ― | ― |
| 12-25 17:15 | NAR 20 / 5R | 未ロック | ― | ― | ― |
| 12-25 17:25 | NAR 22 / 10R | 未ロック | ― | ― | ― |
| 12-25 17:35 | NAR 18 / 11R | 未ロック | ― | ― | ― |
| 12-25 17:42 | NAR 24 / 10R | 未ロック | ― | ― | ― |
| 12-25 17:50 | NAR 20 / 6R | 未ロック | ― | ― | ― |
| 12-25 18:00 | NAR 22 / 11R | 未ロック | ― | ― | ― |
| 12-25 18:10 | NAR 18 / 12R | 未ロック | ― | ― | ― |
| 12-25 18:20 | NAR 24 / 11R | 未ロック | ― | ― | ― |
| 12-25 18:25 | NAR 20 / 7R | 未ロック | ― | ― | ― |
| 12-25 18:40 | NAR 22 / 12R | 未ロック | ― | ― | ― |
| 12-25 18:50 | NAR 24 / 12R | 未ロック | ― | ― | ― |
| 12-25 19:00 | NAR 20 / 8R | 未ロック | ― | ― | ― |
| 12-25 19:35 | NAR 20 / 9R | 未ロック | ― | ― | ― |
| 12-25 20:10 | NAR 20 / 10R | 未ロック | ― | ― | ― |
| 12-25 20:50 | NAR 20 / 11R | 未ロック | ― | ― | ― |
| 12-26 09:45 | JRA 09 / 1R | 未ロック | ― | ― | ― |
| 12-26 10:00 | JRA 06 / 1R | 未ロック | ― | ― | ― |
| 12-26 10:15 | JRA 09 / 2R | 未ロック | ― | ― | ― |
| 12-26 10:30 | JRA 06 / 2R | 未ロック | ― | ― | ― |
| 12-26 10:40 | NAR 11 / 1R | 未ロック | ― | ― | ― |
| 12-26 10:45 | JRA 09 / 3R | 未ロック | ― | ― | ― |
| 12-26 11:00 | JRA 06 / 3R | 未ロック | ― | ― | ― |
| 12-26 11:15 | JRA 09 / 4R | 未ロック | ― | ― | ― |
| 12-26 11:15 | NAR 11 / 2R | 未ロック | ― | ― | ― |
| 12-26 11:30 | JRA 06 / 4R | 未ロック | ― | ― | ― |
| 12-26 11:50 | NAR 11 / 3R | 未ロック | ― | ― | ― |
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
| NAR | baseline | S1_equal_5types | 366 | 0.0% | 61.2% | 34.7% | 3660000 | 7400 | 2702960 | -949640 | -26.0%（版混在・区間なし） | 963620 | 102.99 | -0.253 |
| NAR | baseline | S2_core_low_variance | 366 | 0.0% | 61.2% | 30.1% | 3660000 | 3000 | 2670950 | -986050 | -27.0%（版混在・区間なし） | 1000150 | 82.14 | -0.329 |
| NAR | baseline | S3_quinella_wide_focus | 366 | 0.0% | 54.6% | 26.2% | 3660000 | 18400 | 2806450 | -835150 | -22.9%（版混在・区間なし） | 856730 | 159.97 | -0.145 |
| NAR | baseline | S4_trio_leverage | 366 | 0.0% | 61.2% | 28.7% | 3660000 | 2000 | 2765700 | -892300 | -24.4%（版混在・区間なし） | 915900 | 105.35 | -0.232 |
| NAR | baseline | S5_adaptive_allocator | 366 | 0.0% | 57.1% | 29.8% | 3660000 | 13600 | 2845600 | -800800 | -22.0%（版混在・区間なし） | 832760 | 173.28 | -0.128 |
| NAR | shadow | S1_equal_5types | 735 | 0.0% | 58.0% | 35.4% | 7350000 | 118400 | 5170100 | -2061500 | -28.5%（版混在・区間なし） | 2079160 | 132.61 | -0.215 |
| NAR | shadow | S2_core_low_variance | 735 | 0.0% | 58.0% | 29.4% | 7350000 | 114500 | 5399150 | -1836350 | -25.4%（版混在・区間なし） | 1893150 | 108.65 | -0.233 |
| NAR | shadow | S3_quinella_wide_focus | 735 | 0.0% | 47.1% | 27.1% | 7350000 | 128400 | 5187390 | -2034210 | -28.2%（版混在・区間なし） | 2107040 | 213.50 | -0.131 |
| NAR | shadow | S4_trio_leverage | 735 | 0.0% | 58.0% | 30.1% | 7350000 | 113000 | 5449340 | -1787660 | -24.7%（版混在・区間なし） | 1987300 | 130.45 | -0.189 |
| NAR | shadow | S5_adaptive_allocator | 735 | 0.0% | 48.1% | 23.8% | 7350000 | 123700 | 5032160 | -2194140 | -30.4%（版混在・区間なし） | 2228790 | 146.19 | -0.205 |
| TOTAL | baseline | S1_equal_5types | 366 | 0.0% | 61.2% | 34.7% | 3660000 | 7400 | 2702960 | -949640 | -26.0%（版混在・区間なし） | 963620 | 102.99 | -0.253 |
| TOTAL | baseline | S2_core_low_variance | 366 | 0.0% | 61.2% | 30.1% | 3660000 | 3000 | 2670950 | -986050 | -27.0%（版混在・区間なし） | 1000150 | 82.14 | -0.329 |
| TOTAL | baseline | S3_quinella_wide_focus | 366 | 0.0% | 54.6% | 26.2% | 3660000 | 18400 | 2806450 | -835150 | -22.9%（版混在・区間なし） | 856730 | 159.97 | -0.145 |
| TOTAL | baseline | S4_trio_leverage | 366 | 0.0% | 61.2% | 28.7% | 3660000 | 2000 | 2765700 | -892300 | -24.4%（版混在・区間なし） | 915900 | 105.35 | -0.232 |
| TOTAL | baseline | S5_adaptive_allocator | 366 | 0.0% | 57.1% | 29.8% | 3660000 | 13600 | 2845600 | -800800 | -22.0%（版混在・区間なし） | 832760 | 173.28 | -0.128 |
| TOTAL | shadow | S1_equal_5types | 771 | 0.0% | 57.2% | 34.2% | 7710000 | 118400 | 5493830 | -2097770 | -27.6%（版混在・区間なし） | 2136260 | 136.14 | -0.203 |
| TOTAL | shadow | S2_core_low_variance | 771 | 0.0% | 57.2% | 28.4% | 7710000 | 114500 | 5742950 | -1852550 | -24.4%（版混在・区間なし） | 1893150 | 110.83 | -0.220 |
| TOTAL | shadow | S3_quinella_wide_focus | 771 | 0.0% | 46.4% | 26.1% | 7710000 | 128400 | 5702050 | -1879550 | -24.8%（版混在・区間なし） | 2116800 | 227.10 | -0.108 |
| TOTAL | shadow | S4_trio_leverage | 771 | 0.0% | 56.1% | 29.1% | 7710000 | 113000 | 5505540 | -2091460 | -27.5%（版混在・区間なし） | 2091460 | 128.21 | -0.214 |
| TOTAL | shadow | S5_adaptive_allocator | 771 | 0.0% | 47.4% | 22.9% | 7710000 | 123700 | 5428900 | -2157400 | -28.4%（版混在・区間なし） | 2248860 | 154.58 | -0.181 |
| JRA | shadow | S6_equalized_win | 23 | 0.0% | 52.2% | 17.4% | 230000 | 0 | 238650 | 8650 | 3.8%（標本不足） | 70240 | 176.74 | 0.021 |
| NAR | baseline | S6_equalized_win | 332 | 0.0% | 82.5% | 59.0% | 3320000 | 2500 | 2448720 | -868780 | -26.2%（-31.0%〜-21.1%） | 893220 | 51.48 | -0.509 |
| NAR | shadow | S6_equalized_win | 648 | 0.0% | 77.1% | 52.1% | 6480000 | 59800 | 4874490 | -1545710 | -24.1%（版混在・区間なし） | 1631550 | 75.45 | -0.320 |
| TOTAL | baseline | S6_equalized_win | 332 | 0.0% | 82.5% | 59.0% | 3320000 | 2500 | 2448720 | -868780 | -26.2%（-31.0%〜-21.1%） | 893220 | 51.48 | -0.509 |
| TOTAL | shadow | S6_equalized_win | 671 | 0.0% | 76.3% | 50.9% | 6710000 | 59800 | 5113140 | -1537060 | -23.1%（版混在・区間なし） | 1631550 | 80.97 | -0.286 |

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
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v2 | S2_core_low_variance | 366 | 0.0% | 61.2% | 30.1% | 3660000 | 3000 | 2670950 | -986050 | -27.0%（-34.1%〜-19.3%） | 1000150 | 82.14 | -0.329 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v2 | S3_quinella_wide_focus | 366 | 0.0% | 54.6% | 26.2% | 3660000 | 18400 | 2806450 | -835150 | -22.9%（-38.2%〜-4.1%） | 856730 | 159.97 | -0.145 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v2 | S4_trio_leverage | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v2 | S5_adaptive_allocator | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v3 | S1_equal_5types | 366 | 0.0% | 61.2% | 34.7% | 3660000 | 7400 | 2702960 | -949640 | -26.0%（-36.0%〜-13.8%） | 963620 | 102.99 | -0.253 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v3 | S2_core_low_variance | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v3 | S3_quinella_wide_focus | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v3 | S4_trio_leverage | 366 | 0.0% | 61.2% | 28.7% | 3660000 | 2000 | 2765700 | -892300 | -24.4%（-33.8%〜-14.3%） | 915900 | 105.35 | -0.232 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v3 | S5_adaptive_allocator | 366 | 0.0% | 57.1% | 29.8% | 3660000 | 13600 | 2845600 | -800800 | -22.0%（-40.9%〜-0.5%） | 832760 | 173.28 | -0.128 |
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
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v2 | S2_core_low_variance | 366 | 0.0% | 56.0% | 29.2% | 3660000 | 3000 | 2739050 | -917950 | -25.1%（-38.2%〜-13.1%） | 917950 | 122.27 | -0.205 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v2 | S3_quinella_wide_focus | 366 | 0.0% | 43.2% | 26.5% | 3660000 | 12200 | 2784910 | -862890 | -23.7%（-51.0%〜11.4%） | 862890 | 279.83 | -0.083 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v2 | S4_trio_leverage | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v2 | S5_adaptive_allocator | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v3 | S1_equal_5types | 366 | 0.0% | 56.0% | 35.8% | 3660000 | 5600 | 2703560 | -950840 | -26.0%（-43.1%〜-6.5%） | 950840 | 163.88 | -0.158 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v3 | S2_core_low_variance | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v3 | S3_quinella_wide_focus | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v3 | S4_trio_leverage | 366 | 0.0% | 56.0% | 31.4% | 3660000 | 2000 | 2688500 | -969500 | -26.5%（-40.7%〜-11.5%） | 969500 | 130.46 | -0.202 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v3 | S5_adaptive_allocator | 366 | 0.0% | 45.4% | 23.0% | 3660000 | 8800 | 2683840 | -967360 | -26.5%（-44.7%〜-8.2%） | 967360 | 177.74 | -0.144 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v2 | S1_equal_5types | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v2 | S2_core_low_variance | 366 | 0.0% | 61.2% | 30.1% | 3660000 | 3000 | 2670950 | -986050 | -27.0%（-34.1%〜-19.3%） | 1000150 | 82.14 | -0.329 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v2 | S3_quinella_wide_focus | 366 | 0.0% | 54.6% | 26.2% | 3660000 | 18400 | 2806450 | -835150 | -22.9%（-38.2%〜-4.1%） | 856730 | 159.97 | -0.145 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v2 | S4_trio_leverage | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v2 | S5_adaptive_allocator | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v3 | S1_equal_5types | 366 | 0.0% | 61.2% | 34.7% | 3660000 | 7400 | 2702960 | -949640 | -26.0%（-36.0%〜-13.8%） | 963620 | 102.99 | -0.253 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v3 | S2_core_low_variance | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v3 | S3_quinella_wide_focus | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v3 | S4_trio_leverage | 366 | 0.0% | 61.2% | 28.7% | 3660000 | 2000 | 2765700 | -892300 | -24.4%（-33.8%〜-14.3%） | 915900 | 105.35 | -0.232 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v3 | S5_adaptive_allocator | 366 | 0.0% | 57.1% | 29.8% | 3660000 | 13600 | 2845600 | -800800 | -22.0%（-40.9%〜-0.5%） | 832760 | 173.28 | -0.128 |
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
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v2 | S2_core_low_variance | 366 | 0.0% | 56.0% | 29.2% | 3660000 | 3000 | 2739050 | -917950 | -25.1%（-38.2%〜-13.1%） | 917950 | 122.27 | -0.205 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v2 | S3_quinella_wide_focus | 366 | 0.0% | 43.2% | 26.5% | 3660000 | 12200 | 2784910 | -862890 | -23.7%（-51.0%〜11.4%） | 862890 | 279.83 | -0.083 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v2 | S4_trio_leverage | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v2 | S5_adaptive_allocator | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v3 | S1_equal_5types | 366 | 0.0% | 56.0% | 35.8% | 3660000 | 5600 | 2703560 | -950840 | -26.0%（-43.1%〜-6.5%） | 950840 | 163.88 | -0.158 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v3 | S2_core_low_variance | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v3 | S3_quinella_wide_focus | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v3 | S4_trio_leverage | 366 | 0.0% | 56.0% | 31.4% | 3660000 | 2000 | 2688500 | -969500 | -26.5%（-40.7%〜-11.5%） | 969500 | 130.46 | -0.202 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v3 | S5_adaptive_allocator | 366 | 0.0% | 45.4% | 23.0% | 3660000 | 8800 | 2683840 | -967360 | -26.5%（-44.7%〜-8.2%） | 967360 | 177.74 | -0.144 |
| JRA | shadow | race_relative_calibrated_v4 | win_odds_equalized_v1 | S6_equalized_win | 23 | 0.0% | 52.2% | 17.4% | 230000 | 0 | 238650 | 8650 | 3.8%（標本不足） | 70240 | 176.74 | 0.021 |
| NAR | baseline | race_relative_calibrated_v4 | win_odds_equalized_v1 | S6_equalized_win | 332 | 0.0% | 82.5% | 59.0% | 3320000 | 2500 | 2448720 | -868780 | -26.2%（-31.0%〜-21.1%） | 893220 | 51.48 | -0.509 |
| NAR | shadow | race_relative_calibrated_v4 | win_odds_equalized_v1 | S6_equalized_win | 316 | 0.0% | 82.3% | 59.5% | 3160000 | 55200 | 2478050 | -626750 | -20.2%（-29.4%〜-9.6%） | 722020 | 84.72 | -0.240 |
| NAR | shadow | strong_logistic_c010_v2 | win_odds_equalized_v1 | S6_equalized_win | 332 | 0.0% | 72.3% | 45.2% | 3320000 | 4600 | 2396440 | -918960 | -27.7%（-33.1%〜-21.2%） | 934870 | 65.53 | -0.423 |
| TOTAL | baseline | race_relative_calibrated_v4 | win_odds_equalized_v1 | S6_equalized_win | 332 | 0.0% | 82.5% | 59.0% | 3320000 | 2500 | 2448720 | -868780 | -26.2%（-31.0%〜-21.1%） | 893220 | 51.48 | -0.509 |
| TOTAL | shadow | race_relative_calibrated_v4 | win_odds_equalized_v1 | S6_equalized_win | 339 | 0.0% | 80.2% | 56.6% | 3390000 | 55200 | 2716700 | -618100 | -18.5%（-28.0%〜-8.0%） | 722020 | 93.72 | -0.199 |
| TOTAL | shadow | strong_logistic_c010_v2 | win_odds_equalized_v1 | S6_equalized_win | 332 | 0.0% | 72.3% | 45.2% | 3320000 | 4600 | 2396440 | -918960 | -27.7%（-33.1%〜-21.2%） | 934870 | 65.53 | -0.423 |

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
| NAR | baseline | race_relative_calibrated_v4 | 複勝 | 366 | 222 | 60.7% | 36600 | 0 | 28520 | -8080 | -22.1% | 8110 |
| NAR | baseline | race_relative_calibrated_v4 | 馬連 | 366 | 134 | 36.6% | 109800 | 700 | 90770 | -18330 | -16.8% | 22940 |
| NAR | baseline | race_relative_calibrated_v4 | 三連複 | 366 | 88 | 24.0% | 109800 | 1100 | 63310 | -45390 | -41.8% | 50480 |
| NAR | baseline | race_relative_calibrated_v4 | ワイド | 366 | 174 | 47.5% | 73200 | 200 | 52730 | -20270 | -27.8% | 20790 |
| NAR | baseline | race_relative_calibrated_v4 | 単勝 | 366 | 104 | 28.4% | 36600 | 0 | 22700 | -13900 | -38.0% | 14370 |
| NAR | shadow | race_relative_calibrated_v4 | 複勝 | 369 | 213 | 59.5% | 36900 | 1100 | 29180 | -6620 | -18.5% | 7560 |
| NAR | shadow | race_relative_calibrated_v4 | 馬連 | 369 | 101 | 28.2% | 110700 | 3500 | 59990 | -47210 | -44.0% | 50860 |
| NAR | shadow | race_relative_calibrated_v4 | 三連複 | 369 | 65 | 18.2% | 110700 | 3800 | 61390 | -45510 | -42.6% | 45510 |
| NAR | shadow | race_relative_calibrated_v4 | ワイド | 369 | 146 | 40.8% | 73800 | 2300 | 52300 | -19200 | -26.9% | 22510 |
| NAR | shadow | race_relative_calibrated_v4 | 単勝 | 369 | 108 | 30.2% | 36900 | 1100 | 20830 | -14970 | -41.8% | 15140 |
| NAR | shadow | strong_logistic_c010_v2 | 複勝 | 366 | 202 | 55.2% | 36600 | 0 | 30730 | -5870 | -16.0% | 5870 |
| NAR | shadow | strong_logistic_c010_v2 | 馬連 | 366 | 88 | 24.0% | 109800 | 400 | 85870 | -23530 | -21.5% | 27720 |
| NAR | shadow | strong_logistic_c010_v2 | 三連複 | 366 | 51 | 13.9% | 109800 | 900 | 62490 | -46410 | -42.6% | 46410 |
| NAR | shadow | strong_logistic_c010_v2 | ワイド | 366 | 130 | 35.5% | 73200 | 200 | 51010 | -21990 | -30.1% | 21990 |
| NAR | shadow | strong_logistic_c010_v2 | 単勝 | 366 | 72 | 19.7% | 36600 | 0 | 21870 | -14730 | -40.2% | 15080 |
| TOTAL | baseline | race_relative_calibrated_v4 | 複勝 | 366 | 222 | 60.7% | 36600 | 0 | 28520 | -8080 | -22.1% | 8110 |
| TOTAL | baseline | race_relative_calibrated_v4 | 馬連 | 366 | 134 | 36.6% | 109800 | 700 | 90770 | -18330 | -16.8% | 22940 |
| TOTAL | baseline | race_relative_calibrated_v4 | 三連複 | 366 | 88 | 24.0% | 109800 | 1100 | 63310 | -45390 | -41.8% | 50480 |
| TOTAL | baseline | race_relative_calibrated_v4 | ワイド | 366 | 174 | 47.5% | 73200 | 200 | 52730 | -20270 | -27.8% | 20790 |
| TOTAL | baseline | race_relative_calibrated_v4 | 単勝 | 366 | 104 | 28.4% | 36600 | 0 | 22700 | -13900 | -38.0% | 14370 |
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
| TOTAL | shadow | strong_logistic_c010_v2 | 複勝 | 366 | 202 | 55.2% | 36600 | 0 | 30730 | -5870 | -16.0% | 5870 |
| TOTAL | shadow | strong_logistic_c010_v2 | 馬連 | 366 | 88 | 24.0% | 109800 | 400 | 85870 | -23530 | -21.5% | 27720 |
| TOTAL | shadow | strong_logistic_c010_v2 | 三連複 | 366 | 51 | 13.9% | 109800 | 900 | 62490 | -46410 | -42.6% | 46410 |
| TOTAL | shadow | strong_logistic_c010_v2 | ワイド | 366 | 130 | 35.5% | 73200 | 200 | 51010 | -21990 | -30.1% | 21990 |
| TOTAL | shadow | strong_logistic_c010_v2 | 単勝 | 366 | 72 | 19.7% | 36600 | 0 | 21870 | -14730 | -40.2% | 15080 |

## 直近の精算（20レースまで）

| 発走 | レース | モデル | 戦略 | 印 | 確定上位 | 的中券種 | 投資 | 返還 | 払戻 | 純損益 |
|---|---|---|---|---|---|---|---|---|---|---|
| 12-24 20:50 | NAR nar-20261224-20-11 | race_relative_calibrated_v4 | S1_equal_5types | ◎2 オメガドライヴ 35.5% / ○10 マイネルイージス 19.6% / ▲8 ローズプリンセス 14.4% / △9 ダイヤノエース 8.4% / ★11 ゴーゴーイーグルス 5.9% | 1着:11番／2着:10番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 20:50 | NAR nar-20261224-20-11 | race_relative_calibrated_v4 | S2_core_low_variance | ◎2 オメガドライヴ 35.5% / ○10 マイネルイージス 19.6% / ▲8 ローズプリンセス 14.4% / △9 ダイヤノエース 8.4% / ★11 ゴーゴーイーグルス 5.9% | 1着:11番／2着:10番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 20:50 | NAR nar-20261224-20-11 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎2 オメガドライヴ 35.5% / ○10 マイネルイージス 19.6% / ▲8 ローズプリンセス 14.4% / △9 ダイヤノエース 8.4% / ★11 ゴーゴーイーグルス 5.9% | 1着:11番／2着:10番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 20:50 | NAR nar-20261224-20-11 | race_relative_calibrated_v4 | S4_trio_leverage | ◎2 オメガドライヴ 35.5% / ○10 マイネルイージス 19.6% / ▲8 ローズプリンセス 14.4% / △9 ダイヤノエース 8.4% / ★11 ゴーゴーイーグルス 5.9% | 1着:11番／2着:10番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 20:50 | NAR nar-20261224-20-11 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎2 オメガドライヴ 35.5% / ○10 マイネルイージス 19.6% / ▲8 ローズプリンセス 14.4% / △9 ダイヤノエース 8.4% / ★11 ゴーゴーイーグルス 5.9% | 1着:11番／2着:10番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 20:50 | NAR nar-20261224-20-11 | race_relative_calibrated_v4 | S6_equalized_win | ◎2 オメガドライヴ 35.5% / ○10 マイネルイージス 19.6% / ▲8 ローズプリンセス 14.4% / △9 ダイヤノエース 8.4% / ★11 ゴーゴーイーグルス 5.9% | 1着:11番／2着:10番／3着:5番 | 単勝 | 10000 | 0 | 11000 | 1000 |
| 12-24 20:50 | NAR nar-20261224-20-11 | strong_logistic_c010_v2 | S1_equal_5types | ◎2 オメガドライヴ 18.7% / ○9 ダイヤノエース 18.5% / ▲10 マイネルイージス 10.2% / △7 ジャズスマイル 7.6% / ★8 ローズプリンセス 7.5% | 1着:11番／2着:10番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 20:50 | NAR nar-20261224-20-11 | strong_logistic_c010_v2 | S2_core_low_variance | ◎2 オメガドライヴ 18.7% / ○9 ダイヤノエース 18.5% / ▲10 マイネルイージス 10.2% / △7 ジャズスマイル 7.6% / ★8 ローズプリンセス 7.5% | 1着:11番／2着:10番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 20:50 | NAR nar-20261224-20-11 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎2 オメガドライヴ 18.7% / ○9 ダイヤノエース 18.5% / ▲10 マイネルイージス 10.2% / △7 ジャズスマイル 7.6% / ★8 ローズプリンセス 7.5% | 1着:11番／2着:10番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 20:50 | NAR nar-20261224-20-11 | strong_logistic_c010_v2 | S4_trio_leverage | ◎2 オメガドライヴ 18.7% / ○9 ダイヤノエース 18.5% / ▲10 マイネルイージス 10.2% / △7 ジャズスマイル 7.6% / ★8 ローズプリンセス 7.5% | 1着:11番／2着:10番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 20:50 | NAR nar-20261224-20-11 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎2 オメガドライヴ 18.7% / ○9 ダイヤノエース 18.5% / ▲10 マイネルイージス 10.2% / △7 ジャズスマイル 7.6% / ★8 ローズプリンセス 7.5% | 1着:11番／2着:10番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 20:50 | NAR nar-20261224-20-11 | strong_logistic_c010_v2 | S6_equalized_win | ◎2 オメガドライヴ 18.7% / ○9 ダイヤノエース 18.5% / ▲10 マイネルイージス 10.2% / △7 ジャズスマイル 7.6% / ★8 ローズプリンセス 7.5% | 1着:11番／2着:10番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 20:40 | NAR nar-20261224-24-12 | race_relative_calibrated_v4 | S1_equal_5types | ◎7 ディレクティオ 45.5% / ○3 クリコメリー 16.9% / ▲10 アルマフレイヤ 12.1% / △6 ロードリュイール 6.2% / ★12 ウェルックス 4.0% | 1着:6番／2着:12番／3着:9番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 20:40 | NAR nar-20261224-24-12 | race_relative_calibrated_v4 | S2_core_low_variance | ◎7 ディレクティオ 45.5% / ○3 クリコメリー 16.9% / ▲10 アルマフレイヤ 12.1% / △6 ロードリュイール 6.2% / ★12 ウェルックス 4.0% | 1着:6番／2着:12番／3着:9番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 20:40 | NAR nar-20261224-24-12 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎7 ディレクティオ 45.5% / ○3 クリコメリー 16.9% / ▲10 アルマフレイヤ 12.1% / △6 ロードリュイール 6.2% / ★12 ウェルックス 4.0% | 1着:6番／2着:12番／3着:9番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 20:40 | NAR nar-20261224-24-12 | race_relative_calibrated_v4 | S4_trio_leverage | ◎7 ディレクティオ 45.5% / ○3 クリコメリー 16.9% / ▲10 アルマフレイヤ 12.1% / △6 ロードリュイール 6.2% / ★12 ウェルックス 4.0% | 1着:6番／2着:12番／3着:9番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 20:40 | NAR nar-20261224-24-12 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎7 ディレクティオ 45.5% / ○3 クリコメリー 16.9% / ▲10 アルマフレイヤ 12.1% / △6 ロードリュイール 6.2% / ★12 ウェルックス 4.0% | 1着:6番／2着:12番／3着:9番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 20:40 | NAR nar-20261224-24-12 | race_relative_calibrated_v4 | S6_equalized_win | ◎7 ディレクティオ 45.5% / ○3 クリコメリー 16.9% / ▲10 アルマフレイヤ 12.1% / △6 ロードリュイール 6.2% / ★12 ウェルックス 4.0% | 1着:6番／2着:12番／3着:9番 | 単勝 | 10000 | 0 | 29160 | 19160 |
| 12-24 20:40 | NAR nar-20261224-24-12 | strong_logistic_c010_v2 | S1_equal_5types | ◎7 ディレクティオ 21.1% / ○6 ロードリュイール 13.7% / ▲12 ウェルックス 10.6% / △3 クリコメリー 10.0% / ★10 アルマフレイヤ 8.3% | 1着:6番／2着:12番／3着:9番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 20:40 | NAR nar-20261224-24-12 | strong_logistic_c010_v2 | S2_core_low_variance | ◎7 ディレクティオ 21.1% / ○6 ロードリュイール 13.7% / ▲12 ウェルックス 10.6% / △3 クリコメリー 10.0% / ★10 アルマフレイヤ 8.3% | 1着:6番／2着:12番／3着:9番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 20:40 | NAR nar-20261224-24-12 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎7 ディレクティオ 21.1% / ○6 ロードリュイール 13.7% / ▲12 ウェルックス 10.6% / △3 クリコメリー 10.0% / ★10 アルマフレイヤ 8.3% | 1着:6番／2着:12番／3着:9番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 20:40 | NAR nar-20261224-24-12 | strong_logistic_c010_v2 | S4_trio_leverage | ◎7 ディレクティオ 21.1% / ○6 ロードリュイール 13.7% / ▲12 ウェルックス 10.6% / △3 クリコメリー 10.0% / ★10 アルマフレイヤ 8.3% | 1着:6番／2着:12番／3着:9番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 20:40 | NAR nar-20261224-24-12 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎7 ディレクティオ 21.1% / ○6 ロードリュイール 13.7% / ▲12 ウェルックス 10.6% / △3 クリコメリー 10.0% / ★10 アルマフレイヤ 8.3% | 1着:6番／2着:12番／3着:9番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 20:40 | NAR nar-20261224-24-12 | strong_logistic_c010_v2 | S6_equalized_win | ◎7 ディレクティオ 21.1% / ○6 ロードリュイール 13.7% / ▲12 ウェルックス 10.6% / △3 クリコメリー 10.0% / ★10 アルマフレイヤ 8.3% | 1着:6番／2着:12番／3着:9番 | 単勝 | 10000 | 0 | 29160 | 19160 |
| 12-24 20:10 | NAR nar-20261224-20-10 | race_relative_calibrated_v4 | S1_equal_5types | ◎8 グリューヴルム 29.1% / ○9 マウンテンローレル 25.0% / ▲2 グロリアムンディ 12.6% / △7 フロインフォッサル 10.2% / ★1 サラトガチップス 8.2% | 1着:3番／2着:8番／3着:1番 | 複勝 | 10000 | 0 | 3900 | -6100 |
| 12-24 20:10 | NAR nar-20261224-20-10 | race_relative_calibrated_v4 | S2_core_low_variance | ◎8 グリューヴルム 29.1% / ○9 マウンテンローレル 25.0% / ▲2 グロリアムンディ 12.6% / △7 フロインフォッサル 10.2% / ★1 サラトガチップス 8.2% | 1着:3番／2着:8番／3着:1番 | 複勝 | 10000 | 0 | 6500 | -3500 |
| 12-24 20:10 | NAR nar-20261224-20-10 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎8 グリューヴルム 29.1% / ○9 マウンテンローレル 25.0% / ▲2 グロリアムンディ 12.6% / △7 フロインフォッサル 10.2% / ★1 サラトガチップス 8.2% | 1着:3番／2着:8番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 20:10 | NAR nar-20261224-20-10 | race_relative_calibrated_v4 | S4_trio_leverage | ◎8 グリューヴルム 29.1% / ○9 マウンテンローレル 25.0% / ▲2 グロリアムンディ 12.6% / △7 フロインフォッサル 10.2% / ★1 サラトガチップス 8.2% | 1着:3番／2着:8番／3着:1番 | 複勝 | 10000 | 0 | 5200 | -4800 |
| 12-24 20:10 | NAR nar-20261224-20-10 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎8 グリューヴルム 29.1% / ○9 マウンテンローレル 25.0% / ▲2 グロリアムンディ 12.6% / △7 フロインフォッサル 10.2% / ★1 サラトガチップス 8.2% | 1着:3番／2着:8番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 20:10 | NAR nar-20261224-20-10 | race_relative_calibrated_v4 | S6_equalized_win | ◎8 グリューヴルム 29.1% / ○9 マウンテンローレル 25.0% / ▲2 グロリアムンディ 12.6% / △7 フロインフォッサル 10.2% / ★1 サラトガチップス 8.2% | 1着:3番／2着:8番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 20:10 | NAR nar-20261224-20-10 | strong_logistic_c010_v2 | S1_equal_5types | ◎8 グリューヴルム 23.1% / ○9 マウンテンローレル 17.1% / ▲5 ミヤギザオウ 11.9% / △1 サラトガチップス 11.0% / ★2 グロリアムンディ 10.6% | 1着:3番／2着:8番／3着:1番 | 複勝 | 10000 | 0 | 3900 | -6100 |
| 12-24 20:10 | NAR nar-20261224-20-10 | strong_logistic_c010_v2 | S2_core_low_variance | ◎8 グリューヴルム 23.1% / ○9 マウンテンローレル 17.1% / ▲5 ミヤギザオウ 11.9% / △1 サラトガチップス 11.0% / ★2 グロリアムンディ 10.6% | 1着:3番／2着:8番／3着:1番 | 複勝 | 10000 | 0 | 6500 | -3500 |
| 12-24 20:10 | NAR nar-20261224-20-10 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎8 グリューヴルム 23.1% / ○9 マウンテンローレル 17.1% / ▲5 ミヤギザオウ 11.9% / △1 サラトガチップス 11.0% / ★2 グロリアムンディ 10.6% | 1着:3番／2着:8番／3着:1番 | ワイド | 10000 | 0 | 5610 | -4390 |
| 12-24 20:10 | NAR nar-20261224-20-10 | strong_logistic_c010_v2 | S4_trio_leverage | ◎8 グリューヴルム 23.1% / ○9 マウンテンローレル 17.1% / ▲5 ミヤギザオウ 11.9% / △1 サラトガチップス 11.0% / ★2 グロリアムンディ 10.6% | 1着:3番／2着:8番／3着:1番 | 複勝 | 10000 | 0 | 5200 | -4800 |
| 12-24 20:10 | NAR nar-20261224-20-10 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎8 グリューヴルム 23.1% / ○9 マウンテンローレル 17.1% / ▲5 ミヤギザオウ 11.9% / △1 サラトガチップス 11.0% / ★2 グロリアムンディ 10.6% | 1着:3番／2着:8番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 20:10 | NAR nar-20261224-20-10 | strong_logistic_c010_v2 | S6_equalized_win | ◎8 グリューヴルム 23.1% / ○9 マウンテンローレル 17.1% / ▲5 ミヤギザオウ 11.9% / △1 サラトガチップス 11.0% / ★2 グロリアムンディ 10.6% | 1着:3番／2着:8番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 20:00 | NAR nar-20261224-24-11 | race_relative_calibrated_v4 | S1_equal_5types | ◎6 サラサワン 26.0% / ○7 エアミアーニ 18.6% / ▲5 プリモパイソン 16.7% / △9 ロンギングナイス 14.9% / ★8 ルミナヴァル 9.9% | 1着:1番／2着:2番／3着:6番 | 複勝 | 10000 | 0 | 4200 | -5800 |
| 12-24 20:00 | NAR nar-20261224-24-11 | race_relative_calibrated_v4 | S2_core_low_variance | ◎6 サラサワン 26.0% / ○7 エアミアーニ 18.6% / ▲5 プリモパイソン 16.7% / △9 ロンギングナイス 14.9% / ★8 ルミナヴァル 9.9% | 1着:1番／2着:2番／3着:6番 | 複勝 | 10000 | 0 | 7000 | -3000 |
| 12-24 20:00 | NAR nar-20261224-24-11 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎6 サラサワン 26.0% / ○7 エアミアーニ 18.6% / ▲5 プリモパイソン 16.7% / △9 ロンギングナイス 14.9% / ★8 ルミナヴァル 9.9% | 1着:1番／2着:2番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 20:00 | NAR nar-20261224-24-11 | race_relative_calibrated_v4 | S4_trio_leverage | ◎6 サラサワン 26.0% / ○7 エアミアーニ 18.6% / ▲5 プリモパイソン 16.7% / △9 ロンギングナイス 14.9% / ★8 ルミナヴァル 9.9% | 1着:1番／2着:2番／3着:6番 | 複勝 | 10000 | 0 | 5600 | -4400 |
| 12-24 20:00 | NAR nar-20261224-24-11 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎6 サラサワン 26.0% / ○7 エアミアーニ 18.6% / ▲5 プリモパイソン 16.7% / △9 ロンギングナイス 14.9% / ★8 ルミナヴァル 9.9% | 1着:1番／2着:2番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 20:00 | NAR nar-20261224-24-11 | race_relative_calibrated_v4 | S6_equalized_win | ◎6 サラサワン 26.0% / ○7 エアミアーニ 18.6% / ▲5 プリモパイソン 16.7% / △9 ロンギングナイス 14.9% / ★8 ルミナヴァル 9.9% | 1着:1番／2着:2番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 20:00 | NAR nar-20261224-24-11 | strong_logistic_c010_v2 | S1_equal_5types | ◎9 ロンギングナイス 27.4% / ○6 サラサワン 18.9% / ▲5 プリモパイソン 17.6% / △4 ラグナキリア 7.0% / ★8 ルミナヴァル 6.9% | 1着:1番／2着:2番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 20:00 | NAR nar-20261224-24-11 | strong_logistic_c010_v2 | S2_core_low_variance | ◎9 ロンギングナイス 27.4% / ○6 サラサワン 18.9% / ▲5 プリモパイソン 17.6% / △4 ラグナキリア 7.0% / ★8 ルミナヴァル 6.9% | 1着:1番／2着:2番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 20:00 | NAR nar-20261224-24-11 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎9 ロンギングナイス 27.4% / ○6 サラサワン 18.9% / ▲5 プリモパイソン 17.6% / △4 ラグナキリア 7.0% / ★8 ルミナヴァル 6.9% | 1着:1番／2着:2番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 20:00 | NAR nar-20261224-24-11 | strong_logistic_c010_v2 | S4_trio_leverage | ◎9 ロンギングナイス 27.4% / ○6 サラサワン 18.9% / ▲5 プリモパイソン 17.6% / △4 ラグナキリア 7.0% / ★8 ルミナヴァル 6.9% | 1着:1番／2着:2番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 20:00 | NAR nar-20261224-24-11 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎9 ロンギングナイス 27.4% / ○6 サラサワン 18.9% / ▲5 プリモパイソン 17.6% / △4 ラグナキリア 7.0% / ★8 ルミナヴァル 6.9% | 1着:1番／2着:2番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 20:00 | NAR nar-20261224-24-11 | strong_logistic_c010_v2 | S6_equalized_win | ◎9 ロンギングナイス 27.4% / ○6 サラサワン 18.9% / ▲5 プリモパイソン 17.6% / △4 ラグナキリア 7.0% / ★8 ルミナヴァル 6.9% | 1着:1番／2着:2番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 19:35 | NAR nar-20261224-20-09 | race_relative_calibrated_v4 | S1_equal_5types | ◎12 スターティングナウ 45.0% / ○10 グラマラス 13.7% / ▲1 ロジマギー 11.4% / △9 ベストチング 5.0% / ★3 プリモスフィーダ 4.8% | 1着:10番／2着:5番／3着:12番 | 複勝／ワイド | 10000 | 0 | 5550 | -4450 |
| 12-24 19:35 | NAR nar-20261224-20-09 | race_relative_calibrated_v4 | S2_core_low_variance | ◎12 スターティングナウ 45.0% / ○10 グラマラス 13.7% / ▲1 ロジマギー 11.4% / △9 ベストチング 5.0% / ★3 プリモスフィーダ 4.8% | 1着:10番／2着:5番／3着:12番 | 複勝／ワイド | 10000 | 0 | 7950 | -2050 |
| 12-24 19:35 | NAR nar-20261224-20-09 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎12 スターティングナウ 45.0% / ○10 グラマラス 13.7% / ▲1 ロジマギー 11.4% / △9 ベストチング 5.0% / ★3 プリモスフィーダ 4.8% | 1着:10番／2着:5番／3着:12番 | ワイド | 10000 | 0 | 3380 | -6620 |
| 12-24 19:35 | NAR nar-20261224-20-09 | race_relative_calibrated_v4 | S4_trio_leverage | ◎12 スターティングナウ 45.0% / ○10 グラマラス 13.7% / ▲1 ロジマギー 11.4% / △9 ベストチング 5.0% / ★3 プリモスフィーダ 4.8% | 1着:10番／2着:5番／3着:12番 | 複勝／ワイド | 10000 | 0 | 8700 | -1300 |
| 12-24 19:35 | NAR nar-20261224-20-09 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎12 スターティングナウ 45.0% / ○10 グラマラス 13.7% / ▲1 ロジマギー 11.4% / △9 ベストチング 5.0% / ★3 プリモスフィーダ 4.8% | 1着:10番／2着:5番／3着:12番 | 複勝 | 10000 | 0 | 2400 | -7600 |
| 12-24 19:35 | NAR nar-20261224-20-09 | race_relative_calibrated_v4 | S6_equalized_win | ◎12 スターティングナウ 45.0% / ○10 グラマラス 13.7% / ▲1 ロジマギー 11.4% / △9 ベストチング 5.0% / ★3 プリモスフィーダ 4.8% | 1着:10番／2着:5番／3着:12番 | 単勝 | 10000 | 0 | 6750 | -3250 |
| 12-24 19:35 | NAR nar-20261224-20-09 | strong_logistic_c010_v2 | S1_equal_5types | ◎12 スターティングナウ 17.9% / ○9 ベストチング 16.8% / ▲6 グリンバーム 13.9% / △3 プリモスフィーダ 9.6% / ★10 グラマラス 8.2% | 1着:10番／2着:5番／3着:12番 | 複勝 | 10000 | 0 | 3600 | -6400 |
| 12-24 19:35 | NAR nar-20261224-20-09 | strong_logistic_c010_v2 | S2_core_low_variance | ◎12 スターティングナウ 17.9% / ○9 ベストチング 16.8% / ▲6 グリンバーム 13.9% / △3 プリモスフィーダ 9.6% / ★10 グラマラス 8.2% | 1着:10番／2着:5番／3着:12番 | 複勝 | 10000 | 0 | 6000 | -4000 |
| 12-24 19:35 | NAR nar-20261224-20-09 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎12 スターティングナウ 17.9% / ○9 ベストチング 16.8% / ▲6 グリンバーム 13.9% / △3 プリモスフィーダ 9.6% / ★10 グラマラス 8.2% | 1着:10番／2着:5番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 19:35 | NAR nar-20261224-20-09 | strong_logistic_c010_v2 | S4_trio_leverage | ◎12 スターティングナウ 17.9% / ○9 ベストチング 16.8% / ▲6 グリンバーム 13.9% / △3 プリモスフィーダ 9.6% / ★10 グラマラス 8.2% | 1着:10番／2着:5番／3着:12番 | 複勝 | 10000 | 0 | 4800 | -5200 |
| 12-24 19:35 | NAR nar-20261224-20-09 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎12 スターティングナウ 17.9% / ○9 ベストチング 16.8% / ▲6 グリンバーム 13.9% / △3 プリモスフィーダ 9.6% / ★10 グラマラス 8.2% | 1着:10番／2着:5番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 19:35 | NAR nar-20261224-20-09 | strong_logistic_c010_v2 | S6_equalized_win | ◎12 スターティングナウ 17.9% / ○9 ベストチング 16.8% / ▲6 グリンバーム 13.9% / △3 プリモスフィーダ 9.6% / ★10 グラマラス 8.2% | 1着:10番／2着:5番／3着:12番 | 単勝 | 10000 | 0 | 7500 | -2500 |
| 12-24 19:25 | NAR nar-20261224-24-10 | race_relative_calibrated_v4 | S1_equal_5types | ◎9 アルティメイタム 41.9% / ○4 インヴェスター 20.4% / ▲8 タイセイフォルテ 13.1% / △7 ミーハ 8.3% / ★12 ドラゴステ 3.7% | 1着:9番／2着:12番／3着:11番 | 単勝／複勝 | 10000 | 0 | 6100 | -3900 |
| 12-24 19:25 | NAR nar-20261224-24-10 | race_relative_calibrated_v4 | S2_core_low_variance | ◎9 アルティメイタム 41.9% / ○4 インヴェスター 20.4% / ▲8 タイセイフォルテ 13.1% / △7 ミーハ 8.3% / ★12 ドラゴステ 3.7% | 1着:9番／2着:12番／3着:11番 | 複勝／単勝 | 10000 | 0 | 8300 | -1700 |
| 12-24 19:25 | NAR nar-20261224-24-10 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎9 アルティメイタム 41.9% / ○4 インヴェスター 20.4% / ▲8 タイセイフォルテ 13.1% / △7 ミーハ 8.3% / ★12 ドラゴステ 3.7% | 1着:9番／2着:12番／3着:11番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 19:25 | NAR nar-20261224-24-10 | race_relative_calibrated_v4 | S4_trio_leverage | ◎9 アルティメイタム 41.9% / ○4 インヴェスター 20.4% / ▲8 タイセイフォルテ 13.1% / △7 ミーハ 8.3% / ★12 ドラゴステ 3.7% | 1着:9番／2着:12番／3着:11番 | 単勝／複勝 | 10000 | 0 | 7200 | -2800 |
| 12-24 19:25 | NAR nar-20261224-24-10 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎9 アルティメイタム 41.9% / ○4 インヴェスター 20.4% / ▲8 タイセイフォルテ 13.1% / △7 ミーハ 8.3% / ★12 ドラゴステ 3.7% | 1着:9番／2着:12番／3着:11番 | 単勝／複勝 | 10000 | 0 | 9200 | -800 |
| 12-24 19:25 | NAR nar-20261224-24-10 | race_relative_calibrated_v4 | S6_equalized_win | ◎9 アルティメイタム 41.9% / ○4 インヴェスター 20.4% / ▲8 タイセイフォルテ 13.1% / △7 ミーハ 8.3% / ★12 ドラゴステ 3.7% | 1着:9番／2着:12番／3着:11番 | 単勝 | 10000 | 0 | 10080 | 80 |
| 12-24 19:25 | NAR nar-20261224-24-10 | strong_logistic_c010_v2 | S1_equal_5types | ◎9 アルティメイタム 26.0% / ○8 タイセイフォルテ 13.6% / ▲7 ミーハ 12.8% / △4 インヴェスター 9.4% / ★3 ロックマジェスティ 7.4% | 1着:9番／2着:12番／3着:11番 | 単勝／複勝 | 10000 | 0 | 6100 | -3900 |
| 12-24 19:25 | NAR nar-20261224-24-10 | strong_logistic_c010_v2 | S2_core_low_variance | ◎9 アルティメイタム 26.0% / ○8 タイセイフォルテ 13.6% / ▲7 ミーハ 12.8% / △4 インヴェスター 9.4% / ★3 ロックマジェスティ 7.4% | 1着:9番／2着:12番／3着:11番 | 複勝／単勝 | 10000 | 0 | 8300 | -1700 |
| 12-24 19:25 | NAR nar-20261224-24-10 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎9 アルティメイタム 26.0% / ○8 タイセイフォルテ 13.6% / ▲7 ミーハ 12.8% / △4 インヴェスター 9.4% / ★3 ロックマジェスティ 7.4% | 1着:9番／2着:12番／3着:11番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 19:25 | NAR nar-20261224-24-10 | strong_logistic_c010_v2 | S4_trio_leverage | ◎9 アルティメイタム 26.0% / ○8 タイセイフォルテ 13.6% / ▲7 ミーハ 12.8% / △4 インヴェスター 9.4% / ★3 ロックマジェスティ 7.4% | 1着:9番／2着:12番／3着:11番 | 単勝／複勝 | 10000 | 0 | 7200 | -2800 |
| 12-24 19:25 | NAR nar-20261224-24-10 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎9 アルティメイタム 26.0% / ○8 タイセイフォルテ 13.6% / ▲7 ミーハ 12.8% / △4 インヴェスター 9.4% / ★3 ロックマジェスティ 7.4% | 1着:9番／2着:12番／3着:11番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 19:25 | NAR nar-20261224-24-10 | strong_logistic_c010_v2 | S6_equalized_win | ◎9 アルティメイタム 26.0% / ○8 タイセイフォルテ 13.6% / ▲7 ミーハ 12.8% / △4 インヴェスター 9.4% / ★3 ロックマジェスティ 7.4% | 1着:9番／2着:12番／3着:11番 | 単勝 | 10000 | 0 | 10220 | 220 |
| 12-24 19:00 | NAR nar-20261224-20-08 | race_relative_calibrated_v4 | S1_equal_5types | ◎1 アルガルヴェ 23.6% / ○7 グランドターギー 11.6% / ▲3 ベイデンフラッシュ 10.7% / △2 ゴールデンルチル 8.1% / ★10 アーティキュレート 8.0% | 1着:1番／2着:3番／3着:4番 | 単勝／複勝／馬連／ワイド | 10000 | 0 | 9210 | -790 |
| 12-24 19:00 | NAR nar-20261224-20-08 | race_relative_calibrated_v4 | S2_core_low_variance | ◎1 アルガルヴェ 23.6% / ○7 グランドターギー 11.6% / ▲3 ベイデンフラッシュ 10.7% / △2 ゴールデンルチル 8.1% / ★10 アーティキュレート 8.0% | 1着:1番／2着:3番／3着:4番 | 複勝／単勝／ワイド | 10000 | 0 | 10500 | 500 |
| 12-24 19:00 | NAR nar-20261224-20-08 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎1 アルガルヴェ 23.6% / ○7 グランドターギー 11.6% / ▲3 ベイデンフラッシュ 10.7% / △2 ゴールデンルチル 8.1% / ★10 アーティキュレート 8.0% | 1着:1番／2着:3番／3着:4番 | 馬連／ワイド | 10000 | 0 | 4340 | -5660 |
| 12-24 19:00 | NAR nar-20261224-20-08 | race_relative_calibrated_v4 | S4_trio_leverage | ◎1 アルガルヴェ 23.6% / ○7 グランドターギー 11.6% / ▲3 ベイデンフラッシュ 10.7% / △2 ゴールデンルチル 8.1% / ★10 アーティキュレート 8.0% | 1着:1番／2着:3番／3着:4番 | 単勝／複勝／ワイド | 10000 | 0 | 8800 | -1200 |
| 12-24 19:00 | NAR nar-20261224-20-08 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎1 アルガルヴェ 23.6% / ○7 グランドターギー 11.6% / ▲3 ベイデンフラッシュ 10.7% / △2 ゴールデンルチル 8.1% / ★10 アーティキュレート 8.0% | 1着:1番／2着:3番／3着:4番 | ワイド／馬連 | 10000 | 0 | 5590 | -4410 |
| 12-24 19:00 | NAR nar-20261224-20-08 | race_relative_calibrated_v4 | S6_equalized_win | ◎1 アルガルヴェ 23.6% / ○7 グランドターギー 11.6% / ▲3 ベイデンフラッシュ 10.7% / △2 ゴールデンルチル 8.1% / ★10 アーティキュレート 8.0% | 1着:1番／2着:3番／3着:4番 | 単勝 | 10000 | 0 | 9440 | -560 |
| 12-24 19:00 | NAR nar-20261224-20-08 | strong_logistic_c010_v2 | S1_equal_5types | ◎3 ベイデンフラッシュ 12.0% / ○1 アルガルヴェ 10.4% / ▲8 ローゼンブルーム 9.0% / △12 メガコウチャハイ 8.5% / ★6 トレンドマーチ 8.4% | 1着:1番／2着:3番／3着:4番 | 複勝／馬連／ワイド | 10000 | 0 | 5710 | -4290 |
| 12-24 19:00 | NAR nar-20261224-20-08 | strong_logistic_c010_v2 | S2_core_low_variance | ◎3 ベイデンフラッシュ 12.0% / ○1 アルガルヴェ 10.4% / ▲8 ローゼンブルーム 9.0% / △12 メガコウチャハイ 8.5% / ★6 トレンドマーチ 8.4% | 1着:1番／2着:3番／3着:4番 | 複勝／ワイド | 10000 | 0 | 6800 | -3200 |
| 12-24 19:00 | NAR nar-20261224-20-08 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎3 ベイデンフラッシュ 12.0% / ○1 アルガルヴェ 10.4% / ▲8 ローゼンブルーム 9.0% / △12 メガコウチャハイ 8.5% / ★6 トレンドマーチ 8.4% | 1着:1番／2着:3番／3着:4番 | 馬連／ワイド | 10000 | 0 | 4590 | -5410 |
| 12-24 19:00 | NAR nar-20261224-20-08 | strong_logistic_c010_v2 | S4_trio_leverage | ◎3 ベイデンフラッシュ 12.0% / ○1 アルガルヴェ 10.4% / ▲8 ローゼンブルーム 9.0% / △12 メガコウチャハイ 8.5% / ★6 トレンドマーチ 8.4% | 1着:1番／2着:3番／3着:4番 | 複勝／ワイド | 10000 | 0 | 7600 | -2400 |
| 12-24 19:00 | NAR nar-20261224-20-08 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎3 ベイデンフラッシュ 12.0% / ○1 アルガルヴェ 10.4% / ▲8 ローゼンブルーム 9.0% / △12 メガコウチャハイ 8.5% / ★6 トレンドマーチ 8.4% | 1着:1番／2着:3番／3着:4番 | 複勝／ワイド | 10000 | 0 | 7920 | -2080 |
| 12-24 19:00 | NAR nar-20261224-20-08 | strong_logistic_c010_v2 | S6_equalized_win | ◎3 ベイデンフラッシュ 12.0% / ○1 アルガルヴェ 10.4% / ▲8 ローゼンブルーム 9.0% / △12 メガコウチャハイ 8.5% / ★6 トレンドマーチ 8.4% | 1着:1番／2着:3番／3着:4番 | 単勝 | 10000 | 0 | 9760 | -240 |
| 12-24 18:50 | NAR nar-20261224-24-09 | race_relative_calibrated_v4 | S1_equal_5types | ◎3 バルフルール 58.2% / ○10 ジャスパーレオン 14.7% / ▲8 ブルージェネシス 12.7% / △9 カレンショー 4.6% / ★4 アサネガミ 4.2% | 1着:8番／2着:9番／3着:10番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 18:50 | NAR nar-20261224-24-09 | race_relative_calibrated_v4 | S2_core_low_variance | ◎3 バルフルール 58.2% / ○10 ジャスパーレオン 14.7% / ▲8 ブルージェネシス 12.7% / △9 カレンショー 4.6% / ★4 アサネガミ 4.2% | 1着:8番／2着:9番／3着:10番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 18:50 | NAR nar-20261224-24-09 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎3 バルフルール 58.2% / ○10 ジャスパーレオン 14.7% / ▲8 ブルージェネシス 12.7% / △9 カレンショー 4.6% / ★4 アサネガミ 4.2% | 1着:8番／2着:9番／3着:10番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 18:50 | NAR nar-20261224-24-09 | race_relative_calibrated_v4 | S4_trio_leverage | ◎3 バルフルール 58.2% / ○10 ジャスパーレオン 14.7% / ▲8 ブルージェネシス 12.7% / △9 カレンショー 4.6% / ★4 アサネガミ 4.2% | 1着:8番／2着:9番／3着:10番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 18:50 | NAR nar-20261224-24-09 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎3 バルフルール 58.2% / ○10 ジャスパーレオン 14.7% / ▲8 ブルージェネシス 12.7% / △9 カレンショー 4.6% / ★4 アサネガミ 4.2% | 1着:8番／2着:9番／3着:10番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 18:50 | NAR nar-20261224-24-09 | race_relative_calibrated_v4 | S6_equalized_win | ◎3 バルフルール 58.2% / ○10 ジャスパーレオン 14.7% / ▲8 ブルージェネシス 12.7% / △9 カレンショー 4.6% / ★4 アサネガミ 4.2% | 1着:8番／2着:9番／3着:10番 | 単勝 | 10000 | 0 | 10780 | 780 |
| 12-24 18:50 | NAR nar-20261224-24-09 | strong_logistic_c010_v2 | S1_equal_5types | ◎3 バルフルール 26.7% / ○10 ジャスパーレオン 23.8% / ▲9 カレンショー 13.0% / △8 ブルージェネシス 8.9% / ★4 アサネガミ 8.0% | 1着:8番／2着:9番／3着:10番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 18:50 | NAR nar-20261224-24-09 | strong_logistic_c010_v2 | S2_core_low_variance | ◎3 バルフルール 26.7% / ○10 ジャスパーレオン 23.8% / ▲9 カレンショー 13.0% / △8 ブルージェネシス 8.9% / ★4 アサネガミ 8.0% | 1着:8番／2着:9番／3着:10番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 18:50 | NAR nar-20261224-24-09 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎3 バルフルール 26.7% / ○10 ジャスパーレオン 23.8% / ▲9 カレンショー 13.0% / △8 ブルージェネシス 8.9% / ★4 アサネガミ 8.0% | 1着:8番／2着:9番／3着:10番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 18:50 | NAR nar-20261224-24-09 | strong_logistic_c010_v2 | S4_trio_leverage | ◎3 バルフルール 26.7% / ○10 ジャスパーレオン 23.8% / ▲9 カレンショー 13.0% / △8 ブルージェネシス 8.9% / ★4 アサネガミ 8.0% | 1着:8番／2着:9番／3着:10番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 18:50 | NAR nar-20261224-24-09 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎3 バルフルール 26.7% / ○10 ジャスパーレオン 23.8% / ▲9 カレンショー 13.0% / △8 ブルージェネシス 8.9% / ★4 アサネガミ 8.0% | 1着:8番／2着:9番／3着:10番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 18:50 | NAR nar-20261224-24-09 | strong_logistic_c010_v2 | S6_equalized_win | ◎3 バルフルール 26.7% / ○10 ジャスパーレオン 23.8% / ▲9 カレンショー 13.0% / △8 ブルージェネシス 8.9% / ★4 アサネガミ 8.0% | 1着:8番／2着:9番／3着:10番 | 単勝 | 10000 | 0 | 10780 | 780 |
| 12-24 18:25 | NAR nar-20261224-20-07 | race_relative_calibrated_v4 | S1_equal_5types | ◎2 ポリアンセモス 30.3% / ○1 サンタピア 12.2% / ▲5 マーゴットリック 10.8% / △7 ベルバード 9.0% / ★9 ピッタンヌンムル 8.9% | 1着:8番／2着:11番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 18:25 | NAR nar-20261224-20-07 | race_relative_calibrated_v4 | S2_core_low_variance | ◎2 ポリアンセモス 30.3% / ○1 サンタピア 12.2% / ▲5 マーゴットリック 10.8% / △7 ベルバード 9.0% / ★9 ピッタンヌンムル 8.9% | 1着:8番／2着:11番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 18:25 | NAR nar-20261224-20-07 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎2 ポリアンセモス 30.3% / ○1 サンタピア 12.2% / ▲5 マーゴットリック 10.8% / △7 ベルバード 9.0% / ★9 ピッタンヌンムル 8.9% | 1着:8番／2着:11番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 18:25 | NAR nar-20261224-20-07 | race_relative_calibrated_v4 | S4_trio_leverage | ◎2 ポリアンセモス 30.3% / ○1 サンタピア 12.2% / ▲5 マーゴットリック 10.8% / △7 ベルバード 9.0% / ★9 ピッタンヌンムル 8.9% | 1着:8番／2着:11番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 18:25 | NAR nar-20261224-20-07 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎2 ポリアンセモス 30.3% / ○1 サンタピア 12.2% / ▲5 マーゴットリック 10.8% / △7 ベルバード 9.0% / ★9 ピッタンヌンムル 8.9% | 1着:8番／2着:11番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 18:25 | NAR nar-20261224-20-07 | race_relative_calibrated_v4 | S6_equalized_win | ◎2 ポリアンセモス 30.3% / ○1 サンタピア 12.2% / ▲5 マーゴットリック 10.8% / △7 ベルバード 9.0% / ★9 ピッタンヌンムル 8.9% | 1着:8番／2着:11番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 18:25 | NAR nar-20261224-20-07 | strong_logistic_c010_v2 | S1_equal_5types | ◎2 ポリアンセモス 11.0% / ○7 ベルバード 9.6% / ▲11 トップダイヤ 9.5% / △14 モンゲーヴィーナス 9.2% / ★3 アフリカンビート 9.2% | 1着:8番／2着:11番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 18:25 | NAR nar-20261224-20-07 | strong_logistic_c010_v2 | S2_core_low_variance | ◎2 ポリアンセモス 11.0% / ○7 ベルバード 9.6% / ▲11 トップダイヤ 9.5% / △14 モンゲーヴィーナス 9.2% / ★3 アフリカンビート 9.2% | 1着:8番／2着:11番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 18:25 | NAR nar-20261224-20-07 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎2 ポリアンセモス 11.0% / ○7 ベルバード 9.6% / ▲11 トップダイヤ 9.5% / △14 モンゲーヴィーナス 9.2% / ★3 アフリカンビート 9.2% | 1着:8番／2着:11番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 18:25 | NAR nar-20261224-20-07 | strong_logistic_c010_v2 | S4_trio_leverage | ◎2 ポリアンセモス 11.0% / ○7 ベルバード 9.6% / ▲11 トップダイヤ 9.5% / △14 モンゲーヴィーナス 9.2% / ★3 アフリカンビート 9.2% | 1着:8番／2着:11番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 18:25 | NAR nar-20261224-20-07 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎2 ポリアンセモス 11.0% / ○7 ベルバード 9.6% / ▲11 トップダイヤ 9.5% / △14 モンゲーヴィーナス 9.2% / ★3 アフリカンビート 9.2% | 1着:8番／2着:11番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 18:25 | NAR nar-20261224-20-07 | strong_logistic_c010_v2 | S6_equalized_win | ◎2 ポリアンセモス 11.0% / ○7 ベルバード 9.6% / ▲11 トップダイヤ 9.5% / △14 モンゲーヴィーナス 9.2% / ★3 アフリカンビート 9.2% | 1着:8番／2着:11番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 18:20 | NAR nar-20261224-24-08 | race_relative_calibrated_v4 | S1_equal_5types | ◎5 ミスティブルー 35.7% / ○8 スマートサターン 20.4% / ▲2 ソダチザカリ 13.8% / △9 アイルビリーヴ 8.8% / ★1 アイビーキラリ 5.2% | 1着:3番／2着:2番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 18:20 | NAR nar-20261224-24-08 | race_relative_calibrated_v4 | S2_core_low_variance | ◎5 ミスティブルー 35.7% / ○8 スマートサターン 20.4% / ▲2 ソダチザカリ 13.8% / △9 アイルビリーヴ 8.8% / ★1 アイビーキラリ 5.2% | 1着:3番／2着:2番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 18:20 | NAR nar-20261224-24-08 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎5 ミスティブルー 35.7% / ○8 スマートサターン 20.4% / ▲2 ソダチザカリ 13.8% / △9 アイルビリーヴ 8.8% / ★1 アイビーキラリ 5.2% | 1着:3番／2着:2番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 18:20 | NAR nar-20261224-24-08 | race_relative_calibrated_v4 | S4_trio_leverage | ◎5 ミスティブルー 35.7% / ○8 スマートサターン 20.4% / ▲2 ソダチザカリ 13.8% / △9 アイルビリーヴ 8.8% / ★1 アイビーキラリ 5.2% | 1着:3番／2着:2番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 18:20 | NAR nar-20261224-24-08 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎5 ミスティブルー 35.7% / ○8 スマートサターン 20.4% / ▲2 ソダチザカリ 13.8% / △9 アイルビリーヴ 8.8% / ★1 アイビーキラリ 5.2% | 1着:3番／2着:2番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 18:20 | NAR nar-20261224-24-08 | race_relative_calibrated_v4 | S6_equalized_win | ◎5 ミスティブルー 35.7% / ○8 スマートサターン 20.4% / ▲2 ソダチザカリ 13.8% / △9 アイルビリーヴ 8.8% / ★1 アイビーキラリ 5.2% | 1着:3番／2着:2番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 18:20 | NAR nar-20261224-24-08 | strong_logistic_c010_v2 | S1_equal_5types | ◎5 ミスティブルー 23.3% / ○8 スマートサターン 18.9% / ▲6 ハクサンシャトル 15.1% / △9 アイルビリーヴ 11.4% / ★2 ソダチザカリ 7.7% | 1着:3番／2着:2番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 18:20 | NAR nar-20261224-24-08 | strong_logistic_c010_v2 | S2_core_low_variance | ◎5 ミスティブルー 23.3% / ○8 スマートサターン 18.9% / ▲6 ハクサンシャトル 15.1% / △9 アイルビリーヴ 11.4% / ★2 ソダチザカリ 7.7% | 1着:3番／2着:2番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 18:20 | NAR nar-20261224-24-08 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎5 ミスティブルー 23.3% / ○8 スマートサターン 18.9% / ▲6 ハクサンシャトル 15.1% / △9 アイルビリーヴ 11.4% / ★2 ソダチザカリ 7.7% | 1着:3番／2着:2番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 18:20 | NAR nar-20261224-24-08 | strong_logistic_c010_v2 | S4_trio_leverage | ◎5 ミスティブルー 23.3% / ○8 スマートサターン 18.9% / ▲6 ハクサンシャトル 15.1% / △9 アイルビリーヴ 11.4% / ★2 ソダチザカリ 7.7% | 1着:3番／2着:2番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 18:20 | NAR nar-20261224-24-08 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎5 ミスティブルー 23.3% / ○8 スマートサターン 18.9% / ▲6 ハクサンシャトル 15.1% / △9 アイルビリーヴ 11.4% / ★2 ソダチザカリ 7.7% | 1着:3番／2着:2番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 18:20 | NAR nar-20261224-24-08 | strong_logistic_c010_v2 | S6_equalized_win | ◎5 ミスティブルー 23.3% / ○8 スマートサターン 18.9% / ▲6 ハクサンシャトル 15.1% / △9 アイルビリーヴ 11.4% / ★2 ソダチザカリ 7.7% | 1着:3番／2着:2番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 18:10 | NAR nar-20261224-18-12 | race_relative_calibrated_v4 | S1_equal_5types | ◎9 ハイテイラオユエ 29.3% / ○12 ペプチドシナノ 22.2% / ▲4 ビップルーク 8.9% / △8 ラッキースウィッチ 7.1% / ★10 ゴールドキッド 6.3% | 1着:9番／2着:8番／3着:11番 | 単勝／複勝／馬連 | 10000 | 0 | 29240 | 19240 |
| 12-24 18:10 | NAR nar-20261224-18-12 | race_relative_calibrated_v4 | S2_core_low_variance | ◎9 ハイテイラオユエ 29.3% / ○12 ペプチドシナノ 22.2% / ▲4 ビップルーク 8.9% / △8 ラッキースウィッチ 7.1% / ★10 ゴールドキッド 6.3% | 1着:9番／2着:8番／3着:11番 | 複勝／単勝 | 10000 | 0 | 27000 | 17000 |
| 12-24 18:10 | NAR nar-20261224-18-12 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎9 ハイテイラオユエ 29.3% / ○12 ペプチドシナノ 22.2% / ▲4 ビップルーク 8.9% / △8 ラッキースウィッチ 7.1% / ★10 ゴールドキッド 6.3% | 1着:9番／2着:8番／3着:11番 | 馬連／ワイド | 10000 | 0 | 16120 | 6120 |
| 12-24 18:10 | NAR nar-20261224-18-12 | race_relative_calibrated_v4 | S4_trio_leverage | ◎9 ハイテイラオユエ 29.3% / ○12 ペプチドシナノ 22.2% / ▲4 ビップルーク 8.9% / △8 ラッキースウィッチ 7.1% / ★10 ゴールドキッド 6.3% | 1着:9番／2着:8番／3着:11番 | 単勝／複勝 | 10000 | 0 | 24400 | 14400 |
| 12-24 18:10 | NAR nar-20261224-18-12 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎9 ハイテイラオユエ 29.3% / ○12 ペプチドシナノ 22.2% / ▲4 ビップルーク 8.9% / △8 ラッキースウィッチ 7.1% / ★10 ゴールドキッド 6.3% | 1着:9番／2着:8番／3着:11番 | ワイド／馬連 | 10000 | 0 | 16120 | 6120 |
| 12-24 18:10 | NAR nar-20261224-18-12 | race_relative_calibrated_v4 | S6_equalized_win | ◎9 ハイテイラオユエ 29.3% / ○12 ペプチドシナノ 22.2% / ▲4 ビップルーク 8.9% / △8 ラッキースウィッチ 7.1% / ★10 ゴールドキッド 6.3% | 1着:9番／2着:8番／3着:11番 | 単勝 | 10000 | 0 | 18900 | 8900 |
| 12-24 18:10 | NAR nar-20261224-18-12 | strong_logistic_c010_v2 | S1_equal_5types | ◎9 ハイテイラオユエ 16.1% / ○4 ビップルーク 14.6% / ▲12 ペプチドシナノ 13.1% / △10 ゴールドキッド 9.9% / ★11 ゴールドアムレット 8.6% | 1着:9番／2着:8番／3着:11番 | 単勝／複勝 | 10000 | 0 | 21800 | 11800 |
| 12-24 18:10 | NAR nar-20261224-18-12 | strong_logistic_c010_v2 | S2_core_low_variance | ◎9 ハイテイラオユエ 16.1% / ○4 ビップルーク 14.6% / ▲12 ペプチドシナノ 13.1% / △10 ゴールドキッド 9.9% / ★11 ゴールドアムレット 8.6% | 1着:9番／2着:8番／3着:11番 | 複勝／単勝 | 10000 | 0 | 27000 | 17000 |
| 12-24 18:10 | NAR nar-20261224-18-12 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎9 ハイテイラオユエ 16.1% / ○4 ビップルーク 14.6% / ▲12 ペプチドシナノ 13.1% / △10 ゴールドキッド 9.9% / ★11 ゴールドアムレット 8.6% | 1着:9番／2着:8番／3着:11番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 18:10 | NAR nar-20261224-18-12 | strong_logistic_c010_v2 | S4_trio_leverage | ◎9 ハイテイラオユエ 16.1% / ○4 ビップルーク 14.6% / ▲12 ペプチドシナノ 13.1% / △10 ゴールドキッド 9.9% / ★11 ゴールドアムレット 8.6% | 1着:9番／2着:8番／3着:11番 | 単勝／複勝 | 10000 | 0 | 24400 | 14400 |
| 12-24 18:10 | NAR nar-20261224-18-12 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎9 ハイテイラオユエ 16.1% / ○4 ビップルーク 14.6% / ▲12 ペプチドシナノ 13.1% / △10 ゴールドキッド 9.9% / ★11 ゴールドアムレット 8.6% | 1着:9番／2着:8番／3着:11番 | 複勝／単勝 | 10000 | 0 | 22600 | 12600 |
| 12-24 18:10 | NAR nar-20261224-18-12 | strong_logistic_c010_v2 | S6_equalized_win | ◎9 ハイテイラオユエ 16.1% / ○4 ビップルーク 14.6% / ▲12 ペプチドシナノ 13.1% / △10 ゴールドキッド 9.9% / ★11 ゴールドアムレット 8.6% | 1着:9番／2着:8番／3着:11番 | 単勝 | 10000 | 0 | 22400 | 12400 |
| 12-24 17:50 | NAR nar-20261224-20-06 | race_relative_calibrated_v4 | S1_equal_5types | ◎7 クラウンブラヴォー 50.9% / ○9 ワナハヴファン 18.8% / ▲2 ホワイトマジック 12.0% / △5 アトモスフィア 4.6% / ★6 シャインフォール 3.6% | 1着:2番／2着:9番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 17:50 | NAR nar-20261224-20-06 | race_relative_calibrated_v4 | S2_core_low_variance | ◎7 クラウンブラヴォー 50.9% / ○9 ワナハヴファン 18.8% / ▲2 ホワイトマジック 12.0% / △5 アトモスフィア 4.6% / ★6 シャインフォール 3.6% | 1着:2番／2着:9番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 17:50 | NAR nar-20261224-20-06 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎7 クラウンブラヴォー 50.9% / ○9 ワナハヴファン 18.8% / ▲2 ホワイトマジック 12.0% / △5 アトモスフィア 4.6% / ★6 シャインフォール 3.6% | 1着:2番／2着:9番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 17:50 | NAR nar-20261224-20-06 | race_relative_calibrated_v4 | S4_trio_leverage | ◎7 クラウンブラヴォー 50.9% / ○9 ワナハヴファン 18.8% / ▲2 ホワイトマジック 12.0% / △5 アトモスフィア 4.6% / ★6 シャインフォール 3.6% | 1着:2番／2着:9番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 17:50 | NAR nar-20261224-20-06 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎7 クラウンブラヴォー 50.9% / ○9 ワナハヴファン 18.8% / ▲2 ホワイトマジック 12.0% / △5 アトモスフィア 4.6% / ★6 シャインフォール 3.6% | 1着:2番／2着:9番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 17:50 | NAR nar-20261224-20-06 | race_relative_calibrated_v4 | S6_equalized_win | ◎7 クラウンブラヴォー 50.9% / ○9 ワナハヴファン 18.8% / ▲2 ホワイトマジック 12.0% / △5 アトモスフィア 4.6% / ★6 シャインフォール 3.6% | 1着:2番／2着:9番／3着:1番 | 単勝 | 10000 | 0 | 4920 | -5080 |
| 12-24 17:50 | NAR nar-20261224-20-06 | strong_logistic_c010_v2 | S1_equal_5types | ◎9 ワナハヴファン 27.1% / ○7 クラウンブラヴォー 21.6% / ▲6 シャインフォール 11.8% / △5 アトモスフィア 8.0% / ★2 ホワイトマジック 7.6% | 1着:2番／2着:9番／3着:1番 | 複勝 | 10000 | 0 | 3000 | -7000 |
| 12-24 17:50 | NAR nar-20261224-20-06 | strong_logistic_c010_v2 | S2_core_low_variance | ◎9 ワナハヴファン 27.1% / ○7 クラウンブラヴォー 21.6% / ▲6 シャインフォール 11.8% / △5 アトモスフィア 8.0% / ★2 ホワイトマジック 7.6% | 1着:2番／2着:9番／3着:1番 | 複勝 | 10000 | 0 | 5000 | -5000 |
| 12-24 17:50 | NAR nar-20261224-20-06 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎9 ワナハヴファン 27.1% / ○7 クラウンブラヴォー 21.6% / ▲6 シャインフォール 11.8% / △5 アトモスフィア 8.0% / ★2 ホワイトマジック 7.6% | 1着:2番／2着:9番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 17:50 | NAR nar-20261224-20-06 | strong_logistic_c010_v2 | S4_trio_leverage | ◎9 ワナハヴファン 27.1% / ○7 クラウンブラヴォー 21.6% / ▲6 シャインフォール 11.8% / △5 アトモスフィア 8.0% / ★2 ホワイトマジック 7.6% | 1着:2番／2着:9番／3着:1番 | 複勝 | 10000 | 0 | 4000 | -6000 |
| 12-24 17:50 | NAR nar-20261224-20-06 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎9 ワナハヴファン 27.1% / ○7 クラウンブラヴォー 21.6% / ▲6 シャインフォール 11.8% / △5 アトモスフィア 8.0% / ★2 ホワイトマジック 7.6% | 1着:2番／2着:9番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 17:50 | NAR nar-20261224-20-06 | strong_logistic_c010_v2 | S6_equalized_win | ◎9 ワナハヴファン 27.1% / ○7 クラウンブラヴォー 21.6% / ▲6 シャインフォール 11.8% / △5 アトモスフィア 8.0% / ★2 ホワイトマジック 7.6% | 1着:2番／2着:9番／3着:1番 | 単勝 | 10000 | 0 | 4920 | -5080 |
| 12-24 17:43 | NAR nar-20261224-24-07 | race_relative_calibrated_v4 | S1_equal_5types | ◎7 サンロード 65.1% / ○5 マサユメ 9.8% / ▲2 エンデューロ 4.8% / △4 オルソビアンコ 4.2% / ★8 ハッピーアシュレイ 4.0% | 1着:5番／2着:7番／3着:8番 | 複勝／馬連／ワイド | 10000 | 0 | 6770 | -3230 |
| 12-24 17:43 | NAR nar-20261224-24-07 | race_relative_calibrated_v4 | S2_core_low_variance | ◎7 サンロード 65.1% / ○5 マサユメ 9.8% / ▲2 エンデューロ 4.8% / △4 オルソビアンコ 4.2% / ★8 ハッピーアシュレイ 4.0% | 1着:5番／2着:7番／3着:8番 | 複勝／ワイド | 10000 | 0 | 6950 | -3050 |
| 12-24 17:43 | NAR nar-20261224-24-07 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎7 サンロード 65.1% / ○5 マサユメ 9.8% / ▲2 エンデューロ 4.8% / △4 オルソビアンコ 4.2% / ★8 ハッピーアシュレイ 4.0% | 1着:5番／2着:7番／3着:8番 | 馬連／ワイド | 10000 | 0 | 9360 | -640 |
| 12-24 17:43 | NAR nar-20261224-24-07 | race_relative_calibrated_v4 | S4_trio_leverage | ◎7 サンロード 65.1% / ○5 マサユメ 9.8% / ▲2 エンデューロ 4.8% / △4 オルソビアンコ 4.2% / ★8 ハッピーアシュレイ 4.0% | 1着:5番／2着:7番／3着:8番 | 複勝／ワイド | 10000 | 0 | 7900 | -2100 |
| 12-24 17:43 | NAR nar-20261224-24-07 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎7 サンロード 65.1% / ○5 マサユメ 9.8% / ▲2 エンデューロ 4.8% / △4 オルソビアンコ 4.2% / ★8 ハッピーアシュレイ 4.0% | 1着:5番／2着:7番／3着:8番 | 馬連／複勝 | 10000 | 0 | 6160 | -3840 |
| 12-24 17:43 | NAR nar-20261224-24-07 | race_relative_calibrated_v4 | S6_equalized_win | ◎7 サンロード 65.1% / ○5 マサユメ 9.8% / ▲2 エンデューロ 4.8% / △4 オルソビアンコ 4.2% / ★8 ハッピーアシュレイ 4.0% | 1着:5番／2着:7番／3着:8番 | 単勝 | 10000 | 0 | 10080 | 80 |
| 12-24 17:43 | NAR nar-20261224-24-07 | strong_logistic_c010_v2 | S1_equal_5types | ◎5 マサユメ 22.6% / ○7 サンロード 17.5% / ▲2 エンデューロ 11.9% / △4 オルソビアンコ 9.9% / ★9 ハズムリズム 8.9% | 1着:5番／2着:7番／3着:8番 | 単勝／複勝／馬連／ワイド | 10000 | 0 | 15170 | 5170 |
| 12-24 17:43 | NAR nar-20261224-24-07 | strong_logistic_c010_v2 | S2_core_low_variance | ◎5 マサユメ 22.6% / ○7 サンロード 17.5% / ▲2 エンデューロ 11.9% / △4 オルソビアンコ 9.9% / ★9 ハズムリズム 8.9% | 1着:5番／2着:7番／3着:8番 | 複勝／単勝／ワイド | 10000 | 0 | 15350 | 5350 |
| 12-24 17:43 | NAR nar-20261224-24-07 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎5 マサユメ 22.6% / ○7 サンロード 17.5% / ▲2 エンデューロ 11.9% / △4 オルソビアンコ 9.9% / ★9 ハズムリズム 8.9% | 1着:5番／2着:7番／3着:8番 | 馬連／ワイド | 10000 | 0 | 8060 | -1940 |
| 12-24 17:43 | NAR nar-20261224-24-07 | strong_logistic_c010_v2 | S4_trio_leverage | ◎5 マサユメ 22.6% / ○7 サンロード 17.5% / ▲2 エンデューロ 11.9% / △4 オルソビアンコ 9.9% / ★9 ハズムリズム 8.9% | 1着:5番／2着:7番／3着:8番 | 単勝／複勝／ワイド | 10000 | 0 | 16300 | 6300 |
| 12-24 17:43 | NAR nar-20261224-24-07 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎5 マサユメ 22.6% / ○7 サンロード 17.5% / ▲2 エンデューロ 11.9% / △4 オルソビアンコ 9.9% / ★9 ハズムリズム 8.9% | 1着:5番／2着:7番／3着:8番 | ワイド／馬連 | 10000 | 0 | 8450 | -1550 |
| 12-24 17:43 | NAR nar-20261224-24-07 | strong_logistic_c010_v2 | S6_equalized_win | ◎5 マサユメ 22.6% / ○7 サンロード 17.5% / ▲2 エンデューロ 11.9% / △4 オルソビアンコ 9.9% / ★9 ハズムリズム 8.9% | 1着:5番／2着:7番／3着:8番 | 単勝 | 10000 | 0 | 11760 | 1760 |
| 12-24 17:35 | NAR nar-20261224-18-11 | race_relative_calibrated_v4 | S1_equal_5types | ◎8 ドレッド 19.7% / ○13 サンズ 19.3% / ▲7 ランニングビーチ 17.9% / △10 ピックアップライン 8.2% / ★11 モデルハント 8.1% | 1着:13番／2着:8番／3着:7番 | 複勝／馬連／ワイド | 10000 | 0 | 49510 | 39510 |
| 12-24 17:35 | NAR nar-20261224-18-11 | race_relative_calibrated_v4 | S2_core_low_variance | ◎8 ドレッド 19.7% / ○13 サンズ 19.3% / ▲7 ランニングビーチ 17.9% / △10 ピックアップライン 8.2% / ★11 モデルハント 8.1% | 1着:13番／2着:8番／3着:7番 | 複勝／ワイド | 10000 | 0 | 33050 | 23050 |
| 12-24 17:35 | NAR nar-20261224-18-11 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎8 ドレッド 19.7% / ○13 サンズ 19.3% / ▲7 ランニングビーチ 17.9% / △10 ピックアップライン 8.2% / ★11 モデルハント 8.1% | 1着:13番／2着:8番／3着:7番 | 馬連／ワイド | 10000 | 0 | 86880 | 76880 |
| 12-24 17:35 | NAR nar-20261224-18-11 | race_relative_calibrated_v4 | S4_trio_leverage | ◎8 ドレッド 19.7% / ○13 サンズ 19.3% / ▲7 ランニングビーチ 17.9% / △10 ピックアップライン 8.2% / ★11 モデルハント 8.1% | 1着:13番／2着:8番／3着:7番 | 複勝／ワイド | 10000 | 0 | 42300 | 32300 |
| 12-24 17:35 | NAR nar-20261224-18-11 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎8 ドレッド 19.7% / ○13 サンズ 19.3% / ▲7 ランニングビーチ 17.9% / △10 ピックアップライン 8.2% / ★11 モデルハント 8.1% | 1着:13番／2着:8番／3着:7番 | ワイド／馬連 | 10000 | 0 | 86880 | 76880 |
| 12-24 17:35 | NAR nar-20261224-18-11 | race_relative_calibrated_v4 | S6_equalized_win | ◎8 ドレッド 19.7% / ○13 サンズ 19.3% / ▲7 ランニングビーチ 17.9% / △10 ピックアップライン 8.2% / ★11 モデルハント 8.1% | 1着:13番／2着:8番／3着:7番 | 単勝 | 10000 | 0 | 12250 | 2250 |
| 12-24 17:35 | NAR nar-20261224-18-11 | strong_logistic_c010_v2 | S1_equal_5types | ◎13 サンズ 16.7% / ○10 ピックアップライン 13.8% / ▲12 リヴィフェイス 10.6% / △8 ドレッド 8.3% / ★1 エアポートライナー 8.3% | 1着:13番／2着:8番／3着:7番 | 単勝／複勝／馬連 | 10000 | 0 | 33980 | 23980 |
| 12-24 17:35 | NAR nar-20261224-18-11 | strong_logistic_c010_v2 | S2_core_low_variance | ◎13 サンズ 16.7% / ○10 ピックアップライン 13.8% / ▲12 リヴィフェイス 10.6% / △8 ドレッド 8.3% / ★1 エアポートライナー 8.3% | 1着:13番／2着:8番／3着:7番 | 複勝／単勝 | 10000 | 0 | 20300 | 10300 |
| 12-24 17:35 | NAR nar-20261224-18-11 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎13 サンズ 16.7% / ○10 ピックアップライン 13.8% / ▲12 リヴィフェイス 10.6% / △8 ドレッド 8.3% / ★1 エアポートライナー 8.3% | 1着:13番／2着:8番／3着:7番 | 馬連／ワイド | 10000 | 0 | 44840 | 34840 |
| 12-24 17:35 | NAR nar-20261224-18-11 | strong_logistic_c010_v2 | S4_trio_leverage | ◎13 サンズ 16.7% / ○10 ピックアップライン 13.8% / ▲12 リヴィフェイス 10.6% / △8 ドレッド 8.3% / ★1 エアポートライナー 8.3% | 1着:13番／2着:8番／3着:7番 | 単勝／複勝 | 10000 | 0 | 18200 | 8200 |
| 12-24 17:35 | NAR nar-20261224-18-11 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎13 サンズ 16.7% / ○10 ピックアップライン 13.8% / ▲12 リヴィフェイス 10.6% / △8 ドレッド 8.3% / ★1 エアポートライナー 8.3% | 1着:13番／2着:8番／3着:7番 | 馬連 | 10000 | 0 | 14900 | 4900 |
| 12-24 17:35 | NAR nar-20261224-18-11 | strong_logistic_c010_v2 | S6_equalized_win | ◎13 サンズ 16.7% / ○10 ピックアップライン 13.8% / ▲12 リヴィフェイス 10.6% / △8 ドレッド 8.3% / ★1 エアポートライナー 8.3% | 1着:13番／2着:8番／3着:7番 | 単勝 | 10000 | 0 | 11270 | 1270 |
| 12-24 17:15 | NAR nar-20261224-20-05 | race_relative_calibrated_v4 | S1_equal_5types | ◎4 カンカンガクガク 25.7% / ○6 アルジェントスピア 21.6% / ▲8 シェツィエン 15.1% / △7 カズノタカトラ 11.2% / ★3 オルテガ 9.0% | 1着:6番／2着:2番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 17:15 | NAR nar-20261224-20-05 | race_relative_calibrated_v4 | S2_core_low_variance | ◎4 カンカンガクガク 25.7% / ○6 アルジェントスピア 21.6% / ▲8 シェツィエン 15.1% / △7 カズノタカトラ 11.2% / ★3 オルテガ 9.0% | 1着:6番／2着:2番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 17:15 | NAR nar-20261224-20-05 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎4 カンカンガクガク 25.7% / ○6 アルジェントスピア 21.6% / ▲8 シェツィエン 15.1% / △7 カズノタカトラ 11.2% / ★3 オルテガ 9.0% | 1着:6番／2着:2番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 17:15 | NAR nar-20261224-20-05 | race_relative_calibrated_v4 | S4_trio_leverage | ◎4 カンカンガクガク 25.7% / ○6 アルジェントスピア 21.6% / ▲8 シェツィエン 15.1% / △7 カズノタカトラ 11.2% / ★3 オルテガ 9.0% | 1着:6番／2着:2番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 17:15 | NAR nar-20261224-20-05 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎4 カンカンガクガク 25.7% / ○6 アルジェントスピア 21.6% / ▲8 シェツィエン 15.1% / △7 カズノタカトラ 11.2% / ★3 オルテガ 9.0% | 1着:6番／2着:2番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 17:15 | NAR nar-20261224-20-05 | race_relative_calibrated_v4 | S6_equalized_win | ◎4 カンカンガクガク 25.7% / ○6 アルジェントスピア 21.6% / ▲8 シェツィエン 15.1% / △7 カズノタカトラ 11.2% / ★3 オルテガ 9.0% | 1着:6番／2着:2番／3着:8番 | 単勝 | 10000 | 0 | 5040 | -4960 |
| 12-24 17:15 | NAR nar-20261224-20-05 | strong_logistic_c010_v2 | S1_equal_5types | ◎4 カンカンガクガク 21.7% / ○6 アルジェントスピア 17.4% / ▲3 オルテガ 14.3% / △8 シェツィエン 12.6% / ★1 フェアリービリーヴ 9.8% | 1着:6番／2着:2番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 17:15 | NAR nar-20261224-20-05 | strong_logistic_c010_v2 | S2_core_low_variance | ◎4 カンカンガクガク 21.7% / ○6 アルジェントスピア 17.4% / ▲3 オルテガ 14.3% / △8 シェツィエン 12.6% / ★1 フェアリービリーヴ 9.8% | 1着:6番／2着:2番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 17:15 | NAR nar-20261224-20-05 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎4 カンカンガクガク 21.7% / ○6 アルジェントスピア 17.4% / ▲3 オルテガ 14.3% / △8 シェツィエン 12.6% / ★1 フェアリービリーヴ 9.8% | 1着:6番／2着:2番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 17:15 | NAR nar-20261224-20-05 | strong_logistic_c010_v2 | S4_trio_leverage | ◎4 カンカンガクガク 21.7% / ○6 アルジェントスピア 17.4% / ▲3 オルテガ 14.3% / △8 シェツィエン 12.6% / ★1 フェアリービリーヴ 9.8% | 1着:6番／2着:2番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 17:15 | NAR nar-20261224-20-05 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎4 カンカンガクガク 21.7% / ○6 アルジェントスピア 17.4% / ▲3 オルテガ 14.3% / △8 シェツィエン 12.6% / ★1 フェアリービリーヴ 9.8% | 1着:6番／2着:2番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 17:15 | NAR nar-20261224-20-05 | strong_logistic_c010_v2 | S6_equalized_win | ◎4 カンカンガクガク 21.7% / ○6 アルジェントスピア 17.4% / ▲3 オルテガ 14.3% / △8 シェツィエン 12.6% / ★1 フェアリービリーヴ 9.8% | 1着:6番／2着:2番／3着:8番 | 単勝 | 10000 | 0 | 4620 | -5380 |
| 12-24 17:08 | NAR nar-20261224-24-06 | race_relative_calibrated_v4 | S1_equal_5types | ◎4 フクチャンダイオウ 47.8% / ○9 クライナリーゼ 33.0% / ▲5 ロジクリスエス 8.1% / △3 クイーンサイド 2.9% / ★8 マクタン 2.5% | 1着:9番／2着:4番／3着:5番 | 複勝／馬連／ワイド | 10000 | 0 | 8800 | -1200 |
| 12-24 17:08 | NAR nar-20261224-24-06 | race_relative_calibrated_v4 | S2_core_low_variance | ◎4 フクチャンダイオウ 47.8% / ○9 クライナリーゼ 33.0% / ▲5 ロジクリスエス 8.1% / △3 クイーンサイド 2.9% / ★8 マクタン 2.5% | 1着:9番／2着:4番／3着:5番 | 複勝／ワイド | 10000 | 0 | 9050 | -950 |
| 12-24 17:08 | NAR nar-20261224-24-06 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎4 フクチャンダイオウ 47.8% / ○9 クライナリーゼ 33.0% / ▲5 ロジクリスエス 8.1% / △3 クイーンサイド 2.9% / ★8 マクタン 2.5% | 1着:9番／2着:4番／3着:5番 | 馬連／ワイド | 10000 | 0 | 14820 | 4820 |
| 12-24 17:08 | NAR nar-20261224-24-06 | race_relative_calibrated_v4 | S4_trio_leverage | ◎4 フクチャンダイオウ 47.8% / ○9 クライナリーゼ 33.0% / ▲5 ロジクリスエス 8.1% / △3 クイーンサイド 2.9% / ★8 マクタン 2.5% | 1着:9番／2着:4番／3着:5番 | 複勝／ワイド | 10000 | 0 | 9300 | -700 |
| 12-24 17:08 | NAR nar-20261224-24-06 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎4 フクチャンダイオウ 47.8% / ○9 クライナリーゼ 33.0% / ▲5 ロジクリスエス 8.1% / △3 クイーンサイド 2.9% / ★8 マクタン 2.5% | 1着:9番／2着:4番／3着:5番 | ワイド／馬連 | 10000 | 0 | 14820 | 4820 |
| 12-24 17:08 | NAR nar-20261224-24-06 | race_relative_calibrated_v4 | S6_equalized_win | ◎4 フクチャンダイオウ 47.8% / ○9 クライナリーゼ 33.0% / ▲5 ロジクリスエス 8.1% / △3 クイーンサイド 2.9% / ★8 マクタン 2.5% | 1着:9番／2着:4番／3着:5番 | 単勝 | 10000 | 0 | 10320 | 320 |
| 12-24 17:08 | NAR nar-20261224-24-06 | strong_logistic_c010_v2 | S1_equal_5types | ◎4 フクチャンダイオウ 31.0% / ○9 クライナリーゼ 18.6% / ▲5 ロジクリスエス 15.5% / △3 クイーンサイド 8.9% / ★8 マクタン 8.6% | 1着:9番／2着:4番／3着:5番 | 複勝／馬連／ワイド | 10000 | 0 | 8800 | -1200 |
| 12-24 17:08 | NAR nar-20261224-24-06 | strong_logistic_c010_v2 | S2_core_low_variance | ◎4 フクチャンダイオウ 31.0% / ○9 クライナリーゼ 18.6% / ▲5 ロジクリスエス 15.5% / △3 クイーンサイド 8.9% / ★8 マクタン 8.6% | 1着:9番／2着:4番／3着:5番 | 複勝／ワイド | 10000 | 0 | 9050 | -950 |
| 12-24 17:08 | NAR nar-20261224-24-06 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎4 フクチャンダイオウ 31.0% / ○9 クライナリーゼ 18.6% / ▲5 ロジクリスエス 15.5% / △3 クイーンサイド 8.9% / ★8 マクタン 8.6% | 1着:9番／2着:4番／3着:5番 | 馬連／ワイド | 10000 | 0 | 10830 | 830 |
| 12-24 17:08 | NAR nar-20261224-24-06 | strong_logistic_c010_v2 | S4_trio_leverage | ◎4 フクチャンダイオウ 31.0% / ○9 クライナリーゼ 18.6% / ▲5 ロジクリスエス 15.5% / △3 クイーンサイド 8.9% / ★8 マクタン 8.6% | 1着:9番／2着:4番／3着:5番 | 複勝／ワイド | 10000 | 0 | 9300 | -700 |
| 12-24 17:08 | NAR nar-20261224-24-06 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎4 フクチャンダイオウ 31.0% / ○9 クライナリーゼ 18.6% / ▲5 ロジクリスエス 15.5% / △3 クイーンサイド 8.9% / ★8 マクタン 8.6% | 1着:9番／2着:4番／3着:5番 | ワイド／馬連 | 10000 | 0 | 10830 | 830 |
| 12-24 17:08 | NAR nar-20261224-24-06 | strong_logistic_c010_v2 | S6_equalized_win | ◎4 フクチャンダイオウ 31.0% / ○9 クライナリーゼ 18.6% / ▲5 ロジクリスエス 15.5% / △3 クイーンサイド 8.9% / ★8 マクタン 8.6% | 1着:9番／2着:4番／3着:5番 | 単勝 | 10000 | 0 | 10320 | 320 |
| 12-24 17:00 | NAR nar-20261224-18-10 | race_relative_calibrated_v4 | S1_equal_5types | ◎7 チェルカトローヴァ 50.3% / ○4 アラビアンレイン 20.8% / ▲2 ノースディーバ 10.8% / △5 オルタスグロウ 3.9% / ★8 スピークイージー 3.5% | 1着:4番／2着:9番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 17:00 | NAR nar-20261224-18-10 | race_relative_calibrated_v4 | S2_core_low_variance | ◎7 チェルカトローヴァ 50.3% / ○4 アラビアンレイン 20.8% / ▲2 ノースディーバ 10.8% / △5 オルタスグロウ 3.9% / ★8 スピークイージー 3.5% | 1着:4番／2着:9番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 17:00 | NAR nar-20261224-18-10 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎7 チェルカトローヴァ 50.3% / ○4 アラビアンレイン 20.8% / ▲2 ノースディーバ 10.8% / △5 オルタスグロウ 3.9% / ★8 スピークイージー 3.5% | 1着:4番／2着:9番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 17:00 | NAR nar-20261224-18-10 | race_relative_calibrated_v4 | S4_trio_leverage | ◎7 チェルカトローヴァ 50.3% / ○4 アラビアンレイン 20.8% / ▲2 ノースディーバ 10.8% / △5 オルタスグロウ 3.9% / ★8 スピークイージー 3.5% | 1着:4番／2着:9番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 17:00 | NAR nar-20261224-18-10 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎7 チェルカトローヴァ 50.3% / ○4 アラビアンレイン 20.8% / ▲2 ノースディーバ 10.8% / △5 オルタスグロウ 3.9% / ★8 スピークイージー 3.5% | 1着:4番／2着:9番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 17:00 | NAR nar-20261224-18-10 | race_relative_calibrated_v4 | S6_equalized_win | ◎7 チェルカトローヴァ 50.3% / ○4 アラビアンレイン 20.8% / ▲2 ノースディーバ 10.8% / △5 オルタスグロウ 3.9% / ★8 スピークイージー 3.5% | 1着:4番／2着:9番／3着:5番 | 単勝 | 10000 | 0 | 7700 | -2300 |
| 12-24 17:00 | NAR nar-20261224-18-10 | strong_logistic_c010_v2 | S1_equal_5types | ◎4 アラビアンレイン 18.1% / ○7 チェルカトローヴァ 16.6% / ▲2 ノースディーバ 13.5% / △8 スピークイージー 12.9% / ★3 アイグレース 11.8% | 1着:4番／2着:9番／3着:5番 | 単勝／複勝 | 10000 | 0 | 5500 | -4500 |
| 12-24 17:00 | NAR nar-20261224-18-10 | strong_logistic_c010_v2 | S2_core_low_variance | ◎4 アラビアンレイン 18.1% / ○7 チェルカトローヴァ 16.6% / ▲2 ノースディーバ 13.5% / △8 スピークイージー 12.9% / ★3 アイグレース 11.8% | 1着:4番／2着:9番／3着:5番 | 複勝／単勝 | 10000 | 0 | 7700 | -2300 |
| 12-24 17:00 | NAR nar-20261224-18-10 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎4 アラビアンレイン 18.1% / ○7 チェルカトローヴァ 16.6% / ▲2 ノースディーバ 13.5% / △8 スピークイージー 12.9% / ★3 アイグレース 11.8% | 1着:4番／2着:9番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 17:00 | NAR nar-20261224-18-10 | strong_logistic_c010_v2 | S4_trio_leverage | ◎4 アラビアンレイン 18.1% / ○7 チェルカトローヴァ 16.6% / ▲2 ノースディーバ 13.5% / △8 スピークイージー 12.9% / ★3 アイグレース 11.8% | 1着:4番／2着:9番／3着:5番 | 単勝／複勝 | 10000 | 0 | 6600 | -3400 |
| 12-24 17:00 | NAR nar-20261224-18-10 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎4 アラビアンレイン 18.1% / ○7 チェルカトローヴァ 16.6% / ▲2 ノースディーバ 13.5% / △8 スピークイージー 12.9% / ★3 アイグレース 11.8% | 1着:4番／2着:9番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 17:00 | NAR nar-20261224-18-10 | strong_logistic_c010_v2 | S6_equalized_win | ◎4 アラビアンレイン 18.1% / ○7 チェルカトローヴァ 16.6% / ▲2 ノースディーバ 13.5% / △8 スピークイージー 12.9% / ★3 アイグレース 11.8% | 1着:4番／2着:9番／3着:5番 | 単勝 | 10000 | 0 | 7920 | -2080 |
| 12-24 16:45 | NAR nar-20261224-27-12 | race_relative_calibrated_v4 | S1_equal_5types | ◎1 アルマカン 62.5% / ○4 パリパリ 10.3% / ▲9 キャスパインパクト 10.2% / △8 テイケイアンジェ 4.8% / ★3 イエローキャブ 4.0% | 1着:1番／2着:4番／3着:3番 | 単勝／複勝／馬連／ワイド | 10000 | 0 | 9210 | -790 |
| 12-24 16:45 | NAR nar-20261224-27-12 | race_relative_calibrated_v4 | S2_core_low_variance | ◎1 アルマカン 62.5% / ○4 パリパリ 10.3% / ▲9 キャスパインパクト 10.2% / △8 テイケイアンジェ 4.8% / ★3 イエローキャブ 4.0% | 1着:1番／2着:4番／3着:3番 | 複勝／単勝／ワイド | 10000 | 0 | 9600 | -400 |
| 12-24 16:45 | NAR nar-20261224-27-12 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎1 アルマカン 62.5% / ○4 パリパリ 10.3% / ▲9 キャスパインパクト 10.2% / △8 テイケイアンジェ 4.8% / ★3 イエローキャブ 4.0% | 1着:1番／2着:4番／3着:3番 | 馬連／ワイド | 10000 | 0 | 6560 | -3440 |
| 12-24 16:45 | NAR nar-20261224-27-12 | race_relative_calibrated_v4 | S4_trio_leverage | ◎1 アルマカン 62.5% / ○4 パリパリ 10.3% / ▲9 キャスパインパクト 10.2% / △8 テイケイアンジェ 4.8% / ★3 イエローキャブ 4.0% | 1着:1番／2着:4番／3着:3番 | 単勝／複勝／ワイド | 10000 | 0 | 10400 | 400 |
| 12-24 16:45 | NAR nar-20261224-27-12 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎1 アルマカン 62.5% / ○4 パリパリ 10.3% / ▲9 キャスパインパクト 10.2% / △8 テイケイアンジェ 4.8% / ★3 イエローキャブ 4.0% | 1着:1番／2着:4番／3着:3番 | 単勝／馬連／複勝 | 10000 | 0 | 11760 | 1760 |
| 12-24 16:45 | NAR nar-20261224-27-12 | race_relative_calibrated_v4 | S6_equalized_win | ◎1 アルマカン 62.5% / ○4 パリパリ 10.3% / ▲9 キャスパインパクト 10.2% / △8 テイケイアンジェ 4.8% / ★3 イエローキャブ 4.0% | 1着:1番／2着:4番／3着:3番 | 単勝 | 10000 | 0 | 8120 | -1880 |
| 12-24 16:45 | NAR nar-20261224-27-12 | strong_logistic_c010_v2 | S1_equal_5types | ◎1 アルマカン 26.7% / ○8 テイケイアンジェ 17.5% / ▲4 パリパリ 12.6% / △9 キャスパインパクト 10.6% / ★3 イエローキャブ 6.9% | 1着:1番／2着:4番／3着:3番 | 単勝／複勝／馬連／ワイド | 10000 | 0 | 9210 | -790 |
| 12-24 16:45 | NAR nar-20261224-27-12 | strong_logistic_c010_v2 | S2_core_low_variance | ◎1 アルマカン 26.7% / ○8 テイケイアンジェ 17.5% / ▲4 パリパリ 12.6% / △9 キャスパインパクト 10.6% / ★3 イエローキャブ 6.9% | 1着:1番／2着:4番／3着:3番 | 複勝／単勝／ワイド | 10000 | 0 | 9600 | -400 |
| 12-24 16:45 | NAR nar-20261224-27-12 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎1 アルマカン 26.7% / ○8 テイケイアンジェ 17.5% / ▲4 パリパリ 12.6% / △9 キャスパインパクト 10.6% / ★3 イエローキャブ 6.9% | 1着:1番／2着:4番／3着:3番 | 馬連／ワイド | 10000 | 0 | 5040 | -4960 |
| 12-24 16:45 | NAR nar-20261224-27-12 | strong_logistic_c010_v2 | S4_trio_leverage | ◎1 アルマカン 26.7% / ○8 テイケイアンジェ 17.5% / ▲4 パリパリ 12.6% / △9 キャスパインパクト 10.6% / ★3 イエローキャブ 6.9% | 1着:1番／2着:4番／3着:3番 | 単勝／複勝／ワイド | 10000 | 0 | 8000 | -2000 |
| 12-24 16:45 | NAR nar-20261224-27-12 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎1 アルマカン 26.7% / ○8 テイケイアンジェ 17.5% / ▲4 パリパリ 12.6% / △9 キャスパインパクト 10.6% / ★3 イエローキャブ 6.9% | 1着:1番／2着:4番／3着:3番 | ワイド／馬連 | 10000 | 0 | 5040 | -4960 |
| 12-24 16:45 | NAR nar-20261224-27-12 | strong_logistic_c010_v2 | S6_equalized_win | ◎1 アルマカン 26.7% / ○8 テイケイアンジェ 17.5% / ▲4 パリパリ 12.6% / △9 キャスパインパクト 10.6% / ★3 イエローキャブ 6.9% | 1着:1番／2着:4番／3着:3番 | 単勝 | 10000 | 0 | 8120 | -1880 |
| 12-24 16:40 | NAR nar-20261224-20-04 | race_relative_calibrated_v4 | S1_equal_5types | ◎5 サンダージャポン 23.5% / ○6 イノセントブルー 19.0% / ▲2 コーゲンタフボーイ 18.0% / △4 スマイルヒーロー 15.7% / ★7 トートアボーブ 10.4% | 1着:2番／2着:6番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 16:40 | NAR nar-20261224-20-04 | race_relative_calibrated_v4 | S2_core_low_variance | ◎5 サンダージャポン 23.5% / ○6 イノセントブルー 19.0% / ▲2 コーゲンタフボーイ 18.0% / △4 スマイルヒーロー 15.7% / ★7 トートアボーブ 10.4% | 1着:2番／2着:6番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 16:40 | NAR nar-20261224-20-04 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎5 サンダージャポン 23.5% / ○6 イノセントブルー 19.0% / ▲2 コーゲンタフボーイ 18.0% / △4 スマイルヒーロー 15.7% / ★7 トートアボーブ 10.4% | 1着:2番／2着:6番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 16:40 | NAR nar-20261224-20-04 | race_relative_calibrated_v4 | S4_trio_leverage | ◎5 サンダージャポン 23.5% / ○6 イノセントブルー 19.0% / ▲2 コーゲンタフボーイ 18.0% / △4 スマイルヒーロー 15.7% / ★7 トートアボーブ 10.4% | 1着:2番／2着:6番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 16:40 | NAR nar-20261224-20-04 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎5 サンダージャポン 23.5% / ○6 イノセントブルー 19.0% / ▲2 コーゲンタフボーイ 18.0% / △4 スマイルヒーロー 15.7% / ★7 トートアボーブ 10.4% | 1着:2番／2着:6番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-24 16:40 | NAR nar-20261224-20-04 | race_relative_calibrated_v4 | S6_equalized_win | ◎5 サンダージャポン 23.5% / ○6 イノセントブルー 19.0% / ▲2 コーゲンタフボーイ 18.0% / △4 スマイルヒーロー 15.7% / ★7 トートアボーブ 10.4% | 1着:2番／2着:6番／3着:7番 | 単勝 | 10000 | 0 | 8800 | -1200 |
| 12-24 16:40 | NAR nar-20261224-20-04 | strong_logistic_c010_v2 | S1_equal_5types | ◎7 トートアボーブ 21.3% / ○1 カキクエバ 16.3% / ▲2 コーゲンタフボーイ 16.0% / △6 イノセントブルー 12.9% / ★4 スマイルヒーロー 12.4% | 1着:2番／2着:6番／3着:7番 | ワイド | 10000 | 0 | 9750 | -250 |
| 12-24 16:40 | NAR nar-20261224-20-04 | strong_logistic_c010_v2 | S2_core_low_variance | ◎7 トートアボーブ 21.3% / ○1 カキクエバ 16.3% / ▲2 コーゲンタフボーイ 16.0% / △6 イノセントブルー 12.9% / ★4 スマイルヒーロー 12.4% | 1着:2番／2着:6番／3着:7番 | ワイド | 10000 | 0 | 9750 | -250 |
| 12-24 16:40 | NAR nar-20261224-20-04 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎7 トートアボーブ 21.3% / ○1 カキクエバ 16.3% / ▲2 コーゲンタフボーイ 16.0% / △6 イノセントブルー 12.9% / ★4 スマイルヒーロー 12.4% | 1着:2番／2着:6番／3着:7番 | ワイド | 10000 | 0 | 18240 | 8240 |
| 12-24 16:40 | NAR nar-20261224-20-04 | strong_logistic_c010_v2 | S4_trio_leverage | ◎7 トートアボーブ 21.3% / ○1 カキクエバ 16.3% / ▲2 コーゲンタフボーイ 16.0% / △6 イノセントブルー 12.9% / ★4 スマイルヒーロー 12.4% | 1着:2番／2着:6番／3着:7番 | ワイド | 10000 | 0 | 6500 | -3500 |
| 12-24 16:40 | NAR nar-20261224-20-04 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎7 トートアボーブ 21.3% / ○1 カキクエバ 16.3% / ▲2 コーゲンタフボーイ 16.0% / △6 イノセントブルー 12.9% / ★4 スマイルヒーロー 12.4% | 1着:2番／2着:6番／3着:7番 | ワイド | 10000 | 0 | 26000 | 16000 |
| 12-24 16:40 | NAR nar-20261224-20-04 | strong_logistic_c010_v2 | S6_equalized_win | ◎7 トートアボーブ 21.3% / ○1 カキクエバ 16.3% / ▲2 コーゲンタフボーイ 16.0% / △6 イノセントブルー 12.9% / ★4 スマイルヒーロー 12.4% | 1着:2番／2着:6番／3着:7番 | 単勝 | 10000 | 0 | 8800 | -1200 |
| 12-24 16:33 | NAR nar-20261224-24-05 | race_relative_calibrated_v4 | S1_equal_5types | ◎11 バチラ 57.5% / ○9 メイショウバルキア 14.2% / ▲1 スティールアゲート 5.9% / △5 フォールティア 4.8% / ★6 ノーブルカグラ 4.3% | 1着:5番／2着:11番／3着:9番 | 複勝／馬連／ワイド | 10000 | 0 | 10920 | 920 |
| 12-24 16:33 | NAR nar-20261224-24-05 | race_relative_calibrated_v4 | S2_core_low_variance | ◎11 バチラ 57.5% / ○9 メイショウバルキア 14.2% / ▲1 スティールアゲート 5.9% / △5 フォールティア 4.8% / ★6 ノーブルカグラ 4.3% | 1着:5番／2着:11番／3着:9番 | 複勝／ワイド | 10000 | 0 | 8500 | -1500 |
| 12-24 16:33 | NAR nar-20261224-24-05 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎11 バチラ 57.5% / ○9 メイショウバルキア 14.2% / ▲1 スティールアゲート 5.9% / △5 フォールティア 4.8% / ★6 ノーブルカグラ 4.3% | 1着:5番／2着:11番／3着:9番 | 馬連／ワイド | 10000 | 0 | 15870 | 5870 |
| 12-24 16:33 | NAR nar-20261224-24-05 | race_relative_calibrated_v4 | S4_trio_leverage | ◎11 バチラ 57.5% / ○9 メイショウバルキア 14.2% / ▲1 スティールアゲート 5.9% / △5 フォールティア 4.8% / ★6 ノーブルカグラ 4.3% | 1着:5番／2着:11番／3着:9番 | 複勝／ワイド | 10000 | 0 | 10400 | 400 |
| 12-24 16:33 | NAR nar-20261224-24-05 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎11 バチラ 57.5% / ○9 メイショウバルキア 14.2% / ▲1 スティールアゲート 5.9% / △5 フォールティア 4.8% / ★6 ノーブルカグラ 4.3% | 1着:5番／2着:11番／3着:9番 | 馬連／複勝 | 10000 | 0 | 6820 | -3180 |
| 12-24 16:33 | NAR nar-20261224-24-05 | race_relative_calibrated_v4 | S6_equalized_win | ◎11 バチラ 57.5% / ○9 メイショウバルキア 14.2% / ▲1 スティールアゲート 5.9% / △5 フォールティア 4.8% / ★6 ノーブルカグラ 4.3% | 1着:5番／2着:11番／3着:9番 | 単勝 | 10000 | 0 | 14400 | 4400 |
| 12-24 16:33 | NAR nar-20261224-24-05 | strong_logistic_c010_v2 | S1_equal_5types | ◎11 バチラ 20.3% / ○5 フォールティア 19.8% / ▲6 ノーブルカグラ 8.9% / △9 メイショウバルキア 7.6% / ★3 ノヴァエスペランサ 7.5% | 1着:5番／2着:11番／3着:9番 | 複勝／馬連／ワイド | 10000 | 0 | 12740 | 2740 |
| 12-24 16:33 | NAR nar-20261224-24-05 | strong_logistic_c010_v2 | S2_core_low_variance | ◎11 バチラ 20.3% / ○5 フォールティア 19.8% / ▲6 ノーブルカグラ 8.9% / △9 メイショウバルキア 7.6% / ★3 ノヴァエスペランサ 7.5% | 1着:5番／2着:11番／3着:9番 | 複勝／ワイド | 10000 | 0 | 9550 | -450 |
| 12-24 16:33 | NAR nar-20261224-24-05 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎11 バチラ 20.3% / ○5 フォールティア 19.8% / ▲6 ノーブルカグラ 8.9% / △9 メイショウバルキア 7.6% / ★3 ノヴァエスペランサ 7.5% | 1着:5番／2着:11番／3着:9番 | 馬連／ワイド | 10000 | 0 | 28180 | 18180 |
| 12-24 16:33 | NAR nar-20261224-24-05 | strong_logistic_c010_v2 | S4_trio_leverage | ◎11 バチラ 20.3% / ○5 フォールティア 19.8% / ▲6 ノーブルカグラ 8.9% / △9 メイショウバルキア 7.6% / ★3 ノヴァエスペランサ 7.5% | 1着:5番／2着:11番／3着:9番 | 複勝／ワイド | 10000 | 0 | 12500 | 2500 |
| 12-24 16:33 | NAR nar-20261224-24-05 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎11 バチラ 20.3% / ○5 フォールティア 19.8% / ▲6 ノーブルカグラ 8.9% / △9 メイショウバルキア 7.6% / ★3 ノヴァエスペランサ 7.5% | 1着:5番／2着:11番／3着:9番 | ワイド／馬連 | 10000 | 0 | 23050 | 13050 |
| 12-24 16:33 | NAR nar-20261224-24-05 | strong_logistic_c010_v2 | S6_equalized_win | ◎11 バチラ 20.3% / ○5 フォールティア 19.8% / ▲6 ノーブルカグラ 8.9% / △9 メイショウバルキア 7.6% / ★3 ノヴァエスペランサ 7.5% | 1着:5番／2着:11番／3着:9番 | 単勝 | 10000 | 0 | 15120 | 5120 |


## 事後の定量診断研究（Layer A/B）
独立した事後診断。事前封印された昇格用レースを除外し、本番判定や配分を書き換えません。
診断入力コミット: 01f38e6214feb3700c89cf36e2b2981381c60c80。候補取得 162 R、封印済み除外 636 R。
定量診断データSHA: 419b438855532b8b76acef68c585b11e5c4e9586f626027906ba2a1be930ce25
JRA: 適格精算 20 R、採点 0 R / 0 開催日。判定なし（標本不足または未計測）。
NAR: 適格精算 142 R、採点 85 R / 11 開催日。診断あり。
仮説 6 件、PR候補 0 件。


[統合研究モニターへ戻る](UNIFIED_MONITOR.md)
