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
NAR: 稼働モデル race_relative_calibrated_v4。適格学習 596件（学習済み）、候補 なし、比較 0件。新候補なし。
前の試験: race_relative_calibrated_v4 対 非公開の研究対照、300件。
昇格後監視: 標本不足（179件）。自動切戻しなし。前版の保存済み証跡と再現結果の照合が必要。

## 当日・今後の予想（JST）
| 発走 | 場コード・レース | 状態 | モデル | 印・馬名・勝率 | S5の仮想配分・理由／S1の対照 |
|---|---|---|---|---|---|
| 12-22 10:40 | NAR 27 / 1R | 発走前ロック | race_relative_calibrated_v4 / S1_equal_5types | ◎5 エイシンバーマン 30.5% / ○8 ピエスダルジャン 22.0% / ▲9 サインポール 11.9% / △2 ノルドステラ 11.7% / ★1 ケンシロウニセイ 5.0% | 単勝 5 ¥2,000 / 複勝 5 ¥3,000 / 馬連 5-8 ¥700 / 馬連 5-9 ¥700 / 馬連 2-5 ¥600 / ワイド 5-8 ¥1,500 / ワイド 5-9 ¥1,500。未投資 ¥0。三連複を外し、単勝2,000円・複勝3,000円・馬連2,000円・ワイド3,000円。 |
| 12-22 10:40 | NAR 27 / 1R | 発走前ロック | race_relative_calibrated_v4 / S5_adaptive_allocator | ◎5 エイシンバーマン 30.5% / ○8 ピエスダルジャン 22.0% / ▲9 サインポール 11.9% / △2 ノルドステラ 11.7% / ★1 ケンシロウニセイ 5.0% | ワイド 5-8 ¥2,700 / ワイド 5-9 ¥1,700 / ワイド 2-5 ¥1,600 / 馬連 5-8 ¥2,000 / 馬連 5-9 ¥1,000 / 馬連 2-5 ¥1,000。未投資 ¥0。上位が競るためワイド・馬連へ配分。 p1=0.305、上位差=0.085、エントロピー=0.853。 |
| 12-22 10:40 | NAR 27 / 1R | 発走前ロック | strong_logistic_c010_v2 / S1_equal_5types | ◎8 ピエスダルジャン 29.2% / ○9 サインポール 15.4% / ▲5 エイシンバーマン 14.3% / △1 ケンシロウニセイ 8.8% / ★2 ノルドステラ 7.1% | 単勝 8 ¥2,000 / 複勝 8 ¥3,000 / 馬連 8-9 ¥700 / 馬連 5-8 ¥700 / 馬連 1-8 ¥600 / ワイド 8-9 ¥1,500 / ワイド 5-8 ¥1,500。未投資 ¥0。三連複を外し、単勝2,000円・複勝3,000円・馬連2,000円・ワイド3,000円。 |
| 12-22 10:40 | NAR 27 / 1R | 発走前ロック | strong_logistic_c010_v2 / S5_adaptive_allocator | ◎8 ピエスダルジャン 29.2% / ○9 サインポール 15.4% / ▲5 エイシンバーマン 14.3% / △1 ケンシロウニセイ 8.8% / ★2 ノルドステラ 7.1% | ワイド 8-9 ¥4,100 / ワイド 5-8 ¥3,900 / 馬連 8-9 ¥800 / 馬連 5-8 ¥800 / 馬連 1-8 ¥400。未投資 ¥0。予測が分散しているため、ワイド8,000円・馬連2,000円を仮想配分。 p1=0.292、上位差=0.138、エントロピー=0.902。 |
| 12-22 11:10 | NAR 27 / 2R | 発走前ロック | race_relative_calibrated_v4 / S1_equal_5types | ◎8 ブザービーター 55.2% / ○3 メイデンヘッド 14.2% / ▲6 シバノストムキット 11.7% / △5 リビングラヴ 7.7% / ★7 トーアグッドラック 3.6% | 単勝 8 ¥2,000 / 複勝 8 ¥3,000 / 馬連 3-8 ¥700 / 馬連 6-8 ¥700 / 馬連 5-8 ¥600 / ワイド 3-8 ¥1,500 / ワイド 6-8 ¥1,500。未投資 ¥0。三連複を外し、単勝2,000円・複勝3,000円・馬連2,000円・ワイド3,000円。 |
| 12-22 11:10 | NAR 27 / 2R | 発走前ロック | race_relative_calibrated_v4 / S5_adaptive_allocator | ◎8 ブザービーター 55.2% / ○3 メイデンヘッド 14.2% / ▲6 シバノストムキット 11.7% / △5 リビングラヴ 7.7% / ★7 トーアグッドラック 3.6% | 単勝 8 ¥5,000 / 馬連 3-8 ¥1,300 / 馬連 6-8 ¥1,000 / 馬連 5-8 ¥700 / 複勝 8 ¥2,000。未投資 ¥0。首位優勢なので、単勝5,000円・馬連3,000円・◎複勝2,000円。 p1=0.552、上位差=0.410、エントロピー=0.696。 |
| 12-22 11:10 | NAR 27 / 2R | 発走前ロック | strong_logistic_c010_v2 / S1_equal_5types | ◎8 ブザービーター 29.9% / ○6 シバノストムキット 19.1% / ▲3 メイデンヘッド 13.4% / △7 トーアグッドラック 9.4% / ★4 シャッタースピード 8.5% | 単勝 8 ¥2,000 / 複勝 8 ¥3,000 / 馬連 6-8 ¥700 / 馬連 3-8 ¥700 / 馬連 7-8 ¥600 / ワイド 6-8 ¥1,500 / ワイド 3-8 ¥1,500。未投資 ¥0。三連複を外し、単勝2,000円・複勝3,000円・馬連2,000円・ワイド3,000円。 |
| 12-22 11:10 | NAR 27 / 2R | 発走前ロック | strong_logistic_c010_v2 / S5_adaptive_allocator | ◎8 ブザービーター 29.9% / ○6 シバノストムキット 19.1% / ▲3 メイデンヘッド 13.4% / △7 トーアグッドラック 9.4% / ★4 シャッタースピード 8.5% | ワイド 6-8 ¥4,600 / ワイド 3-8 ¥3,400 / 馬連 6-8 ¥900 / 馬連 3-8 ¥600 / 馬連 7-8 ¥500。未投資 ¥0。予測が分散しているため、ワイド8,000円・馬連2,000円を仮想配分。 p1=0.299、上位差=0.108、エントロピー=0.921。 |
| 12-22 11:40 | NAR 27 / 3R | 未ロック | ― | ― | ― |
| 12-22 12:10 | NAR 27 / 4R | 未ロック | ― | ― | ― |
| 12-22 12:20 | NAR 18 / 1R | 未ロック | ― | ― | ― |
| 12-22 12:25 | NAR 22 / 1R | 未ロック | ― | ― | ― |
| 12-22 12:45 | NAR 27 / 5R | 未ロック | ― | ― | ― |
| 12-22 12:50 | NAR 18 / 2R | 未ロック | ― | ― | ― |
| 12-22 13:00 | NAR 22 / 2R | 未ロック | ― | ― | ― |
| 12-22 13:20 | NAR 18 / 3R | 未ロック | ― | ― | ― |
| 12-22 13:20 | NAR 27 / 6R | 未ロック | ― | ― | ― |
| 12-22 13:35 | NAR 22 / 3R | 未ロック | ― | ― | ― |
| 12-22 13:50 | NAR 18 / 4R | 未ロック | ― | ― | ― |
| 12-22 14:00 | NAR 27 / 7R | 未ロック | ― | ― | ― |
| 12-22 14:10 | NAR 22 / 4R | 未ロック | ― | ― | ― |
| 12-22 14:20 | NAR 18 / 5R | 未ロック | ― | ― | ― |
| 12-22 14:30 | NAR 27 / 8R | 未ロック | ― | ― | ― |
| 12-22 14:35 | NAR 24 / 1R | 未ロック | ― | ― | ― |
| 12-22 14:45 | NAR 22 / 5R | 未ロック | ― | ― | ― |
| 12-22 14:50 | NAR 18 / 6R | 未ロック | ― | ― | ― |
| 12-22 15:00 | NAR 27 / 9R | 未ロック | ― | ― | ― |
| 12-22 15:10 | NAR 24 / 2R | 未ロック | ― | ― | ― |
| 12-22 15:20 | NAR 22 / 6R | 未ロック | ― | ― | ― |
| 12-22 15:25 | NAR 18 / 7R | 未ロック | ― | ― | ― |
| 12-22 15:35 | NAR 27 / 10R | 未ロック | ― | ― | ― |
| 12-22 15:45 | NAR 24 / 3R | 未ロック | ― | ― | ― |
| 12-22 15:55 | NAR 22 / 7R | 未ロック | ― | ― | ― |
| 12-22 16:00 | NAR 18 / 8R | 未ロック | ― | ― | ― |
| 12-22 16:10 | NAR 27 / 11R | 未ロック | ― | ― | ― |
| 12-22 16:20 | NAR 24 / 4R | 未ロック | ― | ― | ― |
| 12-22 16:30 | NAR 22 / 8R | 未ロック | ― | ― | ― |
| 12-22 16:35 | NAR 18 / 9R | 未ロック | ― | ― | ― |
| 12-22 16:45 | NAR 27 / 12R | 未ロック | ― | ― | ― |
| 12-22 16:55 | NAR 24 / 5R | 未ロック | ― | ― | ― |
| 12-22 17:05 | NAR 22 / 9R | 未ロック | ― | ― | ― |
| 12-22 17:10 | NAR 18 / 10R | 未ロック | ― | ― | ― |
| 12-22 17:25 | NAR 24 / 6R | 未ロック | ― | ― | ― |
| 12-22 17:40 | NAR 22 / 10R | 未ロック | ― | ― | ― |
| 12-22 17:45 | NAR 18 / 11R | 未ロック | ― | ― | ― |
| 12-22 18:00 | NAR 24 / 7R | 未ロック | ― | ― | ― |
| 12-22 18:15 | NAR 22 / 11R | 未ロック | ― | ― | ― |
| 12-22 18:20 | NAR 18 / 12R | 未ロック | ― | ― | ― |
| 12-22 18:35 | NAR 24 / 8R | 未ロック | ― | ― | ― |
| 12-22 18:50 | NAR 22 / 12R | 未ロック | ― | ― | ― |
| 12-22 19:05 | NAR 24 / 9R | 未ロック | ― | ― | ― |
| 12-22 19:40 | NAR 24 / 10R | 未ロック | ― | ― | ― |
| 12-22 20:15 | NAR 24 / 11R | 未ロック | ― | ― | ― |
| 12-22 20:50 | NAR 24 / 12R | 未ロック | ― | ― | ― |
| 12-23 10:40 | NAR 27 / 1R | 未ロック | ― | ― | ― |
| 12-23 11:10 | NAR 27 / 2R | 未ロック | ― | ― | ― |
| 12-23 11:40 | NAR 27 / 3R | 未ロック | ― | ― | ― |
| 12-23 12:05 | NAR 22 / 1R | 未ロック | ― | ― | ― |
| 12-23 12:10 | NAR 27 / 4R | 未ロック | ― | ― | ― |
| 12-23 12:20 | NAR 18 / 1R | 未ロック | ― | ― | ― |
| 12-23 12:40 | NAR 22 / 2R | 未ロック | ― | ― | ― |
| 12-23 12:45 | NAR 27 / 5R | 未ロック | ― | ― | ― |
| 12-23 12:50 | NAR 18 / 2R | 未ロック | ― | ― | ― |
| 12-23 13:15 | NAR 22 / 3R | 未ロック | ― | ― | ― |
| 12-23 13:20 | NAR 18 / 3R | 未ロック | ― | ― | ― |
| 12-23 13:20 | NAR 27 / 6R | 未ロック | ― | ― | ― |
| 12-23 13:50 | NAR 18 / 4R | 未ロック | ― | ― | ― |
| 12-23 13:55 | NAR 22 / 4R | 未ロック | ― | ― | ― |
| 12-23 14:00 | NAR 27 / 7R | 未ロック | ― | ― | ― |
| 12-23 14:20 | NAR 18 / 5R | 未ロック | ― | ― | ― |
| 12-23 14:30 | NAR 27 / 8R | 未ロック | ― | ― | ― |
| 12-23 14:35 | NAR 22 / 5R | 未ロック | ― | ― | ― |
| 12-23 14:40 | NAR 24 / 1R | 未ロック | ― | ― | ― |
| 12-23 14:50 | NAR 18 / 6R | 未ロック | ― | ― | ― |
| 12-23 15:00 | NAR 27 / 9R | 未ロック | ― | ― | ― |
| 12-23 15:10 | NAR 22 / 6R | 未ロック | ― | ― | ― |
| 12-23 15:15 | NAR 24 / 2R | 未ロック | ― | ― | ― |
| 12-23 15:25 | NAR 18 / 7R | 未ロック | ― | ― | ― |
| 12-23 15:35 | NAR 27 / 10R | 未ロック | ― | ― | ― |
| 12-23 15:45 | NAR 22 / 7R | 未ロック | ― | ― | ― |
| 12-23 15:50 | NAR 24 / 3R | 未ロック | ― | ― | ― |
| 12-23 16:00 | NAR 18 / 8R | 未ロック | ― | ― | ― |
| 12-23 16:10 | NAR 27 / 11R | 未ロック | ― | ― | ― |
| 12-23 16:20 | NAR 22 / 8R | 未ロック | ― | ― | ― |
| 12-23 16:25 | NAR 24 / 4R | 未ロック | ― | ― | ― |
| 12-23 16:35 | NAR 18 / 9R | 未ロック | ― | ― | ― |
| 12-23 16:45 | NAR 27 / 12R | 未ロック | ― | ― | ― |
| 12-23 16:55 | NAR 22 / 9R | 未ロック | ― | ― | ― |
| 12-23 17:00 | NAR 24 / 5R | 未ロック | ― | ― | ― |
| 12-23 17:10 | NAR 18 / 10R | 未ロック | ― | ― | ― |
| 12-23 17:30 | NAR 24 / 6R | 未ロック | ― | ― | ― |
| 12-23 17:35 | NAR 22 / 10R | 未ロック | ― | ― | ― |
| 12-23 17:45 | NAR 18 / 11R | 未ロック | ― | ― | ― |
| 12-23 18:00 | NAR 24 / 7R | 未ロック | ― | ― | ― |
| 12-23 18:10 | NAR 22 / 11R | 未ロック | ― | ― | ― |
| 12-23 18:20 | NAR 18 / 12R | 未ロック | ― | ― | ― |
| 12-23 18:30 | NAR 24 / 8R | 未ロック | ― | ― | ― |
| 12-23 18:45 | NAR 22 / 12R | 未ロック | ― | ― | ― |
| 12-23 19:00 | NAR 24 / 9R | 未ロック | ― | ― | ― |
| 12-23 19:35 | NAR 24 / 10R | 未ロック | ― | ― | ― |
| 12-23 20:15 | NAR 24 / 11R | 未ロック | ― | ― | ― |
| 12-23 20:50 | NAR 24 / 12R | 未ロック | ― | ― | ― |
| 12-24 10:45 | NAR 27 / 1R | 未ロック | ― | ― | ― |
| 12-24 11:15 | NAR 27 / 2R | 未ロック | ― | ― | ― |
| 12-24 11:45 | NAR 27 / 3R | 未ロック | ― | ― | ― |
| 12-24 12:10 | NAR 18 / 1R | 未ロック | ― | ― | ― |
| 12-24 12:20 | NAR 27 / 4R | 未ロック | ― | ― | ― |
| 12-24 12:40 | NAR 18 / 2R | 未ロック | ― | ― | ― |
| 12-24 12:55 | NAR 27 / 5R | 未ロック | ― | ― | ― |
| 12-24 13:10 | NAR 18 / 3R | 未ロック | ― | ― | ― |
| 12-24 13:30 | NAR 27 / 6R | 未ロック | ― | ― | ― |
| 12-24 13:40 | NAR 18 / 4R | 未ロック | ― | ― | ― |
| 12-24 14:00 | NAR 27 / 7R | 未ロック | ― | ― | ― |
| 12-24 14:10 | NAR 18 / 5R | 未ロック | ― | ― | ― |
| 12-24 14:18 | NAR 24 / 1R | 未ロック | ― | ― | ― |
| 12-24 14:30 | NAR 27 / 8R | 未ロック | ― | ― | ― |
| 12-24 14:40 | NAR 18 / 6R | 未ロック | ― | ― | ― |
| 12-24 14:48 | NAR 24 / 2R | 未ロック | ― | ― | ― |
| 12-24 14:55 | NAR 20 / 1R | 未ロック | ― | ― | ― |
| 12-24 15:05 | NAR 27 / 9R | 未ロック | ― | ― | ― |
| 12-24 15:15 | NAR 18 / 7R | 未ロック | ― | ― | ― |
| 12-24 15:23 | NAR 24 / 3R | 未ロック | ― | ― | ― |
| 12-24 15:30 | NAR 20 / 2R | 未ロック | ― | ― | ― |
| 12-24 15:40 | NAR 27 / 10R | 未ロック | ― | ― | ― |
| 12-24 15:50 | NAR 18 / 8R | 未ロック | ― | ― | ― |
| 12-24 15:58 | NAR 24 / 4R | 未ロック | ― | ― | ― |
| 12-24 16:05 | NAR 20 / 3R | 未ロック | ― | ― | ― |
| 12-24 16:15 | NAR 27 / 11R | 未ロック | ― | ― | ― |
| 12-24 16:25 | NAR 18 / 9R | 未ロック | ― | ― | ― |
| 12-24 16:33 | NAR 24 / 5R | 未ロック | ― | ― | ― |
| 12-24 16:40 | NAR 20 / 4R | 未ロック | ― | ― | ― |
| 12-24 16:45 | NAR 27 / 12R | 未ロック | ― | ― | ― |
| 12-24 17:00 | NAR 18 / 10R | 未ロック | ― | ― | ― |
| 12-24 17:08 | NAR 24 / 6R | 未ロック | ― | ― | ― |
| 12-24 17:15 | NAR 20 / 5R | 未ロック | ― | ― | ― |
| 12-24 17:35 | NAR 18 / 11R | 未ロック | ― | ― | ― |
| 12-24 17:43 | NAR 24 / 7R | 未ロック | ― | ― | ― |
| 12-24 17:50 | NAR 20 / 6R | 未ロック | ― | ― | ― |
| 12-24 18:10 | NAR 18 / 12R | 未ロック | ― | ― | ― |
| 12-24 18:20 | NAR 24 / 8R | 未ロック | ― | ― | ― |
| 12-24 18:25 | NAR 20 / 7R | 未ロック | ― | ― | ― |
| 12-24 18:50 | NAR 24 / 9R | 未ロック | ― | ― | ― |
| 12-24 19:00 | NAR 20 / 8R | 未ロック | ― | ― | ― |
| 12-24 19:25 | NAR 24 / 10R | 未ロック | ― | ― | ― |
| 12-24 19:35 | NAR 20 / 9R | 未ロック | ― | ― | ― |
| 12-24 20:00 | NAR 24 / 11R | 未ロック | ― | ― | ― |
| 12-24 20:10 | NAR 20 / 10R | 未ロック | ― | ― | ― |
| 12-24 20:40 | NAR 24 / 12R | 未ロック | ― | ― | ― |
| 12-24 20:50 | NAR 20 / 11R | 未ロック | ― | ― | ― |
| 12-26 09:45 | JRA 09 / 1R | 未ロック | ― | ― | ― |
| 12-26 10:00 | JRA 06 / 1R | 未ロック | ― | ― | ― |
| 12-26 10:15 | JRA 09 / 2R | 未ロック | ― | ― | ― |
| 12-26 10:30 | JRA 06 / 2R | 未ロック | ― | ― | ― |
| 12-26 10:45 | JRA 09 / 3R | 未ロック | ― | ― | ― |
| 12-26 11:00 | JRA 06 / 3R | 未ロック | ― | ― | ― |
| 12-26 11:15 | JRA 09 / 4R | 未ロック | ― | ― | ― |
| 12-26 11:30 | JRA 06 / 4R | 未ロック | ― | ― | ― |
| 12-26 12:05 | JRA 09 / 5R | 未ロック | ― | ― | ― |
| 12-26 12:20 | JRA 06 / 5R | 未ロック | ― | ― | ― |
| 12-26 12:35 | JRA 09 / 6R | 未ロック | ― | ― | ― |
| 12-26 12:50 | JRA 06 / 6R | 未ロック | ― | ― | ― |
| 12-26 13:05 | JRA 09 / 7R | 未ロック | ― | ― | ― |
| 12-26 13:20 | JRA 06 / 7R | 未ロック | ― | ― | ― |
| 12-26 13:35 | JRA 09 / 8R | 未ロック | ― | ― | ― |
| 12-26 13:50 | JRA 06 / 8R | 未ロック | ― | ― | ― |
| 12-26 14:05 | JRA 09 / 9R | 未ロック | ― | ― | ― |
| 12-26 14:20 | JRA 06 / 9R | 未ロック | ― | ― | ― |
| 12-26 14:45 | JRA 09 / 10R | 未ロック | ― | ― | ― |
| 12-26 15:20 | JRA 09 / 11R | 未ロック | ― | ― | ― |
| 12-26 15:45 | JRA 06 / 11R | 未ロック | ― | ― | ― |
| 12-26 16:05 | JRA 09 / 12R | 未ロック | ― | ― | ― |
| 12-26 16:25 | JRA 06 / 12R | 未ロック | ― | ― | ― |
| 12-27 09:35 | JRA 09 / 1R | 未ロック | ― | ― | ― |
| 12-27 09:50 | JRA 06 / 1R | 未ロック | ― | ― | ― |
| 12-27 10:05 | JRA 09 / 2R | 未ロック | ― | ― | ― |
| 12-27 10:20 | JRA 06 / 2R | 未ロック | ― | ― | ― |
| 12-27 10:35 | JRA 09 / 3R | 未ロック | ― | ― | ― |
| 12-27 10:50 | JRA 06 / 3R | 未ロック | ― | ― | ― |
| 12-27 11:05 | JRA 09 / 4R | 未ロック | ― | ― | ― |
| 12-27 11:20 | JRA 06 / 4R | 未ロック | ― | ― | ― |
| 12-27 11:50 | JRA 06 / 5R | 未ロック | ― | ― | ― |
| 12-27 12:25 | JRA 09 / 6R | 未ロック | ― | ― | ― |
| 12-27 12:40 | JRA 06 / 6R | 未ロック | ― | ― | ― |
| 12-27 12:55 | JRA 09 / 7R | 未ロック | ― | ― | ― |
| 12-27 13:10 | JRA 06 / 7R | 未ロック | ― | ― | ― |
| 12-27 13:25 | JRA 09 / 8R | 未ロック | ― | ― | ― |
| 12-27 13:40 | JRA 06 / 8R | 未ロック | ― | ― | ― |
| 12-27 14:00 | JRA 09 / 9R | 未ロック | ― | ― | ― |
| 12-27 14:15 | JRA 06 / 9R | 未ロック | ― | ― | ― |
| 12-27 14:35 | JRA 09 / 10R | 未ロック | ― | ― | ― |
| 12-27 14:50 | JRA 06 / 10R | 未ロック | ― | ― | ― |
| 12-27 15:15 | JRA 09 / 11R | 未ロック | ― | ― | ― |
| 12-27 15:40 | JRA 06 / 11R | 未ロック | ― | ― | ― |
| 12-27 16:05 | JRA 09 / 12R | 未ロック | ― | ― | ― |
| 12-27 16:25 | JRA 06 / 12R | 未ロック | ― | ― | ― |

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
| NAR | baseline | S1_equal_5types | 225 | 0.0% | 62.7% | 34.2% | 2250000 | 4000 | 1667760 | -578240 | -25.7%（版混在・区間なし） | 592220 | 97.88 | -0.263 |
| NAR | baseline | S2_core_low_variance | 225 | 0.0% | 62.7% | 28.4% | 2250000 | 1500 | 1640800 | -607700 | -27.0%（版混在・区間なし） | 621800 | 71.22 | -0.380 |
| NAR | baseline | S3_quinella_wide_focus | 225 | 0.0% | 56.9% | 26.7% | 2250000 | 9400 | 1735990 | -504610 | -22.5%（版混在・区間なし） | 526190 | 162.43 | -0.139 |
| NAR | baseline | S4_trio_leverage | 225 | 0.0% | 62.7% | 27.1% | 2250000 | 1000 | 1681000 | -568000 | -25.3%（版混在・区間なし） | 591600 | 83.48 | -0.303 |
| NAR | baseline | S5_adaptive_allocator | 225 | 0.0% | 57.8% | 30.2% | 2250000 | 6000 | 1667580 | -576420 | -25.7%（版混在・区間なし） | 595220 | 160.54 | -0.161 |
| NAR | shadow | S1_equal_5types | 594 | 0.0% | 58.7% | 35.2% | 5940000 | 116200 | 4169220 | -1654580 | -28.4%（版混在・区間なし） | 1672240 | 132.56 | -0.214 |
| NAR | shadow | S2_core_low_variance | 594 | 0.0% | 58.7% | 29.2% | 5940000 | 113000 | 4339100 | -1487900 | -25.5%（版混在・区間なし） | 1544700 | 102.84 | -0.248 |
| NAR | shadow | S3_quinella_wide_focus | 594 | 0.0% | 48.7% | 27.3% | 5940000 | 125400 | 4324670 | -1489930 | -25.6%（版混在・区間なし） | 1834600 | 224.10 | -0.113 |
| NAR | shadow | S4_trio_leverage | 594 | 0.0% | 58.7% | 29.0% | 5940000 | 112000 | 4481840 | -1346160 | -23.1%（版混在・区間なし） | 1545800 | 133.32 | -0.173 |
| NAR | shadow | S5_adaptive_allocator | 594 | 0.0% | 49.6% | 24.5% | 5940000 | 119800 | 4093810 | -1726390 | -29.7%（版混在・区間なし） | 1765940 | 135.19 | -0.215 |
| TOTAL | baseline | S1_equal_5types | 225 | 0.0% | 62.7% | 34.2% | 2250000 | 4000 | 1667760 | -578240 | -25.7%（版混在・区間なし） | 592220 | 97.88 | -0.263 |
| TOTAL | baseline | S2_core_low_variance | 225 | 0.0% | 62.7% | 28.4% | 2250000 | 1500 | 1640800 | -607700 | -27.0%（版混在・区間なし） | 621800 | 71.22 | -0.380 |
| TOTAL | baseline | S3_quinella_wide_focus | 225 | 0.0% | 56.9% | 26.7% | 2250000 | 9400 | 1735990 | -504610 | -22.5%（版混在・区間なし） | 526190 | 162.43 | -0.139 |
| TOTAL | baseline | S4_trio_leverage | 225 | 0.0% | 62.7% | 27.1% | 2250000 | 1000 | 1681000 | -568000 | -25.3%（版混在・区間なし） | 591600 | 83.48 | -0.303 |
| TOTAL | baseline | S5_adaptive_allocator | 225 | 0.0% | 57.8% | 30.2% | 2250000 | 6000 | 1667580 | -576420 | -25.7%（版混在・区間なし） | 595220 | 160.54 | -0.161 |
| TOTAL | shadow | S1_equal_5types | 630 | 0.0% | 57.7% | 33.8% | 6300000 | 116200 | 4492950 | -1690850 | -27.3%（版混在・区間なし） | 1729340 | 136.88 | -0.199 |
| TOTAL | shadow | S2_core_low_variance | 630 | 0.0% | 57.7% | 27.9% | 6300000 | 113000 | 4682900 | -1504100 | -24.3%（版混在・区間なし） | 1544700 | 106.00 | -0.229 |
| TOTAL | shadow | S3_quinella_wide_focus | 630 | 0.0% | 47.8% | 26.0% | 6300000 | 125400 | 4839330 | -1335270 | -21.6%（版混在・区間なし） | 1844360 | 239.34 | -0.089 |
| TOTAL | shadow | S4_trio_leverage | 630 | 0.0% | 56.2% | 27.8% | 6300000 | 112000 | 4538040 | -1649960 | -26.7%（版混在・区間なし） | 1649960 | 130.49 | -0.204 |
| TOTAL | shadow | S5_adaptive_allocator | 630 | 0.0% | 48.6% | 23.4% | 6300000 | 119800 | 4490550 | -1689650 | -27.3%（版混在・区間なし） | 1786010 | 146.80 | -0.183 |
| JRA | shadow | S6_equalized_win | 23 | 0.0% | 52.2% | 17.4% | 230000 | 0 | 238650 | 8650 | 3.8%（標本不足） | 70240 | 176.74 | 0.021 |
| NAR | baseline | S6_equalized_win | 203 | 0.0% | 84.2% | 63.1% | 2030000 | 2000 | 1489910 | -538090 | -26.5%（標本不足） | 544850 | 49.64 | -0.535 |
| NAR | shadow | S6_equalized_win | 519 | 0.0% | 79.0% | 53.9% | 5190000 | 58100 | 3996460 | -1135440 | -22.1%（版混在・区間なし） | 1219700 | 78.47 | -0.283 |
| TOTAL | baseline | S6_equalized_win | 203 | 0.0% | 84.2% | 63.1% | 2030000 | 2000 | 1489910 | -538090 | -26.5%（標本不足） | 544850 | 49.64 | -0.535 |
| TOTAL | shadow | S6_equalized_win | 542 | 0.0% | 77.8% | 52.3% | 5420000 | 58100 | 4235110 | -1126790 | -21.0%（版混在・区間なし） | 1219700 | 84.87 | -0.248 |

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
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v2 | S2_core_low_variance | 225 | 0.0% | 62.7% | 28.4% | 2250000 | 1500 | 1640800 | -607700 | -27.0%（標本不足） | 621800 | 71.22 | -0.380 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v2 | S3_quinella_wide_focus | 225 | 0.0% | 56.9% | 26.7% | 2250000 | 9400 | 1735990 | -504610 | -22.5%（標本不足） | 526190 | 162.43 | -0.139 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v2 | S4_trio_leverage | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v2 | S5_adaptive_allocator | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v3 | S1_equal_5types | 225 | 0.0% | 62.7% | 34.2% | 2250000 | 4000 | 1667760 | -578240 | -25.7%（標本不足） | 592220 | 97.88 | -0.263 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v3 | S2_core_low_variance | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v3 | S3_quinella_wide_focus | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v3 | S4_trio_leverage | 225 | 0.0% | 62.7% | 27.1% | 2250000 | 1000 | 1681000 | -568000 | -25.3%（標本不足） | 591600 | 83.48 | -0.303 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v3 | S5_adaptive_allocator | 225 | 0.0% | 57.8% | 30.2% | 2250000 | 6000 | 1667580 | -576420 | -25.7%（標本不足） | 595220 | 160.54 | -0.161 |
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
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v2 | S2_core_low_variance | 225 | 0.0% | 56.4% | 28.4% | 2250000 | 1500 | 1679000 | -569500 | -25.3%（標本不足） | 569500 | 117.22 | -0.215 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v2 | S3_quinella_wide_focus | 225 | 0.0% | 44.9% | 26.7% | 2250000 | 9200 | 1922190 | -318610 | -14.2%（標本不足） | 590450 | 332.86 | -0.040 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v2 | S4_trio_leverage | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v2 | S5_adaptive_allocator | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v3 | S1_equal_5types | 225 | 0.0% | 56.4% | 35.6% | 2250000 | 3400 | 1702680 | -543920 | -24.2%（標本不足） | 543920 | 180.68 | -0.133 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v3 | S2_core_low_variance | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v3 | S3_quinella_wide_focus | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v3 | S4_trio_leverage | 225 | 0.0% | 56.4% | 29.3% | 2250000 | 1000 | 1721000 | -528000 | -23.5%（標本不足） | 528000 | 137.85 | -0.169 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v3 | S5_adaptive_allocator | 225 | 0.0% | 47.6% | 24.4% | 2250000 | 4900 | 1745490 | -499610 | -22.3%（標本不足） | 504510 | 173.00 | -0.119 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v2 | S1_equal_5types | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v2 | S2_core_low_variance | 225 | 0.0% | 62.7% | 28.4% | 2250000 | 1500 | 1640800 | -607700 | -27.0%（標本不足） | 621800 | 71.22 | -0.380 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v2 | S3_quinella_wide_focus | 225 | 0.0% | 56.9% | 26.7% | 2250000 | 9400 | 1735990 | -504610 | -22.5%（標本不足） | 526190 | 162.43 | -0.139 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v2 | S4_trio_leverage | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v2 | S5_adaptive_allocator | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v3 | S1_equal_5types | 225 | 0.0% | 62.7% | 34.2% | 2250000 | 4000 | 1667760 | -578240 | -25.7%（標本不足） | 592220 | 97.88 | -0.263 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v3 | S2_core_low_variance | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v3 | S3_quinella_wide_focus | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v3 | S4_trio_leverage | 225 | 0.0% | 62.7% | 27.1% | 2250000 | 1000 | 1681000 | -568000 | -25.3%（標本不足） | 591600 | 83.48 | -0.303 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v3 | S5_adaptive_allocator | 225 | 0.0% | 57.8% | 30.2% | 2250000 | 6000 | 1667580 | -576420 | -25.7%（標本不足） | 595220 | 160.54 | -0.161 |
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
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v2 | S2_core_low_variance | 225 | 0.0% | 56.4% | 28.4% | 2250000 | 1500 | 1679000 | -569500 | -25.3%（標本不足） | 569500 | 117.22 | -0.215 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v2 | S3_quinella_wide_focus | 225 | 0.0% | 44.9% | 26.7% | 2250000 | 9200 | 1922190 | -318610 | -14.2%（標本不足） | 590450 | 332.86 | -0.040 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v2 | S4_trio_leverage | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v2 | S5_adaptive_allocator | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v3 | S1_equal_5types | 225 | 0.0% | 56.4% | 35.6% | 2250000 | 3400 | 1702680 | -543920 | -24.2%（標本不足） | 543920 | 180.68 | -0.133 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v3 | S2_core_low_variance | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v3 | S3_quinella_wide_focus | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v3 | S4_trio_leverage | 225 | 0.0% | 56.4% | 29.3% | 2250000 | 1000 | 1721000 | -528000 | -23.5%（標本不足） | 528000 | 137.85 | -0.169 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v3 | S5_adaptive_allocator | 225 | 0.0% | 47.6% | 24.4% | 2250000 | 4900 | 1745490 | -499610 | -22.3%（標本不足） | 504510 | 173.00 | -0.119 |
| JRA | shadow | race_relative_calibrated_v4 | win_odds_equalized_v1 | S6_equalized_win | 23 | 0.0% | 52.2% | 17.4% | 230000 | 0 | 238650 | 8650 | 3.8%（標本不足） | 70240 | 176.74 | 0.021 |
| NAR | baseline | race_relative_calibrated_v4 | win_odds_equalized_v1 | S6_equalized_win | 203 | 0.0% | 84.2% | 63.1% | 2030000 | 2000 | 1489910 | -538090 | -26.5%（標本不足） | 544850 | 49.64 | -0.535 |
| NAR | shadow | race_relative_calibrated_v4 | win_odds_equalized_v1 | S6_equalized_win | 316 | 0.0% | 82.3% | 59.5% | 3160000 | 55200 | 2478050 | -626750 | -20.2%（-29.4%〜-9.6%） | 722020 | 84.72 | -0.240 |
| NAR | shadow | strong_logistic_c010_v2 | win_odds_equalized_v1 | S6_equalized_win | 203 | 0.0% | 73.9% | 45.3% | 2030000 | 2900 | 1518410 | -508690 | -25.1%（標本不足） | 523020 | 67.89 | -0.369 |
| TOTAL | baseline | race_relative_calibrated_v4 | win_odds_equalized_v1 | S6_equalized_win | 203 | 0.0% | 84.2% | 63.1% | 2030000 | 2000 | 1489910 | -538090 | -26.5%（標本不足） | 544850 | 49.64 | -0.535 |
| TOTAL | shadow | race_relative_calibrated_v4 | win_odds_equalized_v1 | S6_equalized_win | 339 | 0.0% | 80.2% | 56.6% | 3390000 | 55200 | 2716700 | -618100 | -18.5%（-28.0%〜-8.0%） | 722020 | 93.72 | -0.199 |
| TOTAL | shadow | strong_logistic_c010_v2 | win_odds_equalized_v1 | S6_equalized_win | 203 | 0.0% | 73.9% | 45.3% | 2030000 | 2900 | 1518410 | -508690 | -25.1%（標本不足） | 523020 | 67.89 | -0.369 |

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
| NAR | baseline | race_relative_calibrated_v4 | 複勝 | 225 | 139 | 61.8% | 22500 | 0 | 17020 | -5480 | -24.4% | 5510 |
| NAR | baseline | race_relative_calibrated_v4 | 馬連 | 225 | 85 | 37.8% | 67500 | 400 | 54940 | -12160 | -18.1% | 14920 |
| NAR | baseline | race_relative_calibrated_v4 | 三連複 | 225 | 58 | 25.8% | 67500 | 600 | 40070 | -26830 | -40.1% | 32040 |
| NAR | baseline | race_relative_calibrated_v4 | ワイド | 225 | 114 | 50.7% | 45000 | 100 | 32440 | -12460 | -27.8% | 12980 |
| NAR | baseline | race_relative_calibrated_v4 | 単勝 | 225 | 69 | 30.7% | 22500 | 0 | 15160 | -7340 | -32.6% | 7810 |
| NAR | shadow | race_relative_calibrated_v4 | 複勝 | 369 | 213 | 59.5% | 36900 | 1100 | 29180 | -6620 | -18.5% | 7560 |
| NAR | shadow | race_relative_calibrated_v4 | 馬連 | 369 | 101 | 28.2% | 110700 | 3500 | 59990 | -47210 | -44.0% | 50860 |
| NAR | shadow | race_relative_calibrated_v4 | 三連複 | 369 | 65 | 18.2% | 110700 | 3800 | 61390 | -45510 | -42.6% | 45510 |
| NAR | shadow | race_relative_calibrated_v4 | ワイド | 369 | 146 | 40.8% | 73800 | 2300 | 52300 | -19200 | -26.9% | 22510 |
| NAR | shadow | race_relative_calibrated_v4 | 単勝 | 369 | 108 | 30.2% | 36900 | 1100 | 20830 | -14970 | -41.8% | 15140 |
| NAR | shadow | strong_logistic_c010_v2 | 複勝 | 225 | 125 | 55.6% | 22500 | 0 | 19710 | -2790 | -12.4% | 3010 |
| NAR | shadow | strong_logistic_c010_v2 | 馬連 | 225 | 53 | 23.6% | 67500 | 300 | 61860 | -5340 | -7.9% | 23080 |
| NAR | shadow | strong_logistic_c010_v2 | 三連複 | 225 | 34 | 15.1% | 67500 | 600 | 39700 | -27200 | -40.7% | 27200 |
| NAR | shadow | strong_logistic_c010_v2 | ワイド | 225 | 82 | 36.4% | 45000 | 100 | 32580 | -12320 | -27.4% | 12490 |
| NAR | shadow | strong_logistic_c010_v2 | 単勝 | 225 | 43 | 19.1% | 22500 | 0 | 10240 | -12260 | -54.5% | 12260 |
| TOTAL | baseline | race_relative_calibrated_v4 | 複勝 | 225 | 139 | 61.8% | 22500 | 0 | 17020 | -5480 | -24.4% | 5510 |
| TOTAL | baseline | race_relative_calibrated_v4 | 馬連 | 225 | 85 | 37.8% | 67500 | 400 | 54940 | -12160 | -18.1% | 14920 |
| TOTAL | baseline | race_relative_calibrated_v4 | 三連複 | 225 | 58 | 25.8% | 67500 | 600 | 40070 | -26830 | -40.1% | 32040 |
| TOTAL | baseline | race_relative_calibrated_v4 | ワイド | 225 | 114 | 50.7% | 45000 | 100 | 32440 | -12460 | -27.8% | 12980 |
| TOTAL | baseline | race_relative_calibrated_v4 | 単勝 | 225 | 69 | 30.7% | 22500 | 0 | 15160 | -7340 | -32.6% | 7810 |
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
| TOTAL | shadow | strong_logistic_c010_v2 | 複勝 | 225 | 125 | 55.6% | 22500 | 0 | 19710 | -2790 | -12.4% | 3010 |
| TOTAL | shadow | strong_logistic_c010_v2 | 馬連 | 225 | 53 | 23.6% | 67500 | 300 | 61860 | -5340 | -7.9% | 23080 |
| TOTAL | shadow | strong_logistic_c010_v2 | 三連複 | 225 | 34 | 15.1% | 67500 | 600 | 39700 | -27200 | -40.7% | 27200 |
| TOTAL | shadow | strong_logistic_c010_v2 | ワイド | 225 | 82 | 36.4% | 45000 | 100 | 32580 | -12320 | -27.4% | 12490 |
| TOTAL | shadow | strong_logistic_c010_v2 | 単勝 | 225 | 43 | 19.1% | 22500 | 0 | 10240 | -12260 | -54.5% | 12260 |

## 直近の精算（20レースまで）

| 発走 | レース | モデル | 戦略 | 印 | 確定上位 | 的中券種 | 投資 | 返還 | 払戻 | 純損益 |
|---|---|---|---|---|---|---|---|---|---|---|
| 12-21 20:50 | NAR nar-20261221-32-12 | race_relative_calibrated_v4 | S1_equal_5types | ◎14 キョウエイシュバル 36.3% / ○7 カンフージョン 16.1% / ▲1 ジェイエルトランプ 13.2% / △5 テーオーシーザー 10.1% / ★10 アレステリオス 8.7% | 1着:1番／2着:7番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-21 20:50 | NAR nar-20261221-32-12 | race_relative_calibrated_v4 | S2_core_low_variance | ◎14 キョウエイシュバル 36.3% / ○7 カンフージョン 16.1% / ▲1 ジェイエルトランプ 13.2% / △5 テーオーシーザー 10.1% / ★10 アレステリオス 8.7% | 1着:1番／2着:7番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-21 20:50 | NAR nar-20261221-32-12 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎14 キョウエイシュバル 36.3% / ○7 カンフージョン 16.1% / ▲1 ジェイエルトランプ 13.2% / △5 テーオーシーザー 10.1% / ★10 アレステリオス 8.7% | 1着:1番／2着:7番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-21 20:50 | NAR nar-20261221-32-12 | race_relative_calibrated_v4 | S4_trio_leverage | ◎14 キョウエイシュバル 36.3% / ○7 カンフージョン 16.1% / ▲1 ジェイエルトランプ 13.2% / △5 テーオーシーザー 10.1% / ★10 アレステリオス 8.7% | 1着:1番／2着:7番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-21 20:50 | NAR nar-20261221-32-12 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎14 キョウエイシュバル 36.3% / ○7 カンフージョン 16.1% / ▲1 ジェイエルトランプ 13.2% / △5 テーオーシーザー 10.1% / ★10 アレステリオス 8.7% | 1着:1番／2着:7番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-21 20:50 | NAR nar-20261221-32-12 | race_relative_calibrated_v4 | S6_equalized_win | ◎14 キョウエイシュバル 36.3% / ○7 カンフージョン 16.1% / ▲1 ジェイエルトランプ 13.2% / △5 テーオーシーザー 10.1% / ★10 アレステリオス 8.7% | 1着:1番／2着:7番／3着:4番 | 単勝 | 10000 | 0 | 12480 | 2480 |
| 12-21 20:50 | NAR nar-20261221-32-12 | strong_logistic_c010_v2 | S1_equal_5types | ◎14 キョウエイシュバル 24.8% / ○7 カンフージョン 15.6% / ▲5 テーオーシーザー 12.7% / △1 ジェイエルトランプ 8.9% / ★12 ユイノササヤキ 6.4% | 1着:1番／2着:7番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-21 20:50 | NAR nar-20261221-32-12 | strong_logistic_c010_v2 | S2_core_low_variance | ◎14 キョウエイシュバル 24.8% / ○7 カンフージョン 15.6% / ▲5 テーオーシーザー 12.7% / △1 ジェイエルトランプ 8.9% / ★12 ユイノササヤキ 6.4% | 1着:1番／2着:7番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-21 20:50 | NAR nar-20261221-32-12 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎14 キョウエイシュバル 24.8% / ○7 カンフージョン 15.6% / ▲5 テーオーシーザー 12.7% / △1 ジェイエルトランプ 8.9% / ★12 ユイノササヤキ 6.4% | 1着:1番／2着:7番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-21 20:50 | NAR nar-20261221-32-12 | strong_logistic_c010_v2 | S4_trio_leverage | ◎14 キョウエイシュバル 24.8% / ○7 カンフージョン 15.6% / ▲5 テーオーシーザー 12.7% / △1 ジェイエルトランプ 8.9% / ★12 ユイノササヤキ 6.4% | 1着:1番／2着:7番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-21 20:50 | NAR nar-20261221-32-12 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎14 キョウエイシュバル 24.8% / ○7 カンフージョン 15.6% / ▲5 テーオーシーザー 12.7% / △1 ジェイエルトランプ 8.9% / ★12 ユイノササヤキ 6.4% | 1着:1番／2着:7番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-21 20:50 | NAR nar-20261221-32-12 | strong_logistic_c010_v2 | S6_equalized_win | ◎14 キョウエイシュバル 24.8% / ○7 カンフージョン 15.6% / ▲5 テーオーシーザー 12.7% / △1 ジェイエルトランプ 8.9% / ★12 ユイノササヤキ 6.4% | 1着:1番／2着:7番／3着:4番 | 単勝 | 10000 | 0 | 12480 | 2480 |
| 12-21 20:40 | NAR nar-20261221-24-12 | race_relative_calibrated_v4 | S1_equal_5types | ◎6 レッドジルベスター 16.0% / ○4 リアンマカ 13.2% / ▲8 オーケーグレイス 11.1% / △3 ケイズシャーロット 9.6% / ★10 ケープティアラ 9.3% | 1着:4番／2着:5番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-21 20:40 | NAR nar-20261221-24-12 | race_relative_calibrated_v4 | S2_core_low_variance | ◎6 レッドジルベスター 16.0% / ○4 リアンマカ 13.2% / ▲8 オーケーグレイス 11.1% / △3 ケイズシャーロット 9.6% / ★10 ケープティアラ 9.3% | 1着:4番／2着:5番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-21 20:40 | NAR nar-20261221-24-12 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎6 レッドジルベスター 16.0% / ○4 リアンマカ 13.2% / ▲8 オーケーグレイス 11.1% / △3 ケイズシャーロット 9.6% / ★10 ケープティアラ 9.3% | 1着:4番／2着:5番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-21 20:40 | NAR nar-20261221-24-12 | race_relative_calibrated_v4 | S4_trio_leverage | ◎6 レッドジルベスター 16.0% / ○4 リアンマカ 13.2% / ▲8 オーケーグレイス 11.1% / △3 ケイズシャーロット 9.6% / ★10 ケープティアラ 9.3% | 1着:4番／2着:5番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-21 20:40 | NAR nar-20261221-24-12 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎6 レッドジルベスター 16.0% / ○4 リアンマカ 13.2% / ▲8 オーケーグレイス 11.1% / △3 ケイズシャーロット 9.6% / ★10 ケープティアラ 9.3% | 1着:4番／2着:5番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-21 20:40 | NAR nar-20261221-24-12 | race_relative_calibrated_v4 | S6_equalized_win | ◎6 レッドジルベスター 16.0% / ○4 リアンマカ 13.2% / ▲8 オーケーグレイス 11.1% / △3 ケイズシャーロット 9.6% / ★10 ケープティアラ 9.3% | 1着:4番／2着:5番／3着:12番 | 単勝 | 10000 | 0 | 8160 | -1840 |
| 12-21 20:40 | NAR nar-20261221-24-12 | strong_logistic_c010_v2 | S1_equal_5types | ◎6 レッドジルベスター 19.8% / ○8 オーケーグレイス 13.1% / ▲3 ケイズシャーロット 9.8% / △1 テルレーヌ 8.5% / ★4 リアンマカ 8.2% | 1着:4番／2着:5番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-21 20:40 | NAR nar-20261221-24-12 | strong_logistic_c010_v2 | S2_core_low_variance | ◎6 レッドジルベスター 19.8% / ○8 オーケーグレイス 13.1% / ▲3 ケイズシャーロット 9.8% / △1 テルレーヌ 8.5% / ★4 リアンマカ 8.2% | 1着:4番／2着:5番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-21 20:40 | NAR nar-20261221-24-12 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎6 レッドジルベスター 19.8% / ○8 オーケーグレイス 13.1% / ▲3 ケイズシャーロット 9.8% / △1 テルレーヌ 8.5% / ★4 リアンマカ 8.2% | 1着:4番／2着:5番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-21 20:40 | NAR nar-20261221-24-12 | strong_logistic_c010_v2 | S4_trio_leverage | ◎6 レッドジルベスター 19.8% / ○8 オーケーグレイス 13.1% / ▲3 ケイズシャーロット 9.8% / △1 テルレーヌ 8.5% / ★4 リアンマカ 8.2% | 1着:4番／2着:5番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-21 20:40 | NAR nar-20261221-24-12 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎6 レッドジルベスター 19.8% / ○8 オーケーグレイス 13.1% / ▲3 ケイズシャーロット 9.8% / △1 テルレーヌ 8.5% / ★4 リアンマカ 8.2% | 1着:4番／2着:5番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-21 20:40 | NAR nar-20261221-24-12 | strong_logistic_c010_v2 | S6_equalized_win | ◎6 レッドジルベスター 19.8% / ○8 オーケーグレイス 13.1% / ▲3 ケイズシャーロット 9.8% / △1 テルレーヌ 8.5% / ★4 リアンマカ 8.2% | 1着:4番／2着:5番／3着:12番 | 単勝 | 10000 | 0 | 7480 | -2520 |
| 12-21 20:20 | NAR nar-20261221-32-11 | race_relative_calibrated_v4 | S1_equal_5types | ◎11 フラクタル 25.5% / ○5 スペシャルホリデー 17.3% / ▲6 ツモ 13.6% / △8 ピストンボーイ 9.1% / ★4 ヴィアトル 7.6% | 1着:11番／2着:5番／3着:8番 | 単勝／複勝／馬連／ワイド | 10000 | 0 | 10310 | 310 |
| 12-21 20:20 | NAR nar-20261221-32-11 | race_relative_calibrated_v4 | S2_core_low_variance | ◎11 フラクタル 25.5% / ○5 スペシャルホリデー 17.3% / ▲6 ツモ 13.6% / △8 ピストンボーイ 9.1% / ★4 ヴィアトル 7.6% | 1着:11番／2着:5番／3着:8番 | 複勝／単勝／ワイド | 10000 | 0 | 11050 | 1050 |
| 12-21 20:20 | NAR nar-20261221-32-11 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎11 フラクタル 25.5% / ○5 スペシャルホリデー 17.3% / ▲6 ツモ 13.6% / △8 ピストンボーイ 9.1% / ★4 ヴィアトル 7.6% | 1着:11番／2着:5番／3着:8番 | 馬連／ワイド | 10000 | 0 | 11450 | 1450 |
| 12-21 20:20 | NAR nar-20261221-32-11 | race_relative_calibrated_v4 | S4_trio_leverage | ◎11 フラクタル 25.5% / ○5 スペシャルホリデー 17.3% / ▲6 ツモ 13.6% / △8 ピストンボーイ 9.1% / ★4 ヴィアトル 7.6% | 1着:11番／2着:5番／3着:8番 | 単勝／複勝／ワイド | 10000 | 0 | 11700 | 1700 |
| 12-21 20:20 | NAR nar-20261221-32-11 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎11 フラクタル 25.5% / ○5 スペシャルホリデー 17.3% / ▲6 ツモ 13.6% / △8 ピストンボーイ 9.1% / ★4 ヴィアトル 7.6% | 1着:11番／2着:5番／3着:8番 | ワイド／馬連 | 10000 | 0 | 11450 | 1450 |
| 12-21 20:20 | NAR nar-20261221-32-11 | race_relative_calibrated_v4 | S6_equalized_win | ◎11 フラクタル 25.5% / ○5 スペシャルホリデー 17.3% / ▲6 ツモ 13.6% / △8 ピストンボーイ 9.1% / ★4 ヴィアトル 7.6% | 1着:11番／2着:5番／3着:8番 | 単勝 | 10000 | 0 | 9460 | -540 |
| 12-21 20:20 | NAR nar-20261221-32-11 | strong_logistic_c010_v2 | S1_equal_5types | ◎8 ピストンボーイ 14.3% / ○6 ツモ 13.9% / ▲11 フラクタル 13.3% / △3 ゴイゴイスー 12.6% / ★4 ヴィアトル 9.1% | 1着:11番／2着:5番／3着:8番 | 複勝／ワイド | 10000 | 0 | 11250 | 1250 |
| 12-21 20:20 | NAR nar-20261221-32-11 | strong_logistic_c010_v2 | S2_core_low_variance | ◎8 ピストンボーイ 14.3% / ○6 ツモ 13.9% / ▲11 フラクタル 13.3% / △3 ゴイゴイスー 12.6% / ★4 ヴィアトル 9.1% | 1着:11番／2着:5番／3着:8番 | 複勝／ワイド | 10000 | 0 | 14850 | 4850 |
| 12-21 20:20 | NAR nar-20261221-32-11 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎8 ピストンボーイ 14.3% / ○6 ツモ 13.9% / ▲11 フラクタル 13.3% / △3 ゴイゴイスー 12.6% / ★4 ヴィアトル 9.1% | 1着:11番／2着:5番／3着:8番 | ワイド | 10000 | 0 | 7800 | -2200 |
| 12-21 20:20 | NAR nar-20261221-32-11 | strong_logistic_c010_v2 | S4_trio_leverage | ◎8 ピストンボーイ 14.3% / ○6 ツモ 13.9% / ▲11 フラクタル 13.3% / △3 ゴイゴイスー 12.6% / ★4 ヴィアトル 9.1% | 1着:11番／2着:5番／3着:8番 | 複勝／ワイド | 10000 | 0 | 11100 | 1100 |
| 12-21 20:20 | NAR nar-20261221-32-11 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎8 ピストンボーイ 14.3% / ○6 ツモ 13.9% / ▲11 フラクタル 13.3% / △3 ゴイゴイスー 12.6% / ★4 ヴィアトル 9.1% | 1着:11番／2着:5番／3着:8番 | 複勝／ワイド | 10000 | 0 | 16650 | 6650 |
| 12-21 20:20 | NAR nar-20261221-32-11 | strong_logistic_c010_v2 | S6_equalized_win | ◎8 ピストンボーイ 14.3% / ○6 ツモ 13.9% / ▲11 フラクタル 13.3% / △3 ゴイゴイスー 12.6% / ★4 ヴィアトル 9.1% | 1着:11番／2着:5番／3着:8番 | 単勝 | 10000 | 0 | 13420 | 3420 |
| 12-21 20:05 | NAR nar-20261221-24-11 | race_relative_calibrated_v4 | S1_equal_5types | ◎6 ブラッドムーン 46.6% / ○7 マイネルスラーヴァ 22.2% / ▲8 メイショウハンゾウ 10.1% / △1 ミラクルカイザー 7.5% / ★3 マンデーロウリュウ 6.9% | 1着:6番／2着:8番／3着:7番 | 単勝／複勝／馬連／ワイド | 10000 | 0 | 13150 | 3150 |
| 12-21 20:05 | NAR nar-20261221-24-11 | race_relative_calibrated_v4 | S2_core_low_variance | ◎6 ブラッドムーン 46.6% / ○7 マイネルスラーヴァ 22.2% / ▲8 メイショウハンゾウ 10.1% / △1 ミラクルカイザー 7.5% / ★3 マンデーロウリュウ 6.9% | 1着:6番／2着:8番／3着:7番 | 複勝／単勝／ワイド | 10000 | 0 | 12700 | 2700 |
| 12-21 20:05 | NAR nar-20261221-24-11 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎6 ブラッドムーン 46.6% / ○7 マイネルスラーヴァ 22.2% / ▲8 メイショウハンゾウ 10.1% / △1 ミラクルカイザー 7.5% / ★3 マンデーロウリュウ 6.9% | 1着:6番／2着:8番／3着:7番 | 馬連／ワイド | 10000 | 0 | 11360 | 1360 |
| 12-21 20:05 | NAR nar-20261221-24-11 | race_relative_calibrated_v4 | S4_trio_leverage | ◎6 ブラッドムーン 46.6% / ○7 マイネルスラーヴァ 22.2% / ▲8 メイショウハンゾウ 10.1% / △1 ミラクルカイザー 7.5% / ★3 マンデーロウリュウ 6.9% | 1着:6番／2着:8番／3着:7番 | 単勝／複勝／ワイド | 10000 | 0 | 13200 | 3200 |
| 12-21 20:05 | NAR nar-20261221-24-11 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎6 ブラッドムーン 46.6% / ○7 マイネルスラーヴァ 22.2% / ▲8 メイショウハンゾウ 10.1% / △1 ミラクルカイザー 7.5% / ★3 マンデーロウリュウ 6.9% | 1着:6番／2着:8番／3着:7番 | 単勝／馬連／複勝 | 10000 | 0 | 10950 | 950 |
| 12-21 20:05 | NAR nar-20261221-24-11 | race_relative_calibrated_v4 | S6_equalized_win | ◎6 ブラッドムーン 46.6% / ○7 マイネルスラーヴァ 22.2% / ▲8 メイショウハンゾウ 10.1% / △1 ミラクルカイザー 7.5% / ★3 マンデーロウリュウ 6.9% | 1着:6番／2着:8番／3着:7番 | 単勝 | 10000 | 0 | 8840 | -1160 |
| 12-21 20:05 | NAR nar-20261221-24-11 | strong_logistic_c010_v2 | S1_equal_5types | ◎6 ブラッドムーン 30.7% / ○8 メイショウハンゾウ 19.3% / ▲7 マイネルスラーヴァ 16.2% / △3 マンデーロウリュウ 9.7% / ★1 ミラクルカイザー 9.4% | 1着:6番／2着:8番／3着:7番 | 単勝／複勝／馬連／ワイド | 10000 | 0 | 13150 | 3150 |
| 12-21 20:05 | NAR nar-20261221-24-11 | strong_logistic_c010_v2 | S2_core_low_variance | ◎6 ブラッドムーン 30.7% / ○8 メイショウハンゾウ 19.3% / ▲7 マイネルスラーヴァ 16.2% / △3 マンデーロウリュウ 9.7% / ★1 ミラクルカイザー 9.4% | 1着:6番／2着:8番／3着:7番 | 複勝／単勝／ワイド | 10000 | 0 | 12700 | 2700 |
| 12-21 20:05 | NAR nar-20261221-24-11 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎6 ブラッドムーン 30.7% / ○8 メイショウハンゾウ 19.3% / ▲7 マイネルスラーヴァ 16.2% / △3 マンデーロウリュウ 9.7% / ★1 ミラクルカイザー 9.4% | 1着:6番／2着:8番／3着:7番 | 馬連／ワイド | 10000 | 0 | 14320 | 4320 |
| 12-21 20:05 | NAR nar-20261221-24-11 | strong_logistic_c010_v2 | S4_trio_leverage | ◎6 ブラッドムーン 30.7% / ○8 メイショウハンゾウ 19.3% / ▲7 マイネルスラーヴァ 16.2% / △3 マンデーロウリュウ 9.7% / ★1 ミラクルカイザー 9.4% | 1着:6番／2着:8番／3着:7番 | 単勝／複勝／ワイド | 10000 | 0 | 13600 | 3600 |
| 12-21 20:05 | NAR nar-20261221-24-11 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎6 ブラッドムーン 30.7% / ○8 メイショウハンゾウ 19.3% / ▲7 マイネルスラーヴァ 16.2% / △3 マンデーロウリュウ 9.7% / ★1 ミラクルカイザー 9.4% | 1着:6番／2着:8番／3着:7番 | ワイド／馬連 | 10000 | 0 | 14320 | 4320 |
| 12-21 20:05 | NAR nar-20261221-24-11 | strong_logistic_c010_v2 | S6_equalized_win | ◎6 ブラッドムーン 30.7% / ○8 メイショウハンゾウ 19.3% / ▲7 マイネルスラーヴァ 16.2% / △3 マンデーロウリュウ 9.7% / ★1 ミラクルカイザー 9.4% | 1着:6番／2着:8番／3着:7番 | 単勝 | 10000 | 0 | 8840 | -1160 |
| 12-21 19:45 | NAR nar-20261221-32-10 | race_relative_calibrated_v4 | S1_equal_5types | ◎2 ヴィジュイイジャン 42.1% / ○1 ブライトエンジェル 15.2% / ▲9 スマイルブロッケン 12.7% / △6 レミギノテソーロ 11.9% / ★10 フィナルフェリス 7.6% | 1着:9番／2着:1番／3着:2番 | 複勝／ワイド | 10000 | 0 | 8250 | -1750 |
| 12-21 19:45 | NAR nar-20261221-32-10 | race_relative_calibrated_v4 | S2_core_low_variance | ◎2 ヴィジュイイジャン 42.1% / ○1 ブライトエンジェル 15.2% / ▲9 スマイルブロッケン 12.7% / △6 レミギノテソーロ 11.9% / ★10 フィナルフェリス 7.6% | 1着:9番／2着:1番／3着:2番 | 複勝／ワイド | 10000 | 0 | 10250 | 250 |
| 12-21 19:45 | NAR nar-20261221-32-10 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎2 ヴィジュイイジャン 42.1% / ○1 ブライトエンジェル 15.2% / ▲9 スマイルブロッケン 12.7% / △6 レミギノテソーロ 11.9% / ★10 フィナルフェリス 7.6% | 1着:9番／2着:1番／3着:2番 | ワイド | 10000 | 0 | 7370 | -2630 |
| 12-21 19:45 | NAR nar-20261221-32-10 | race_relative_calibrated_v4 | S4_trio_leverage | ◎2 ヴィジュイイジャン 42.1% / ○1 ブライトエンジェル 15.2% / ▲9 スマイルブロッケン 12.7% / △6 レミギノテソーロ 11.9% / ★10 フィナルフェリス 7.6% | 1着:9番／2着:1番／3着:2番 | 複勝／ワイド | 10000 | 0 | 11100 | 1100 |
| 12-21 19:45 | NAR nar-20261221-32-10 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎2 ヴィジュイイジャン 42.1% / ○1 ブライトエンジェル 15.2% / ▲9 スマイルブロッケン 12.7% / △6 レミギノテソーロ 11.9% / ★10 フィナルフェリス 7.6% | 1着:9番／2着:1番／3着:2番 | 複勝 | 10000 | 0 | 2000 | -8000 |
| 12-21 19:45 | NAR nar-20261221-32-10 | race_relative_calibrated_v4 | S6_equalized_win | ◎2 ヴィジュイイジャン 42.1% / ○1 ブライトエンジェル 15.2% / ▲9 スマイルブロッケン 12.7% / △6 レミギノテソーロ 11.9% / ★10 フィナルフェリス 7.6% | 1着:9番／2着:1番／3着:2番 | 単勝 | 10000 | 0 | 6720 | -3280 |
| 12-21 19:45 | NAR nar-20261221-32-10 | strong_logistic_c010_v2 | S1_equal_5types | ◎2 ヴィジュイイジャン 29.3% / ○8 シズリ 9.2% / ▲10 フィナルフェリス 8.5% / △4 ドンアポロン 8.5% / ★9 スマイルブロッケン 8.3% | 1着:9番／2着:1番／3着:2番 | 複勝 | 10000 | 0 | 3000 | -7000 |
| 12-21 19:45 | NAR nar-20261221-32-10 | strong_logistic_c010_v2 | S2_core_low_variance | ◎2 ヴィジュイイジャン 29.3% / ○8 シズリ 9.2% / ▲10 フィナルフェリス 8.5% / △4 ドンアポロン 8.5% / ★9 スマイルブロッケン 8.3% | 1着:9番／2着:1番／3着:2番 | 複勝 | 10000 | 0 | 5000 | -5000 |
| 12-21 19:45 | NAR nar-20261221-32-10 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎2 ヴィジュイイジャン 29.3% / ○8 シズリ 9.2% / ▲10 フィナルフェリス 8.5% / △4 ドンアポロン 8.5% / ★9 スマイルブロッケン 8.3% | 1着:9番／2着:1番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-21 19:45 | NAR nar-20261221-32-10 | strong_logistic_c010_v2 | S4_trio_leverage | ◎2 ヴィジュイイジャン 29.3% / ○8 シズリ 9.2% / ▲10 フィナルフェリス 8.5% / △4 ドンアポロン 8.5% / ★9 スマイルブロッケン 8.3% | 1着:9番／2着:1番／3着:2番 | 複勝 | 10000 | 0 | 4000 | -6000 |
| 12-21 19:45 | NAR nar-20261221-32-10 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎2 ヴィジュイイジャン 29.3% / ○8 シズリ 9.2% / ▲10 フィナルフェリス 8.5% / △4 ドンアポロン 8.5% / ★9 スマイルブロッケン 8.3% | 1着:9番／2着:1番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-21 19:45 | NAR nar-20261221-32-10 | strong_logistic_c010_v2 | S6_equalized_win | ◎2 ヴィジュイイジャン 29.3% / ○8 シズリ 9.2% / ▲10 フィナルフェリス 8.5% / △4 ドンアポロン 8.5% / ★9 スマイルブロッケン 8.3% | 1着:9番／2着:1番／3着:2番 | 単勝 | 10000 | 0 | 15360 | 5360 |
| 12-21 19:30 | NAR nar-20261221-24-10 | race_relative_calibrated_v4 | S1_equal_5types | ◎5 タマモサイジョ 44.9% / ○3 カシマスウィープ 22.0% / ▲7 ユアグローリー 7.6% / △1 サヤヒメ 7.2% / ★8 タイクーンバゴ 6.9% | 1着:5番／2着:3番／3着:6番 | 単勝／複勝／馬連／ワイド | 10000 | 0 | 8440 | -1560 |
| 12-21 19:30 | NAR nar-20261221-24-10 | race_relative_calibrated_v4 | S2_core_low_variance | ◎5 タマモサイジョ 44.9% / ○3 カシマスウィープ 22.0% / ▲7 ユアグローリー 7.6% / △1 サヤヒメ 7.2% / ★8 タイクーンバゴ 6.9% | 1着:5番／2着:3番／3着:6番 | 複勝／単勝／ワイド | 10000 | 0 | 8900 | -1100 |
| 12-21 19:30 | NAR nar-20261221-24-10 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎5 タマモサイジョ 44.9% / ○3 カシマスウィープ 22.0% / ▲7 ユアグローリー 7.6% / △1 サヤヒメ 7.2% / ★8 タイクーンバゴ 6.9% | 1着:5番／2着:3番／3着:6番 | 馬連／ワイド | 10000 | 0 | 8700 | -1300 |
| 12-21 19:30 | NAR nar-20261221-24-10 | race_relative_calibrated_v4 | S4_trio_leverage | ◎5 タマモサイジョ 44.9% / ○3 カシマスウィープ 22.0% / ▲7 ユアグローリー 7.6% / △1 サヤヒメ 7.2% / ★8 タイクーンバゴ 6.9% | 1着:5番／2着:3番／3着:6番 | 単勝／複勝／ワイド | 10000 | 0 | 9400 | -600 |
| 12-21 19:30 | NAR nar-20261221-24-10 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎5 タマモサイジョ 44.9% / ○3 カシマスウィープ 22.0% / ▲7 ユアグローリー 7.6% / △1 サヤヒメ 7.2% / ★8 タイクーンバゴ 6.9% | 1着:5番／2着:3番／3着:6番 | 単勝／馬連／複勝 | 10000 | 0 | 11960 | 1960 |
| 12-21 19:30 | NAR nar-20261221-24-10 | race_relative_calibrated_v4 | S6_equalized_win | ◎5 タマモサイジョ 44.9% / ○3 カシマスウィープ 22.0% / ▲7 ユアグローリー 7.6% / △1 サヤヒメ 7.2% / ★8 タイクーンバゴ 6.9% | 1着:5番／2着:3番／3着:6番 | 単勝 | 10000 | 0 | 7440 | -2560 |
| 12-21 19:30 | NAR nar-20261221-24-10 | strong_logistic_c010_v2 | S1_equal_5types | ◎5 タマモサイジョ 28.4% / ○3 カシマスウィープ 18.2% / ▲1 サヤヒメ 13.4% / △7 ユアグローリー 13.1% / ★8 タイクーンバゴ 11.4% | 1着:5番／2着:3番／3着:6番 | 単勝／複勝／馬連／ワイド | 10000 | 0 | 8440 | -1560 |
| 12-21 19:30 | NAR nar-20261221-24-10 | strong_logistic_c010_v2 | S2_core_low_variance | ◎5 タマモサイジョ 28.4% / ○3 カシマスウィープ 18.2% / ▲1 サヤヒメ 13.4% / △7 ユアグローリー 13.1% / ★8 タイクーンバゴ 11.4% | 1着:5番／2着:3番／3着:6番 | 複勝／単勝／ワイド | 10000 | 0 | 8900 | -1100 |
| 12-21 19:30 | NAR nar-20261221-24-10 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎5 タマモサイジョ 28.4% / ○3 カシマスウィープ 18.2% / ▲1 サヤヒメ 13.4% / △7 ユアグローリー 13.1% / ★8 タイクーンバゴ 11.4% | 1着:5番／2着:3番／3着:6番 | 馬連／ワイド | 10000 | 0 | 5920 | -4080 |
| 12-21 19:30 | NAR nar-20261221-24-10 | strong_logistic_c010_v2 | S4_trio_leverage | ◎5 タマモサイジョ 28.4% / ○3 カシマスウィープ 18.2% / ▲1 サヤヒメ 13.4% / △7 ユアグローリー 13.1% / ★8 タイクーンバゴ 11.4% | 1着:5番／2着:3番／3着:6番 | 単勝／複勝／ワイド | 10000 | 0 | 9400 | -600 |
| 12-21 19:30 | NAR nar-20261221-24-10 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎5 タマモサイジョ 28.4% / ○3 カシマスウィープ 18.2% / ▲1 サヤヒメ 13.4% / △7 ユアグローリー 13.1% / ★8 タイクーンバゴ 11.4% | 1着:5番／2着:3番／3着:6番 | ワイド／馬連 | 10000 | 0 | 6260 | -3740 |
| 12-21 19:30 | NAR nar-20261221-24-10 | strong_logistic_c010_v2 | S6_equalized_win | ◎5 タマモサイジョ 28.4% / ○3 カシマスウィープ 18.2% / ▲1 サヤヒメ 13.4% / △7 ユアグローリー 13.1% / ★8 タイクーンバゴ 11.4% | 1着:5番／2着:3番／3着:6番 | 単勝 | 10000 | 0 | 7440 | -2560 |
| 12-21 19:15 | NAR nar-20261221-32-09 | race_relative_calibrated_v4 | S1_equal_5types | ◎8 クロームボーイ 61.8% / ○4 ダノンクラウディア 11.9% / ▲9 イソダ 6.1% / △6 ルクスソレイユ 4.7% / ★11 レンジシ 4.5% | 1着:9番／2着:4番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-21 19:15 | NAR nar-20261221-32-09 | race_relative_calibrated_v4 | S2_core_low_variance | ◎8 クロームボーイ 61.8% / ○4 ダノンクラウディア 11.9% / ▲9 イソダ 6.1% / △6 ルクスソレイユ 4.7% / ★11 レンジシ 4.5% | 1着:9番／2着:4番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-21 19:15 | NAR nar-20261221-32-09 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎8 クロームボーイ 61.8% / ○4 ダノンクラウディア 11.9% / ▲9 イソダ 6.1% / △6 ルクスソレイユ 4.7% / ★11 レンジシ 4.5% | 1着:9番／2着:4番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-21 19:15 | NAR nar-20261221-32-09 | race_relative_calibrated_v4 | S4_trio_leverage | ◎8 クロームボーイ 61.8% / ○4 ダノンクラウディア 11.9% / ▲9 イソダ 6.1% / △6 ルクスソレイユ 4.7% / ★11 レンジシ 4.5% | 1着:9番／2着:4番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-21 19:15 | NAR nar-20261221-32-09 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎8 クロームボーイ 61.8% / ○4 ダノンクラウディア 11.9% / ▲9 イソダ 6.1% / △6 ルクスソレイユ 4.7% / ★11 レンジシ 4.5% | 1着:9番／2着:4番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-21 19:15 | NAR nar-20261221-32-09 | race_relative_calibrated_v4 | S6_equalized_win | ◎8 クロームボーイ 61.8% / ○4 ダノンクラウディア 11.9% / ▲9 イソダ 6.1% / △6 ルクスソレイユ 4.7% / ★11 レンジシ 4.5% | 1着:9番／2着:4番／3着:5番 | 単勝 | 10000 | 0 | 5040 | -4960 |
| 12-21 19:15 | NAR nar-20261221-32-09 | strong_logistic_c010_v2 | S1_equal_5types | ◎8 クロームボーイ 24.1% / ○4 ダノンクラウディア 14.3% / ▲9 イソダ 11.7% / △6 ルクスソレイユ 10.8% / ★11 レンジシ 8.1% | 1着:9番／2着:4番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-21 19:15 | NAR nar-20261221-32-09 | strong_logistic_c010_v2 | S2_core_low_variance | ◎8 クロームボーイ 24.1% / ○4 ダノンクラウディア 14.3% / ▲9 イソダ 11.7% / △6 ルクスソレイユ 10.8% / ★11 レンジシ 8.1% | 1着:9番／2着:4番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-21 19:15 | NAR nar-20261221-32-09 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎8 クロームボーイ 24.1% / ○4 ダノンクラウディア 14.3% / ▲9 イソダ 11.7% / △6 ルクスソレイユ 10.8% / ★11 レンジシ 8.1% | 1着:9番／2着:4番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-21 19:15 | NAR nar-20261221-32-09 | strong_logistic_c010_v2 | S4_trio_leverage | ◎8 クロームボーイ 24.1% / ○4 ダノンクラウディア 14.3% / ▲9 イソダ 11.7% / △6 ルクスソレイユ 10.8% / ★11 レンジシ 8.1% | 1着:9番／2着:4番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-21 19:15 | NAR nar-20261221-32-09 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎8 クロームボーイ 24.1% / ○4 ダノンクラウディア 14.3% / ▲9 イソダ 11.7% / △6 ルクスソレイユ 10.8% / ★11 レンジシ 8.1% | 1着:9番／2着:4番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-21 19:15 | NAR nar-20261221-32-09 | strong_logistic_c010_v2 | S6_equalized_win | ◎8 クロームボーイ 24.1% / ○4 ダノンクラウディア 14.3% / ▲9 イソダ 11.7% / △6 ルクスソレイユ 10.8% / ★11 レンジシ 8.1% | 1着:9番／2着:4番／3着:5番 | 単勝 | 10000 | 0 | 5040 | -4960 |
| 12-21 19:00 | NAR nar-20261221-24-09 | race_relative_calibrated_v4 | S1_equal_5types | ◎7 ニホンピロデルマー 58.7% / ○10 ゴールドアベニュー 10.5% / ▲1 カタカムナ 10.3% / △6 アルティシエル 4.1% / ★9 シュタットパーク 2.9% | 1着:2番／2着:5番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-21 19:00 | NAR nar-20261221-24-09 | race_relative_calibrated_v4 | S2_core_low_variance | ◎7 ニホンピロデルマー 58.7% / ○10 ゴールドアベニュー 10.5% / ▲1 カタカムナ 10.3% / △6 アルティシエル 4.1% / ★9 シュタットパーク 2.9% | 1着:2番／2着:5番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-21 19:00 | NAR nar-20261221-24-09 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎7 ニホンピロデルマー 58.7% / ○10 ゴールドアベニュー 10.5% / ▲1 カタカムナ 10.3% / △6 アルティシエル 4.1% / ★9 シュタットパーク 2.9% | 1着:2番／2着:5番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-21 19:00 | NAR nar-20261221-24-09 | race_relative_calibrated_v4 | S4_trio_leverage | ◎7 ニホンピロデルマー 58.7% / ○10 ゴールドアベニュー 10.5% / ▲1 カタカムナ 10.3% / △6 アルティシエル 4.1% / ★9 シュタットパーク 2.9% | 1着:2番／2着:5番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-21 19:00 | NAR nar-20261221-24-09 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎7 ニホンピロデルマー 58.7% / ○10 ゴールドアベニュー 10.5% / ▲1 カタカムナ 10.3% / △6 アルティシエル 4.1% / ★9 シュタットパーク 2.9% | 1着:2番／2着:5番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-21 19:00 | NAR nar-20261221-24-09 | race_relative_calibrated_v4 | S6_equalized_win | ◎7 ニホンピロデルマー 58.7% / ○10 ゴールドアベニュー 10.5% / ▲1 カタカムナ 10.3% / △6 アルティシエル 4.1% / ★9 シュタットパーク 2.9% | 1着:2番／2着:5番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-21 19:00 | NAR nar-20261221-24-09 | strong_logistic_c010_v2 | S1_equal_5types | ◎7 ニホンピロデルマー 40.5% / ○10 ゴールドアベニュー 10.2% / ▲6 アルティシエル 9.1% / △9 シュタットパーク 8.0% / ★1 カタカムナ 7.7% | 1着:2番／2着:5番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-21 19:00 | NAR nar-20261221-24-09 | strong_logistic_c010_v2 | S2_core_low_variance | ◎7 ニホンピロデルマー 40.5% / ○10 ゴールドアベニュー 10.2% / ▲6 アルティシエル 9.1% / △9 シュタットパーク 8.0% / ★1 カタカムナ 7.7% | 1着:2番／2着:5番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-21 19:00 | NAR nar-20261221-24-09 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎7 ニホンピロデルマー 40.5% / ○10 ゴールドアベニュー 10.2% / ▲6 アルティシエル 9.1% / △9 シュタットパーク 8.0% / ★1 カタカムナ 7.7% | 1着:2番／2着:5番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-21 19:00 | NAR nar-20261221-24-09 | strong_logistic_c010_v2 | S4_trio_leverage | ◎7 ニホンピロデルマー 40.5% / ○10 ゴールドアベニュー 10.2% / ▲6 アルティシエル 9.1% / △9 シュタットパーク 8.0% / ★1 カタカムナ 7.7% | 1着:2番／2着:5番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-21 19:00 | NAR nar-20261221-24-09 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎7 ニホンピロデルマー 40.5% / ○10 ゴールドアベニュー 10.2% / ▲6 アルティシエル 9.1% / △9 シュタットパーク 8.0% / ★1 カタカムナ 7.7% | 1着:2番／2着:5番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-21 19:00 | NAR nar-20261221-24-09 | strong_logistic_c010_v2 | S6_equalized_win | ◎7 ニホンピロデルマー 40.5% / ○10 ゴールドアベニュー 10.2% / ▲6 アルティシエル 9.1% / △9 シュタットパーク 8.0% / ★1 カタカムナ 7.7% | 1着:2番／2着:5番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-21 18:45 | NAR nar-20261221-32-08 | race_relative_calibrated_v4 | S1_equal_5types | ◎6 バンドネオン 47.3% / ○4 ルシアージュ 38.0% / ▲9 エボニードール 5.7% / △7 シャイニーメイン 1.9% / ★2 カシノフレックス 1.9% | 1着:4番／2着:2番／3着:6番 | 複勝／ワイド | 10000 | 0 | 7050 | -2950 |
| 12-21 18:45 | NAR nar-20261221-32-08 | race_relative_calibrated_v4 | S2_core_low_variance | ◎6 バンドネオン 47.3% / ○4 ルシアージュ 38.0% / ▲9 エボニードール 5.7% / △7 シャイニーメイン 1.9% / ★2 カシノフレックス 1.9% | 1着:4番／2着:2番／3着:6番 | 複勝／ワイド | 10000 | 0 | 9850 | -150 |
| 12-21 18:45 | NAR nar-20261221-32-08 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎6 バンドネオン 47.3% / ○4 ルシアージュ 38.0% / ▲9 エボニードール 5.7% / △7 シャイニーメイン 1.9% / ★2 カシノフレックス 1.9% | 1着:4番／2着:2番／3着:6番 | ワイド | 10000 | 0 | 7220 | -2780 |
| 12-21 18:45 | NAR nar-20261221-32-08 | race_relative_calibrated_v4 | S4_trio_leverage | ◎6 バンドネオン 47.3% / ○4 ルシアージュ 38.0% / ▲9 エボニードール 5.7% / △7 シャイニーメイン 1.9% / ★2 カシノフレックス 1.9% | 1着:4番／2着:2番／3着:6番 | 複勝／ワイド | 10000 | 0 | 11300 | 1300 |
| 12-21 18:45 | NAR nar-20261221-32-08 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎6 バンドネオン 47.3% / ○4 ルシアージュ 38.0% / ▲9 エボニードール 5.7% / △7 シャイニーメイン 1.9% / ★2 カシノフレックス 1.9% | 1着:4番／2着:2番／3着:6番 | ワイド | 10000 | 0 | 7220 | -2780 |
| 12-21 18:45 | NAR nar-20261221-32-08 | race_relative_calibrated_v4 | S6_equalized_win | ◎6 バンドネオン 47.3% / ○4 ルシアージュ 38.0% / ▲9 エボニードール 5.7% / △7 シャイニーメイン 1.9% / ★2 カシノフレックス 1.9% | 1着:4番／2着:2番／3着:6番 | 単勝 | 10000 | 0 | 8960 | -1040 |
| 12-21 18:45 | NAR nar-20261221-32-08 | strong_logistic_c010_v2 | S1_equal_5types | ◎6 バンドネオン 34.9% / ○4 ルシアージュ 20.6% / ▲9 エボニードール 10.4% / △2 カシノフレックス 7.3% / ★8 マーシャン 6.8% | 1着:4番／2着:2番／3着:6番 | 複勝／ワイド | 10000 | 0 | 7050 | -2950 |
| 12-21 18:45 | NAR nar-20261221-32-08 | strong_logistic_c010_v2 | S2_core_low_variance | ◎6 バンドネオン 34.9% / ○4 ルシアージュ 20.6% / ▲9 エボニードール 10.4% / △2 カシノフレックス 7.3% / ★8 マーシャン 6.8% | 1着:4番／2着:2番／3着:6番 | 複勝／ワイド | 10000 | 0 | 9850 | -150 |
| 12-21 18:45 | NAR nar-20261221-32-08 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎6 バンドネオン 34.9% / ○4 ルシアージュ 20.6% / ▲9 エボニードール 10.4% / △2 カシノフレックス 7.3% / ★8 マーシャン 6.8% | 1着:4番／2着:2番／3着:6番 | ワイド | 10000 | 0 | 8820 | -1180 |
| 12-21 18:45 | NAR nar-20261221-32-08 | strong_logistic_c010_v2 | S4_trio_leverage | ◎6 バンドネオン 34.9% / ○4 ルシアージュ 20.6% / ▲9 エボニードール 10.4% / △2 カシノフレックス 7.3% / ★8 マーシャン 6.8% | 1着:4番／2着:2番／3着:6番 | 複勝／ワイド | 10000 | 0 | 11300 | 1300 |
| 12-21 18:45 | NAR nar-20261221-32-08 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎6 バンドネオン 34.9% / ○4 ルシアージュ 20.6% / ▲9 エボニードール 10.4% / △2 カシノフレックス 7.3% / ★8 マーシャン 6.8% | 1着:4番／2着:2番／3着:6番 | ワイド | 10000 | 0 | 8820 | -1180 |
| 12-21 18:45 | NAR nar-20261221-32-08 | strong_logistic_c010_v2 | S6_equalized_win | ◎6 バンドネオン 34.9% / ○4 ルシアージュ 20.6% / ▲9 エボニードール 10.4% / △2 カシノフレックス 7.3% / ★8 マーシャン 6.8% | 1着:4番／2着:2番／3着:6番 | 単勝 | 10000 | 0 | 9100 | -900 |
| 12-21 18:30 | NAR nar-20261221-24-08 | race_relative_calibrated_v4 | S1_equal_5types | ◎11 ニシキエバー 40.8% / ○7 セイヒンクイーン 20.9% / ▲10 コハクロン 9.3% / △2 コスモゼーリエ 7.4% / ★1 オーキッドワン 4.6% | 1着:10番／2着:4番／3着:11番 | 複勝／ワイド | 10000 | 0 | 6900 | -3100 |
| 12-21 18:30 | NAR nar-20261221-24-08 | race_relative_calibrated_v4 | S2_core_low_variance | ◎11 ニシキエバー 40.8% / ○7 セイヒンクイーン 20.9% / ▲10 コハクロン 9.3% / △2 コスモゼーリエ 7.4% / ★1 オーキッドワン 4.6% | 1着:10番／2着:4番／3着:11番 | 複勝／ワイド | 10000 | 0 | 9300 | -700 |
| 12-21 18:30 | NAR nar-20261221-24-08 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎11 ニシキエバー 40.8% / ○7 セイヒンクイーン 20.9% / ▲10 コハクロン 9.3% / △2 コスモゼーリエ 7.4% / ★1 オーキッドワン 4.6% | 1着:10番／2着:4番／3着:11番 | ワイド | 10000 | 0 | 3520 | -6480 |
| 12-21 18:30 | NAR nar-20261221-24-08 | race_relative_calibrated_v4 | S4_trio_leverage | ◎11 ニシキエバー 40.8% / ○7 セイヒンクイーン 20.9% / ▲10 コハクロン 9.3% / △2 コスモゼーリエ 7.4% / ★1 オーキッドワン 4.6% | 1着:10番／2着:4番／3着:11番 | 複勝／ワイド | 10000 | 0 | 7000 | -3000 |
| 12-21 18:30 | NAR nar-20261221-24-08 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎11 ニシキエバー 40.8% / ○7 セイヒンクイーン 20.9% / ▲10 コハクロン 9.3% / △2 コスモゼーリエ 7.4% / ★1 オーキッドワン 4.6% | 1着:10番／2着:4番／3着:11番 | 複勝 | 10000 | 0 | 2400 | -7600 |
| 12-21 18:30 | NAR nar-20261221-24-08 | race_relative_calibrated_v4 | S6_equalized_win | ◎11 ニシキエバー 40.8% / ○7 セイヒンクイーン 20.9% / ▲10 コハクロン 9.3% / △2 コスモゼーリエ 7.4% / ★1 オーキッドワン 4.6% | 1着:10番／2着:4番／3着:11番 | 単勝 | 10000 | 0 | 10320 | 320 |
| 12-21 18:30 | NAR nar-20261221-24-08 | strong_logistic_c010_v2 | S1_equal_5types | ◎11 ニシキエバー 25.9% / ○7 セイヒンクイーン 13.3% / ▲10 コハクロン 11.2% / △2 コスモゼーリエ 11.0% / ★5 オーシャンクロノス 7.4% | 1着:10番／2着:4番／3着:11番 | 複勝／ワイド | 10000 | 0 | 6900 | -3100 |
| 12-21 18:30 | NAR nar-20261221-24-08 | strong_logistic_c010_v2 | S2_core_low_variance | ◎11 ニシキエバー 25.9% / ○7 セイヒンクイーン 13.3% / ▲10 コハクロン 11.2% / △2 コスモゼーリエ 11.0% / ★5 オーシャンクロノス 7.4% | 1着:10番／2着:4番／3着:11番 | 複勝／ワイド | 10000 | 0 | 9300 | -700 |
| 12-21 18:30 | NAR nar-20261221-24-08 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎11 ニシキエバー 25.9% / ○7 セイヒンクイーン 13.3% / ▲10 コハクロン 11.2% / △2 コスモゼーリエ 11.0% / ★5 オーシャンクロノス 7.4% | 1着:10番／2着:4番／3着:11番 | ワイド | 10000 | 0 | 4180 | -5820 |
| 12-21 18:30 | NAR nar-20261221-24-08 | strong_logistic_c010_v2 | S4_trio_leverage | ◎11 ニシキエバー 25.9% / ○7 セイヒンクイーン 13.3% / ▲10 コハクロン 11.2% / △2 コスモゼーリエ 11.0% / ★5 オーシャンクロノス 7.4% | 1着:10番／2着:4番／3着:11番 | 複勝／ワイド | 10000 | 0 | 7000 | -3000 |
| 12-21 18:30 | NAR nar-20261221-24-08 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎11 ニシキエバー 25.9% / ○7 セイヒンクイーン 13.3% / ▲10 コハクロン 11.2% / △2 コスモゼーリエ 11.0% / ★5 オーシャンクロノス 7.4% | 1着:10番／2着:4番／3着:11番 | ワイド | 10000 | 0 | 8140 | -1860 |
| 12-21 18:30 | NAR nar-20261221-24-08 | strong_logistic_c010_v2 | S6_equalized_win | ◎11 ニシキエバー 25.9% / ○7 セイヒンクイーン 13.3% / ▲10 コハクロン 11.2% / △2 コスモゼーリエ 11.0% / ★5 オーシャンクロノス 7.4% | 1着:10番／2着:4番／3着:11番 | 単勝 | 10000 | 0 | 10750 | 750 |
| 12-21 18:20 | NAR nar-20261221-18-12 | race_relative_calibrated_v4 | S1_equal_5types | ◎9 ユウオウマイシン 27.9% / ○6 ムルーデ 20.6% / ▲11 オオタニズスマイル 13.7% / △3 ソレイケドンチャン 7.8% / ★7 ピリナマアナ 6.7% | 1着:7番／2着:11番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-21 18:20 | NAR nar-20261221-18-12 | race_relative_calibrated_v4 | S2_core_low_variance | ◎9 ユウオウマイシン 27.9% / ○6 ムルーデ 20.6% / ▲11 オオタニズスマイル 13.7% / △3 ソレイケドンチャン 7.8% / ★7 ピリナマアナ 6.7% | 1着:7番／2着:11番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-21 18:20 | NAR nar-20261221-18-12 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎9 ユウオウマイシン 27.9% / ○6 ムルーデ 20.6% / ▲11 オオタニズスマイル 13.7% / △3 ソレイケドンチャン 7.8% / ★7 ピリナマアナ 6.7% | 1着:7番／2着:11番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-21 18:20 | NAR nar-20261221-18-12 | race_relative_calibrated_v4 | S4_trio_leverage | ◎9 ユウオウマイシン 27.9% / ○6 ムルーデ 20.6% / ▲11 オオタニズスマイル 13.7% / △3 ソレイケドンチャン 7.8% / ★7 ピリナマアナ 6.7% | 1着:7番／2着:11番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-21 18:20 | NAR nar-20261221-18-12 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎9 ユウオウマイシン 27.9% / ○6 ムルーデ 20.6% / ▲11 オオタニズスマイル 13.7% / △3 ソレイケドンチャン 7.8% / ★7 ピリナマアナ 6.7% | 1着:7番／2着:11番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-21 18:20 | NAR nar-20261221-18-12 | race_relative_calibrated_v4 | S6_equalized_win | ◎9 ユウオウマイシン 27.9% / ○6 ムルーデ 20.6% / ▲11 オオタニズスマイル 13.7% / △3 ソレイケドンチャン 7.8% / ★7 ピリナマアナ 6.7% | 1着:7番／2着:11番／3着:6番 | 単勝 | 10000 | 0 | 5040 | -4960 |
| 12-21 18:20 | NAR nar-20261221-18-12 | strong_logistic_c010_v2 | S1_equal_5types | ◎9 ユウオウマイシン 16.6% / ○3 ソレイケドンチャン 13.9% / ▲10 エムティピース 12.6% / △11 オオタニズスマイル 10.5% / ★6 ムルーデ 9.9% | 1着:7番／2着:11番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-21 18:20 | NAR nar-20261221-18-12 | strong_logistic_c010_v2 | S2_core_low_variance | ◎9 ユウオウマイシン 16.6% / ○3 ソレイケドンチャン 13.9% / ▲10 エムティピース 12.6% / △11 オオタニズスマイル 10.5% / ★6 ムルーデ 9.9% | 1着:7番／2着:11番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-21 18:20 | NAR nar-20261221-18-12 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎9 ユウオウマイシン 16.6% / ○3 ソレイケドンチャン 13.9% / ▲10 エムティピース 12.6% / △11 オオタニズスマイル 10.5% / ★6 ムルーデ 9.9% | 1着:7番／2着:11番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-21 18:20 | NAR nar-20261221-18-12 | strong_logistic_c010_v2 | S4_trio_leverage | ◎9 ユウオウマイシン 16.6% / ○3 ソレイケドンチャン 13.9% / ▲10 エムティピース 12.6% / △11 オオタニズスマイル 10.5% / ★6 ムルーデ 9.9% | 1着:7番／2着:11番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-21 18:20 | NAR nar-20261221-18-12 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎9 ユウオウマイシン 16.6% / ○3 ソレイケドンチャン 13.9% / ▲10 エムティピース 12.6% / △11 オオタニズスマイル 10.5% / ★6 ムルーデ 9.9% | 1着:7番／2着:11番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-21 18:20 | NAR nar-20261221-18-12 | strong_logistic_c010_v2 | S6_equalized_win | ◎9 ユウオウマイシン 16.6% / ○3 ソレイケドンチャン 13.9% / ▲10 エムティピース 12.6% / △11 オオタニズスマイル 10.5% / ★6 ムルーデ 9.9% | 1着:7番／2着:11番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-21 18:10 | NAR nar-20261221-32-07 | race_relative_calibrated_v4 | S1_equal_5types | ◎1 マイネルテオドロス 46.5% / ○7 ハクアイタワー 31.0% / ▲6 ジュエルプリンス 8.0% / △5 ウインクルキセキ 4.1% / ★9 ロトピリナ 2.7% | 1着:1番／2着:7番／3着:10番 | 単勝／複勝／馬連／ワイド | 10000 | 0 | 9250 | -750 |
| 12-21 18:10 | NAR nar-20261221-32-07 | race_relative_calibrated_v4 | S2_core_low_variance | ◎1 マイネルテオドロス 46.5% / ○7 ハクアイタワー 31.0% / ▲6 ジュエルプリンス 8.0% / △5 ウインクルキセキ 4.1% / ★9 ロトピリナ 2.7% | 1着:1番／2着:7番／3着:10番 | 複勝／単勝／ワイド | 10000 | 0 | 9500 | -500 |
| 12-21 18:10 | NAR nar-20261221-32-07 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎1 マイネルテオドロス 46.5% / ○7 ハクアイタワー 31.0% / ▲6 ジュエルプリンス 8.0% / △5 ウインクルキセキ 4.1% / ★9 ロトピリナ 2.7% | 1着:1番／2着:7番／3着:10番 | 馬連／ワイド | 10000 | 0 | 12400 | 2400 |
| 12-21 18:10 | NAR nar-20261221-32-07 | race_relative_calibrated_v4 | S4_trio_leverage | ◎1 マイネルテオドロス 46.5% / ○7 ハクアイタワー 31.0% / ▲6 ジュエルプリンス 8.0% / △5 ウインクルキセキ 4.1% / ★9 ロトピリナ 2.7% | 1着:1番／2着:7番／3着:10番 | 単勝／複勝／ワイド | 10000 | 0 | 10600 | 600 |
| 12-21 18:10 | NAR nar-20261221-32-07 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎1 マイネルテオドロス 46.5% / ○7 ハクアイタワー 31.0% / ▲6 ジュエルプリンス 8.0% / △5 ウインクルキセキ 4.1% / ★9 ロトピリナ 2.7% | 1着:1番／2着:7番／3着:10番 | ワイド／馬連 | 10000 | 0 | 12400 | 2400 |
| 12-21 18:10 | NAR nar-20261221-32-07 | race_relative_calibrated_v4 | S6_equalized_win | ◎1 マイネルテオドロス 46.5% / ○7 ハクアイタワー 31.0% / ▲6 ジュエルプリンス 8.0% / △5 ウインクルキセキ 4.1% / ★9 ロトピリナ 2.7% | 1着:1番／2着:7番／3着:10番 | 単勝 | 10000 | 0 | 9960 | -40 |
| 12-21 18:10 | NAR nar-20261221-32-07 | strong_logistic_c010_v2 | S1_equal_5types | ◎7 ハクアイタワー 33.5% / ○1 マイネルテオドロス 19.2% / ▲6 ジュエルプリンス 10.8% / △10 エイシンパルサー 7.8% / ★5 ウインクルキセキ 7.6% | 1着:1番／2着:7番／3着:10番 | 複勝／馬連／ワイド | 10000 | 0 | 7750 | -2250 |
| 12-21 18:10 | NAR nar-20261221-32-07 | strong_logistic_c010_v2 | S2_core_low_variance | ◎7 ハクアイタワー 33.5% / ○1 マイネルテオドロス 19.2% / ▲6 ジュエルプリンス 10.8% / △10 エイシンパルサー 7.8% / ★5 ウインクルキセキ 7.6% | 1着:1番／2着:7番／3着:10番 | 複勝／ワイド | 10000 | 0 | 8600 | -1400 |
| 12-21 18:10 | NAR nar-20261221-32-07 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎7 ハクアイタワー 33.5% / ○1 マイネルテオドロス 19.2% / ▲6 ジュエルプリンス 10.8% / △10 エイシンパルサー 7.8% / ★5 ウインクルキセキ 7.6% | 1着:1番／2着:7番／3着:10番 | 馬連／ワイド | 10000 | 0 | 17890 | 7890 |
| 12-21 18:10 | NAR nar-20261221-32-07 | strong_logistic_c010_v2 | S4_trio_leverage | ◎7 ハクアイタワー 33.5% / ○1 マイネルテオドロス 19.2% / ▲6 ジュエルプリンス 10.8% / △10 エイシンパルサー 7.8% / ★5 ウインクルキセキ 7.6% | 1着:1番／2着:7番／3着:10番 | 複勝／ワイド | 10000 | 0 | 9400 | -600 |
| 12-21 18:10 | NAR nar-20261221-32-07 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎7 ハクアイタワー 33.5% / ○1 マイネルテオドロス 19.2% / ▲6 ジュエルプリンス 10.8% / △10 エイシンパルサー 7.8% / ★5 ウインクルキセキ 7.6% | 1着:1番／2着:7番／3着:10番 | ワイド／馬連 | 10000 | 0 | 17890 | 7890 |
| 12-21 18:10 | NAR nar-20261221-32-07 | strong_logistic_c010_v2 | S6_equalized_win | ◎7 ハクアイタワー 33.5% / ○1 マイネルテオドロス 19.2% / ▲6 ジュエルプリンス 10.8% / △10 エイシンパルサー 7.8% / ★5 ウインクルキセキ 7.6% | 1着:1番／2着:7番／3着:10番 | 単勝 | 10000 | 0 | 10080 | 80 |
| 12-21 17:55 | NAR nar-20261221-24-07 | race_relative_calibrated_v4 | S1_equal_5types | ◎11 エイシンビクーニャ 57.7% / ○5 エイシンリキュウ 22.4% / ▲8 アンコ 5.2% / △7 アリアーネ 3.4% / ★2 スマートピクタス 2.5% | 1着:8番／2着:11番／3着:5番 | 複勝／馬連／ワイド | 10000 | 0 | 11060 | 1060 |
| 12-21 17:55 | NAR nar-20261221-24-07 | race_relative_calibrated_v4 | S2_core_low_variance | ◎11 エイシンビクーニャ 57.7% / ○5 エイシンリキュウ 22.4% / ▲8 アンコ 5.2% / △7 アリアーネ 3.4% / ★2 スマートピクタス 2.5% | 1着:8番／2着:11番／3着:5番 | 複勝／ワイド | 10000 | 0 | 10400 | 400 |
| 12-21 17:55 | NAR nar-20261221-24-07 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎11 エイシンビクーニャ 57.7% / ○5 エイシンリキュウ 22.4% / ▲8 アンコ 5.2% / △7 アリアーネ 3.4% / ★2 スマートピクタス 2.5% | 1着:8番／2着:11番／3着:5番 | 馬連／ワイド | 10000 | 0 | 11920 | 1920 |
| 12-21 17:55 | NAR nar-20261221-24-07 | race_relative_calibrated_v4 | S4_trio_leverage | ◎11 エイシンビクーニャ 57.7% / ○5 エイシンリキュウ 22.4% / ▲8 アンコ 5.2% / △7 アリアーネ 3.4% / ★2 スマートピクタス 2.5% | 1着:8番／2着:11番／3着:5番 | 複勝／ワイド | 10000 | 0 | 11600 | 1600 |
| 12-21 17:55 | NAR nar-20261221-24-07 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎11 エイシンビクーニャ 57.7% / ○5 エイシンリキュウ 22.4% / ▲8 アンコ 5.2% / △7 アリアーネ 3.4% / ★2 スマートピクタス 2.5% | 1着:8番／2着:11番／3着:5番 | 馬連／複勝 | 10000 | 0 | 3900 | -6100 |
| 12-21 17:55 | NAR nar-20261221-24-07 | race_relative_calibrated_v4 | S6_equalized_win | ◎11 エイシンビクーニャ 57.7% / ○5 エイシンリキュウ 22.4% / ▲8 アンコ 5.2% / △7 アリアーネ 3.4% / ★2 スマートピクタス 2.5% | 1着:8番／2着:11番／3着:5番 | 単勝 | 10000 | 0 | 8840 | -1160 |
| 12-21 17:55 | NAR nar-20261221-24-07 | strong_logistic_c010_v2 | S1_equal_5types | ◎11 エイシンビクーニャ 27.3% / ○5 エイシンリキュウ 16.5% / ▲8 アンコ 16.1% / △4 チョコレートケーキ 8.1% / ★7 アリアーネ 6.7% | 1着:8番／2着:11番／3着:5番 | 複勝／馬連／ワイド | 10000 | 0 | 11060 | 1060 |
| 12-21 17:55 | NAR nar-20261221-24-07 | strong_logistic_c010_v2 | S2_core_low_variance | ◎11 エイシンビクーニャ 27.3% / ○5 エイシンリキュウ 16.5% / ▲8 アンコ 16.1% / △4 チョコレートケーキ 8.1% / ★7 アリアーネ 6.7% | 1着:8番／2着:11番／3着:5番 | 複勝／ワイド | 10000 | 0 | 10400 | 400 |
| 12-21 17:55 | NAR nar-20261221-24-07 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎11 エイシンビクーニャ 27.3% / ○5 エイシンリキュウ 16.5% / ▲8 アンコ 16.1% / △4 チョコレートケーキ 8.1% / ★7 アリアーネ 6.7% | 1着:8番／2着:11番／3着:5番 | 馬連／ワイド | 10000 | 0 | 14720 | 4720 |
| 12-21 17:55 | NAR nar-20261221-24-07 | strong_logistic_c010_v2 | S4_trio_leverage | ◎11 エイシンビクーニャ 27.3% / ○5 エイシンリキュウ 16.5% / ▲8 アンコ 16.1% / △4 チョコレートケーキ 8.1% / ★7 アリアーネ 6.7% | 1着:8番／2着:11番／3着:5番 | 複勝／ワイド | 10000 | 0 | 11600 | 1600 |
| 12-21 17:55 | NAR nar-20261221-24-07 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎11 エイシンビクーニャ 27.3% / ○5 エイシンリキュウ 16.5% / ▲8 アンコ 16.1% / △4 チョコレートケーキ 8.1% / ★7 アリアーネ 6.7% | 1着:8番／2着:11番／3着:5番 | ワイド／馬連 | 10000 | 0 | 14720 | 4720 |
| 12-21 17:55 | NAR nar-20261221-24-07 | strong_logistic_c010_v2 | S6_equalized_win | ◎11 エイシンビクーニャ 27.3% / ○5 エイシンリキュウ 16.5% / ▲8 アンコ 16.1% / △4 チョコレートケーキ 8.1% / ★7 アリアーネ 6.7% | 1着:8番／2着:11番／3着:5番 | 単勝 | 10000 | 0 | 7480 | -2520 |
| 12-21 17:45 | NAR nar-20261221-18-11 | race_relative_calibrated_v4 | S1_equal_5types | ◎3 プレストエンペラー 29.7% / ○5 セブンワンバイオ 15.2% / ▲7 ノーザトゥルース 14.0% / △8 ネイビーシンデレラ 11.4% / ★6 アパタイトテソーロ 11.0% | 1着:6番／2着:1番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-21 17:45 | NAR nar-20261221-18-11 | race_relative_calibrated_v4 | S2_core_low_variance | ◎3 プレストエンペラー 29.7% / ○5 セブンワンバイオ 15.2% / ▲7 ノーザトゥルース 14.0% / △8 ネイビーシンデレラ 11.4% / ★6 アパタイトテソーロ 11.0% | 1着:6番／2着:1番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-21 17:45 | NAR nar-20261221-18-11 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎3 プレストエンペラー 29.7% / ○5 セブンワンバイオ 15.2% / ▲7 ノーザトゥルース 14.0% / △8 ネイビーシンデレラ 11.4% / ★6 アパタイトテソーロ 11.0% | 1着:6番／2着:1番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-21 17:45 | NAR nar-20261221-18-11 | race_relative_calibrated_v4 | S4_trio_leverage | ◎3 プレストエンペラー 29.7% / ○5 セブンワンバイオ 15.2% / ▲7 ノーザトゥルース 14.0% / △8 ネイビーシンデレラ 11.4% / ★6 アパタイトテソーロ 11.0% | 1着:6番／2着:1番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-21 17:45 | NAR nar-20261221-18-11 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎3 プレストエンペラー 29.7% / ○5 セブンワンバイオ 15.2% / ▲7 ノーザトゥルース 14.0% / △8 ネイビーシンデレラ 11.4% / ★6 アパタイトテソーロ 11.0% | 1着:6番／2着:1番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-21 17:45 | NAR nar-20261221-18-11 | race_relative_calibrated_v4 | S6_equalized_win | ◎3 プレストエンペラー 29.7% / ○5 セブンワンバイオ 15.2% / ▲7 ノーザトゥルース 14.0% / △8 ネイビーシンデレラ 11.4% / ★6 アパタイトテソーロ 11.0% | 1着:6番／2着:1番／3着:5番 | 単勝 | 10000 | 0 | 8840 | -1160 |
| 12-21 17:45 | NAR nar-20261221-18-11 | strong_logistic_c010_v2 | S1_equal_5types | ◎5 セブンワンバイオ 16.5% / ○3 プレストエンペラー 15.3% / ▲9 アルマヴィーヴァ 10.6% / △8 ネイビーシンデレラ 10.4% / ★1 マスクドサムライ 9.5% | 1着:6番／2着:1番／3着:5番 | 複勝 | 10000 | 0 | 12000 | 2000 |
| 12-21 17:45 | NAR nar-20261221-18-11 | strong_logistic_c010_v2 | S2_core_low_variance | ◎5 セブンワンバイオ 16.5% / ○3 プレストエンペラー 15.3% / ▲9 アルマヴィーヴァ 10.6% / △8 ネイビーシンデレラ 10.4% / ★1 マスクドサムライ 9.5% | 1着:6番／2着:1番／3着:5番 | 複勝 | 10000 | 0 | 20000 | 10000 |
| 12-21 17:45 | NAR nar-20261221-18-11 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎5 セブンワンバイオ 16.5% / ○3 プレストエンペラー 15.3% / ▲9 アルマヴィーヴァ 10.6% / △8 ネイビーシンデレラ 10.4% / ★1 マスクドサムライ 9.5% | 1着:6番／2着:1番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-21 17:45 | NAR nar-20261221-18-11 | strong_logistic_c010_v2 | S4_trio_leverage | ◎5 セブンワンバイオ 16.5% / ○3 プレストエンペラー 15.3% / ▲9 アルマヴィーヴァ 10.6% / △8 ネイビーシンデレラ 10.4% / ★1 マスクドサムライ 9.5% | 1着:6番／2着:1番／3着:5番 | 複勝 | 10000 | 0 | 16000 | 6000 |
| 12-21 17:45 | NAR nar-20261221-18-11 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎5 セブンワンバイオ 16.5% / ○3 プレストエンペラー 15.3% / ▲9 アルマヴィーヴァ 10.6% / △8 ネイビーシンデレラ 10.4% / ★1 マスクドサムライ 9.5% | 1着:6番／2着:1番／3着:5番 | 複勝 | 10000 | 0 | 24000 | 14000 |
| 12-21 17:45 | NAR nar-20261221-18-11 | strong_logistic_c010_v2 | S6_equalized_win | ◎5 セブンワンバイオ 16.5% / ○3 プレストエンペラー 15.3% / ▲9 アルマヴィーヴァ 10.6% / △8 ネイビーシンデレラ 10.4% / ★1 マスクドサムライ 9.5% | 1着:6番／2着:1番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-21 17:35 | NAR nar-20261221-32-06 | race_relative_calibrated_v4 | S1_equal_5types | ◎4 カズシ 36.0% / ○8 テイエムファントム 24.9% / ▲5 アッシュグレイス 14.9% / △3 リバテイー 9.5% / ★2 ウィザードオブマリ 2.6% | 1着:8番／2着:10番／3着:4番 | 複勝／ワイド | 10000 | 0 | 7200 | -2800 |
| 12-21 17:35 | NAR nar-20261221-32-06 | race_relative_calibrated_v4 | S2_core_low_variance | ◎4 カズシ 36.0% / ○8 テイエムファントム 24.9% / ▲5 アッシュグレイス 14.9% / △3 リバテイー 9.5% / ★2 ウィザードオブマリ 2.6% | 1着:8番／2着:10番／3着:4番 | 複勝／ワイド | 10000 | 0 | 10400 | 400 |
| 12-21 17:35 | NAR nar-20261221-32-06 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎4 カズシ 36.0% / ○8 テイエムファントム 24.9% / ▲5 アッシュグレイス 14.9% / △3 リバテイー 9.5% / ★2 ウィザードオブマリ 2.6% | 1着:8番／2着:10番／3着:4番 | ワイド | 10000 | 0 | 4480 | -5520 |
| 12-21 17:35 | NAR nar-20261221-32-06 | race_relative_calibrated_v4 | S4_trio_leverage | ◎4 カズシ 36.0% / ○8 テイエムファントム 24.9% / ▲5 アッシュグレイス 14.9% / △3 リバテイー 9.5% / ★2 ウィザードオブマリ 2.6% | 1着:8番／2着:10番／3着:4番 | 複勝／ワイド | 10000 | 0 | 11200 | 1200 |
| 12-21 17:35 | NAR nar-20261221-32-06 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎4 カズシ 36.0% / ○8 テイエムファントム 24.9% / ▲5 アッシュグレイス 14.9% / △3 リバテイー 9.5% / ★2 ウィザードオブマリ 2.6% | 1着:8番／2着:10番／3着:4番 | ワイド | 10000 | 0 | 4480 | -5520 |
| 12-21 17:35 | NAR nar-20261221-32-06 | race_relative_calibrated_v4 | S6_equalized_win | ◎4 カズシ 36.0% / ○8 テイエムファントム 24.9% / ▲5 アッシュグレイス 14.9% / △3 リバテイー 9.5% / ★2 ウィザードオブマリ 2.6% | 1着:8番／2着:10番／3着:4番 | 単勝 | 10000 | 0 | 6020 | -3980 |
| 12-21 17:35 | NAR nar-20261221-32-06 | strong_logistic_c010_v2 | S1_equal_5types | ◎8 テイエムファントム 22.8% / ○4 カズシ 13.0% / ▲5 アッシュグレイス 11.2% / △2 ウィザードオブマリ 8.2% / ★7 ピュアコレクション 7.7% | 1着:8番／2着:10番／3着:4番 | 単勝／複勝／ワイド | 10000 | 0 | 8200 | -1800 |
| 12-21 17:35 | NAR nar-20261221-32-06 | strong_logistic_c010_v2 | S2_core_low_variance | ◎8 テイエムファントム 22.8% / ○4 カズシ 13.0% / ▲5 アッシュグレイス 11.2% / △2 ウィザードオブマリ 8.2% / ★7 ピュアコレクション 7.7% | 1着:8番／2着:10番／3着:4番 | 複勝／単勝／ワイド | 10000 | 0 | 10200 | 200 |
| 12-21 17:35 | NAR nar-20261221-32-06 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎8 テイエムファントム 22.8% / ○4 カズシ 13.0% / ▲5 アッシュグレイス 11.2% / △2 ウィザードオブマリ 8.2% / ★7 ピュアコレクション 7.7% | 1着:8番／2着:10番／3着:4番 | ワイド | 10000 | 0 | 3840 | -6160 |
| 12-21 17:35 | NAR nar-20261221-32-06 | strong_logistic_c010_v2 | S4_trio_leverage | ◎8 テイエムファントム 22.8% / ○4 カズシ 13.0% / ▲5 アッシュグレイス 11.2% / △2 ウィザードオブマリ 8.2% / ★7 ピュアコレクション 7.7% | 1着:8番／2着:10番／3着:4番 | 単勝／複勝／ワイド | 10000 | 0 | 11600 | 1600 |
| 12-21 17:35 | NAR nar-20261221-32-06 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎8 テイエムファントム 22.8% / ○4 カズシ 13.0% / ▲5 アッシュグレイス 11.2% / △2 ウィザードオブマリ 8.2% / ★7 ピュアコレクション 7.7% | 1着:8番／2着:10番／3着:4番 | ワイド | 10000 | 0 | 6880 | -3120 |
| 12-21 17:35 | NAR nar-20261221-32-06 | strong_logistic_c010_v2 | S6_equalized_win | ◎8 テイエムファントム 22.8% / ○4 カズシ 13.0% / ▲5 アッシュグレイス 11.2% / △2 ウィザードオブマリ 8.2% / ★7 ピュアコレクション 7.7% | 1着:8番／2着:10番／3着:4番 | 単勝 | 10000 | 0 | 5880 | -4120 |
| 12-21 17:20 | NAR nar-20261221-24-06 | race_relative_calibrated_v4 | S1_equal_5types | ◎9 フチサンチャチャ 51.0% / ○2 ジーティーバレンチ 15.0% / ▲11 テイスティング 12.2% / △8 ダゴベルト 4.1% / ★7 レーヌシェーヌ 3.6% | 1着:9番／2着:4番／3着:11番 | 単勝／複勝／ワイド | 10000 | 0 | 12150 | 2150 |
| 12-21 17:20 | NAR nar-20261221-24-06 | race_relative_calibrated_v4 | S2_core_low_variance | ◎9 フチサンチャチャ 51.0% / ○2 ジーティーバレンチ 15.0% / ▲11 テイスティング 12.2% / △8 ダゴベルト 4.1% / ★7 レーヌシェーヌ 3.6% | 1着:9番／2着:4番／3着:11番 | 複勝／単勝／ワイド | 10000 | 0 | 14750 | 4750 |
| 12-21 17:20 | NAR nar-20261221-24-06 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎9 フチサンチャチャ 51.0% / ○2 ジーティーバレンチ 15.0% / ▲11 テイスティング 12.2% / △8 ダゴベルト 4.1% / ★7 レーヌシェーヌ 3.6% | 1着:9番／2着:4番／3着:11番 | ワイド | 10000 | 0 | 5520 | -4480 |
| 12-21 17:20 | NAR nar-20261221-24-06 | race_relative_calibrated_v4 | S4_trio_leverage | ◎9 フチサンチャチャ 51.0% / ○2 ジーティーバレンチ 15.0% / ▲11 テイスティング 12.2% / △8 ダゴベルト 4.1% / ★7 レーヌシェーヌ 3.6% | 1着:9番／2着:4番／3着:11番 | 単勝／複勝／ワイド | 10000 | 0 | 12300 | 2300 |
| 12-21 17:20 | NAR nar-20261221-24-06 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎9 フチサンチャチャ 51.0% / ○2 ジーティーバレンチ 15.0% / ▲11 テイスティング 12.2% / △8 ダゴベルト 4.1% / ★7 レーヌシェーヌ 3.6% | 1着:9番／2着:4番／3着:11番 | 単勝／複勝 | 10000 | 0 | 14600 | 4600 |
| 12-21 17:20 | NAR nar-20261221-24-06 | race_relative_calibrated_v4 | S6_equalized_win | ◎9 フチサンチャチャ 51.0% / ○2 ジーティーバレンチ 15.0% / ▲11 テイスティング 12.2% / △8 ダゴベルト 4.1% / ★7 レーヌシェーヌ 3.6% | 1着:9番／2着:4番／3着:11番 | 単勝 | 10000 | 0 | 7200 | -2800 |
| 12-21 17:20 | NAR nar-20261221-24-06 | strong_logistic_c010_v2 | S1_equal_5types | ◎9 フチサンチャチャ 26.9% / ○11 テイスティング 19.2% / ▲8 ダゴベルト 9.8% / △2 ジーティーバレンチ 9.4% / ★1 イゲマジャ 6.7% | 1着:9番／2着:4番／3着:11番 | 単勝／複勝／ワイド | 10000 | 0 | 12150 | 2150 |
| 12-21 17:20 | NAR nar-20261221-24-06 | strong_logistic_c010_v2 | S2_core_low_variance | ◎9 フチサンチャチャ 26.9% / ○11 テイスティング 19.2% / ▲8 ダゴベルト 9.8% / △2 ジーティーバレンチ 9.4% / ★1 イゲマジャ 6.7% | 1着:9番／2着:4番／3着:11番 | 複勝／単勝／ワイド | 10000 | 0 | 14750 | 4750 |
| 12-21 17:20 | NAR nar-20261221-24-06 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎9 フチサンチャチャ 26.9% / ○11 テイスティング 19.2% / ▲8 ダゴベルト 9.8% / △2 ジーティーバレンチ 9.4% / ★1 イゲマジャ 6.7% | 1着:9番／2着:4番／3着:11番 | ワイド | 10000 | 0 | 6670 | -3330 |
| 12-21 17:20 | NAR nar-20261221-24-06 | strong_logistic_c010_v2 | S4_trio_leverage | ◎9 フチサンチャチャ 26.9% / ○11 テイスティング 19.2% / ▲8 ダゴベルト 9.8% / △2 ジーティーバレンチ 9.4% / ★1 イゲマジャ 6.7% | 1着:9番／2着:4番／3着:11番 | 単勝／複勝／ワイド | 10000 | 0 | 16900 | 6900 |
| 12-21 17:20 | NAR nar-20261221-24-06 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎9 フチサンチャチャ 26.9% / ○11 テイスティング 19.2% / ▲8 ダゴベルト 9.8% / △2 ジーティーバレンチ 9.4% / ★1 イゲマジャ 6.7% | 1着:9番／2着:4番／3着:11番 | ワイド | 10000 | 0 | 6670 | -3330 |
| 12-21 17:20 | NAR nar-20261221-24-06 | strong_logistic_c010_v2 | S6_equalized_win | ◎9 フチサンチャチャ 26.9% / ○11 テイスティング 19.2% / ▲8 ダゴベルト 9.8% / △2 ジーティーバレンチ 9.4% / ★1 イゲマジャ 6.7% | 1着:9番／2着:4番／3着:11番 | 単勝 | 10000 | 0 | 7200 | -2800 |
| 12-21 17:10 | NAR nar-20261221-18-10 | race_relative_calibrated_v4 | S1_equal_5types | ◎7 イーオレイ 39.9% / ○6 アルディバ 17.8% / ▲4 シャインゴーツ 16.5% / △5 グラッツェ 9.1% / ★2 コスモグッドラック 5.7% | 1着:6番／2着:5番／3着:10番 | ― | 10000 | 0 | 0 | -10000 |
| 12-21 17:10 | NAR nar-20261221-18-10 | race_relative_calibrated_v4 | S2_core_low_variance | ◎7 イーオレイ 39.9% / ○6 アルディバ 17.8% / ▲4 シャインゴーツ 16.5% / △5 グラッツェ 9.1% / ★2 コスモグッドラック 5.7% | 1着:6番／2着:5番／3着:10番 | ― | 10000 | 0 | 0 | -10000 |
| 12-21 17:10 | NAR nar-20261221-18-10 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎7 イーオレイ 39.9% / ○6 アルディバ 17.8% / ▲4 シャインゴーツ 16.5% / △5 グラッツェ 9.1% / ★2 コスモグッドラック 5.7% | 1着:6番／2着:5番／3着:10番 | ― | 10000 | 0 | 0 | -10000 |
| 12-21 17:10 | NAR nar-20261221-18-10 | race_relative_calibrated_v4 | S4_trio_leverage | ◎7 イーオレイ 39.9% / ○6 アルディバ 17.8% / ▲4 シャインゴーツ 16.5% / △5 グラッツェ 9.1% / ★2 コスモグッドラック 5.7% | 1着:6番／2着:5番／3着:10番 | ― | 10000 | 0 | 0 | -10000 |
| 12-21 17:10 | NAR nar-20261221-18-10 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎7 イーオレイ 39.9% / ○6 アルディバ 17.8% / ▲4 シャインゴーツ 16.5% / △5 グラッツェ 9.1% / ★2 コスモグッドラック 5.7% | 1着:6番／2着:5番／3着:10番 | ― | 10000 | 0 | 0 | -10000 |
| 12-21 17:10 | NAR nar-20261221-18-10 | race_relative_calibrated_v4 | S6_equalized_win | ◎7 イーオレイ 39.9% / ○6 アルディバ 17.8% / ▲4 シャインゴーツ 16.5% / △5 グラッツェ 9.1% / ★2 コスモグッドラック 5.7% | 1着:6番／2着:5番／3着:10番 | 単勝 | 10000 | 0 | 6450 | -3550 |
| 12-21 17:10 | NAR nar-20261221-18-10 | strong_logistic_c010_v2 | S1_equal_5types | ◎6 アルディバ 19.1% / ○2 コスモグッドラック 18.2% / ▲5 グラッツェ 12.5% / △7 イーオレイ 11.2% / ★4 シャインゴーツ 10.8% | 1着:6番／2着:5番／3着:10番 | 単勝／複勝／馬連／ワイド | 10000 | 0 | 10440 | 440 |
| 12-21 17:10 | NAR nar-20261221-18-10 | strong_logistic_c010_v2 | S2_core_low_variance | ◎6 アルディバ 19.1% / ○2 コスモグッドラック 18.2% / ▲5 グラッツェ 12.5% / △7 イーオレイ 11.2% / ★4 シャインゴーツ 10.8% | 1着:6番／2着:5番／3着:10番 | 複勝／単勝／ワイド | 10000 | 0 | 10550 | 550 |
| 12-21 17:10 | NAR nar-20261221-18-10 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎6 アルディバ 19.1% / ○2 コスモグッドラック 18.2% / ▲5 グラッツェ 12.5% / △7 イーオレイ 11.2% / ★4 シャインゴーツ 10.8% | 1着:6番／2着:5番／3着:10番 | 馬連／ワイド | 10000 | 0 | 6300 | -3700 |
| 12-21 17:10 | NAR nar-20261221-18-10 | strong_logistic_c010_v2 | S4_trio_leverage | ◎6 アルディバ 19.1% / ○2 コスモグッドラック 18.2% / ▲5 グラッツェ 12.5% / △7 イーオレイ 11.2% / ★4 シャインゴーツ 10.8% | 1着:6番／2着:5番／3着:10番 | 単勝／複勝／ワイド | 10000 | 0 | 8700 | -1300 |
| 12-21 17:10 | NAR nar-20261221-18-10 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎6 アルディバ 19.1% / ○2 コスモグッドラック 18.2% / ▲5 グラッツェ 12.5% / △7 イーオレイ 11.2% / ★4 シャインゴーツ 10.8% | 1着:6番／2着:5番／3着:10番 | ワイド／馬連 | 10000 | 0 | 7230 | -2770 |
| 12-21 17:10 | NAR nar-20261221-18-10 | strong_logistic_c010_v2 | S6_equalized_win | ◎6 アルディバ 19.1% / ○2 コスモグッドラック 18.2% / ▲5 グラッツェ 12.5% / △7 イーオレイ 11.2% / ★4 シャインゴーツ 10.8% | 1着:6番／2着:5番／3着:10番 | 単勝 | 10000 | 0 | 6450 | -3550 |
| 12-21 17:00 | NAR nar-20261221-32-05 | race_relative_calibrated_v4 | S1_equal_5types | ◎11 ベラジオケンシロウ 21.0% / ○7 コスモタキシード 15.4% / ▲4 クーレスト 11.7% / △9 ユクサキタ 8.5% / ★2 アラウズ 8.2% | 1着:7番／2着:8番／3着:11番 | 複勝／ワイド | 10000 | 0 | 11400 | 1400 |
| 12-21 17:00 | NAR nar-20261221-32-05 | race_relative_calibrated_v4 | S2_core_low_variance | ◎11 ベラジオケンシロウ 21.0% / ○7 コスモタキシード 15.4% / ▲4 クーレスト 11.7% / △9 ユクサキタ 8.5% / ★2 アラウズ 8.2% | 1着:7番／2着:8番／3着:11番 | 複勝／ワイド | 10000 | 0 | 16400 | 6400 |
| 12-21 17:00 | NAR nar-20261221-32-05 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎11 ベラジオケンシロウ 21.0% / ○7 コスモタキシード 15.4% / ▲4 クーレスト 11.7% / △9 ユクサキタ 8.5% / ★2 アラウズ 8.2% | 1着:7番／2着:8番／3着:11番 | ワイド | 10000 | 0 | 6760 | -3240 |
| 12-21 17:00 | NAR nar-20261221-32-05 | race_relative_calibrated_v4 | S4_trio_leverage | ◎11 ベラジオケンシロウ 21.0% / ○7 コスモタキシード 15.4% / ▲4 クーレスト 11.7% / △9 ユクサキタ 8.5% / ★2 アラウズ 8.2% | 1着:7番／2着:8番／3着:11番 | 複勝／ワイド | 10000 | 0 | 17800 | 7800 |
| 12-21 17:00 | NAR nar-20261221-32-05 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎11 ベラジオケンシロウ 21.0% / ○7 コスモタキシード 15.4% / ▲4 クーレスト 11.7% / △9 ユクサキタ 8.5% / ★2 アラウズ 8.2% | 1着:7番／2着:8番／3着:11番 | ワイド | 10000 | 0 | 11700 | 1700 |
| 12-21 17:00 | NAR nar-20261221-32-05 | race_relative_calibrated_v4 | S6_equalized_win | ◎11 ベラジオケンシロウ 21.0% / ○7 コスモタキシード 15.4% / ▲4 クーレスト 11.7% / △9 ユクサキタ 8.5% / ★2 アラウズ 8.2% | 1着:7番／2着:8番／3着:11番 | 単勝 | 10000 | 0 | 11270 | 1270 |
| 12-21 17:00 | NAR nar-20261221-32-05 | strong_logistic_c010_v2 | S1_equal_5types | ◎11 ベラジオケンシロウ 13.9% / ○2 アラウズ 13.7% / ▲7 コスモタキシード 12.4% / △10 ネオディヤマンテ 10.8% / ★3 ブライトライツ 10.6% | 1着:7番／2着:8番／3着:11番 | 複勝／ワイド | 10000 | 0 | 11400 | 1400 |
| 12-21 17:00 | NAR nar-20261221-32-05 | strong_logistic_c010_v2 | S2_core_low_variance | ◎11 ベラジオケンシロウ 13.9% / ○2 アラウズ 13.7% / ▲7 コスモタキシード 12.4% / △10 ネオディヤマンテ 10.8% / ★3 ブライトライツ 10.6% | 1着:7番／2着:8番／3着:11番 | 複勝／ワイド | 10000 | 0 | 16400 | 6400 |
| 12-21 17:00 | NAR nar-20261221-32-05 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎11 ベラジオケンシロウ 13.9% / ○2 アラウズ 13.7% / ▲7 コスモタキシード 12.4% / △10 ネオディヤマンテ 10.8% / ★3 ブライトライツ 10.6% | 1着:7番／2着:8番／3着:11番 | ワイド | 10000 | 0 | 5200 | -4800 |
| 12-21 17:00 | NAR nar-20261221-32-05 | strong_logistic_c010_v2 | S4_trio_leverage | ◎11 ベラジオケンシロウ 13.9% / ○2 アラウズ 13.7% / ▲7 コスモタキシード 12.4% / △10 ネオディヤマンテ 10.8% / ★3 ブライトライツ 10.6% | 1着:7番／2着:8番／3着:11番 | 複勝／ワイド | 10000 | 0 | 12600 | 2600 |
| 12-21 17:00 | NAR nar-20261221-32-05 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎11 ベラジオケンシロウ 13.9% / ○2 アラウズ 13.7% / ▲7 コスモタキシード 12.4% / △10 ネオディヤマンテ 10.8% / ★3 ブライトライツ 10.6% | 1着:7番／2着:8番／3着:11番 | 複勝／ワイド | 10000 | 0 | 18640 | 8640 |
| 12-21 17:00 | NAR nar-20261221-32-05 | strong_logistic_c010_v2 | S6_equalized_win | ◎11 ベラジオケンシロウ 13.9% / ○2 アラウズ 13.7% / ▲7 コスモタキシード 12.4% / △10 ネオディヤマンテ 10.8% / ★3 ブライトライツ 10.6% | 1着:7番／2着:8番／3着:11番 | 単勝 | 10000 | 0 | 8740 | -1260 |
| 12-21 16:55 | NAR nar-20261221-11-12 | race_relative_calibrated_v4 | S1_equal_5types | ◎10 タイセイウォリアー 34.3% / ○9 エアロストリーム 28.5% / ▲8 タイセイガスト 14.0% / △2 チベリウス 8.1% / ★7 ポマイカイ 5.3% | 1着:10番／2着:9番／3着:8番 | 単勝／複勝／馬連／ワイド | 10000 | 0 | 12080 | 2080 |
| 12-21 16:55 | NAR nar-20261221-11-12 | race_relative_calibrated_v4 | S2_core_low_variance | ◎10 タイセイウォリアー 34.3% / ○9 エアロストリーム 28.5% / ▲8 タイセイガスト 14.0% / △2 チベリウス 8.1% / ★7 ポマイカイ 5.3% | 1着:10番／2着:9番／3着:8番 | 複勝／単勝／ワイド | 10000 | 0 | 12750 | 2750 |
| 12-21 16:55 | NAR nar-20261221-11-12 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎10 タイセイウォリアー 34.3% / ○9 エアロストリーム 28.5% / ▲8 タイセイガスト 14.0% / △2 チベリウス 8.1% / ★7 ポマイカイ 5.3% | 1着:10番／2着:9番／3着:8番 | 馬連／ワイド | 10000 | 0 | 12180 | 2180 |
| 12-21 16:55 | NAR nar-20261221-11-12 | race_relative_calibrated_v4 | S4_trio_leverage | ◎10 タイセイウォリアー 34.3% / ○9 エアロストリーム 28.5% / ▲8 タイセイガスト 14.0% / △2 チベリウス 8.1% / ★7 ポマイカイ 5.3% | 1着:10番／2着:9番／3着:8番 | 単勝／複勝／ワイド | 10000 | 0 | 12900 | 2900 |
| 12-21 16:55 | NAR nar-20261221-11-12 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎10 タイセイウォリアー 34.3% / ○9 エアロストリーム 28.5% / ▲8 タイセイガスト 14.0% / △2 チベリウス 8.1% / ★7 ポマイカイ 5.3% | 1着:10番／2着:9番／3着:8番 | ワイド／馬連 | 10000 | 0 | 12180 | 2180 |
| 12-21 16:55 | NAR nar-20261221-11-12 | race_relative_calibrated_v4 | S6_equalized_win | ◎10 タイセイウォリアー 34.3% / ○9 エアロストリーム 28.5% / ▲8 タイセイガスト 14.0% / △2 チベリウス 8.1% / ★7 ポマイカイ 5.3% | 1着:10番／2着:9番／3着:8番 | 単勝 | 10000 | 0 | 8260 | -1740 |
| 12-21 16:55 | NAR nar-20261221-11-12 | strong_logistic_c010_v2 | S1_equal_5types | ◎9 エアロストリーム 21.1% / ○10 タイセイウォリアー 16.8% / ▲8 タイセイガスト 16.3% / △2 チベリウス 16.1% / ★5 タッカーバレット 11.1% | 1着:10番／2着:9番／3着:8番 | 複勝／馬連／ワイド | 10000 | 0 | 13930 | 3930 |
| 12-21 16:55 | NAR nar-20261221-11-12 | strong_logistic_c010_v2 | S2_core_low_variance | ◎9 エアロストリーム 21.1% / ○10 タイセイウォリアー 16.8% / ▲8 タイセイガスト 16.3% / △2 チベリウス 16.1% / ★5 タッカーバレット 11.1% | 1着:10番／2着:9番／3着:8番 | 複勝／ワイド | 10000 | 0 | 15400 | 5400 |
| 12-21 16:55 | NAR nar-20261221-11-12 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎9 エアロストリーム 21.1% / ○10 タイセイウォリアー 16.8% / ▲8 タイセイガスト 16.3% / △2 チベリウス 16.1% / ★5 タッカーバレット 11.1% | 1着:10番／2着:9番／3着:8番 | 馬連／ワイド | 10000 | 0 | 13860 | 3860 |
| 12-21 16:55 | NAR nar-20261221-11-12 | strong_logistic_c010_v2 | S4_trio_leverage | ◎9 エアロストリーム 21.1% / ○10 タイセイウォリアー 16.8% / ▲8 タイセイガスト 16.3% / △2 チベリウス 16.1% / ★5 タッカーバレット 11.1% | 1着:10番／2着:9番／3着:8番 | 複勝／ワイド | 10000 | 0 | 14000 | 4000 |
| 12-21 16:55 | NAR nar-20261221-11-12 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎9 エアロストリーム 21.1% / ○10 タイセイウォリアー 16.8% / ▲8 タイセイガスト 16.3% / △2 チベリウス 16.1% / ★5 タッカーバレット 11.1% | 1着:10番／2着:9番／3着:8番 | ワイド／馬連 | 10000 | 0 | 13860 | 3860 |
| 12-21 16:55 | NAR nar-20261221-11-12 | strong_logistic_c010_v2 | S6_equalized_win | ◎9 エアロストリーム 21.1% / ○10 タイセイウォリアー 16.8% / ▲8 タイセイガスト 16.3% / △2 チベリウス 16.1% / ★5 タッカーバレット 11.1% | 1着:10番／2着:9番／3着:8番 | 単勝 | 10000 | 0 | 8820 | -1180 |
| 12-21 16:45 | NAR nar-20261221-24-05 | race_relative_calibrated_v4 | S1_equal_5types | ◎11 ヨザクラブルース 46.1% / ○1 シャンジュマン 18.7% / ▲4 フークストロンガー 10.9% / △5 ヴィクトリアビーチ 7.3% / ★6 スピーディワンダー 5.5% | 1着:11番／2着:1番／3着:5番 | 単勝／複勝／馬連／ワイド | 10000 | 0 | 23370 | 13370 |
| 12-21 16:45 | NAR nar-20261221-24-05 | race_relative_calibrated_v4 | S2_core_low_variance | ◎11 ヨザクラブルース 46.1% / ○1 シャンジュマン 18.7% / ▲4 フークストロンガー 10.9% / △5 ヴィクトリアビーチ 7.3% / ★6 スピーディワンダー 5.5% | 1着:11番／2着:1番／3着:5番 | 複勝／単勝／ワイド | 10000 | 0 | 18900 | 8900 |
| 12-21 16:45 | NAR nar-20261221-24-05 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎11 ヨザクラブルース 46.1% / ○1 シャンジュマン 18.7% / ▲4 フークストロンガー 10.9% / △5 ヴィクトリアビーチ 7.3% / ★6 スピーディワンダー 5.5% | 1着:11番／2着:1番／3着:5番 | 馬連／ワイド | 10000 | 0 | 33740 | 23740 |
| 12-21 16:45 | NAR nar-20261221-24-05 | race_relative_calibrated_v4 | S4_trio_leverage | ◎11 ヨザクラブルース 46.1% / ○1 シャンジュマン 18.7% / ▲4 フークストロンガー 10.9% / △5 ヴィクトリアビーチ 7.3% / ★6 スピーディワンダー 5.5% | 1着:11番／2着:1番／3着:5番 | 単勝／複勝／ワイド | 10000 | 0 | 23600 | 13600 |
| 12-21 16:45 | NAR nar-20261221-24-05 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎11 ヨザクラブルース 46.1% / ○1 シャンジュマン 18.7% / ▲4 フークストロンガー 10.9% / △5 ヴィクトリアビーチ 7.3% / ★6 スピーディワンダー 5.5% | 1着:11番／2着:1番／3着:5番 | 単勝／馬連／複勝 | 10000 | 0 | 33750 | 23750 |
| 12-21 16:45 | NAR nar-20261221-24-05 | strong_logistic_c010_v2 | S1_equal_5types | ◎11 ヨザクラブルース 23.4% / ○1 シャンジュマン 22.7% / ▲5 ヴィクトリアビーチ 14.2% / △4 フークストロンガー 9.0% / ★9 オーキデパフュメ 7.4% | 1着:11番／2着:1番／3着:5番 | 単勝／複勝／馬連／ワイド | 10000 | 0 | 26070 | 16070 |
| 12-21 16:45 | NAR nar-20261221-24-05 | strong_logistic_c010_v2 | S2_core_low_variance | ◎11 ヨザクラブルース 23.4% / ○1 シャンジュマン 22.7% / ▲5 ヴィクトリアビーチ 14.2% / △4 フークストロンガー 9.0% / ★9 オーキデパフュメ 7.4% | 1着:11番／2着:1番／3着:5番 | 複勝／単勝／ワイド | 10000 | 0 | 21600 | 11600 |
| 12-21 16:45 | NAR nar-20261221-24-05 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎11 ヨザクラブルース 23.4% / ○1 シャンジュマン 22.7% / ▲5 ヴィクトリアビーチ 14.2% / △4 フークストロンガー 9.0% / ★9 オーキデパフュメ 7.4% | 1着:11番／2着:1番／3着:5番 | 馬連／ワイド | 10000 | 0 | 34820 | 24820 |
| 12-21 16:45 | NAR nar-20261221-24-05 | strong_logistic_c010_v2 | S4_trio_leverage | ◎11 ヨザクラブルース 23.4% / ○1 シャンジュマン 22.7% / ▲5 ヴィクトリアビーチ 14.2% / △4 フークストロンガー 9.0% / ★9 オーキデパフュメ 7.4% | 1着:11番／2着:1番／3着:5番 | 単勝／複勝／ワイド | 10000 | 0 | 25400 | 15400 |
| 12-21 16:45 | NAR nar-20261221-24-05 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎11 ヨザクラブルース 23.4% / ○1 シャンジュマン 22.7% / ▲5 ヴィクトリアビーチ 14.2% / △4 フークストロンガー 9.0% / ★9 オーキデパフュメ 7.4% | 1着:11番／2着:1番／3着:5番 | ワイド／馬連 | 10000 | 0 | 34820 | 24820 |


## 事後の定量診断研究（Layer A/B）
独立した事後診断。事前封印された昇格用レースを除外し、本番判定や配分を書き換えません。
診断入力コミット: b9591365edd88616d40ea9679dd8030199dd2575。候補取得 135 R、封印済み除外 522 R。
定量診断データSHA: 355140f22a05450e7d79de8953b65fe9db3d0e5c56423d1a805655d90db2f469
JRA: 適格精算 20 R、採点 0 R / 0 開催日。判定なし（標本不足または未計測）。
NAR: 適格精算 115 R、採点 58 R / 8 開催日。診断あり。
仮説 6 件、PR候補 0 件。


[統合研究モニターへ戻る](UNIFIED_MONITOR.md)
