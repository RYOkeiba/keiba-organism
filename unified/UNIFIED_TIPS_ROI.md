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
NAR: 稼働モデル race_relative_calibrated_v4。適格学習 548件（学習済み）、候補 なし、比較 0件。新候補なし。
前の試験: race_relative_calibrated_v4 対 非公開の研究対照、300件。
昇格後監視: 標本不足（142件）。自動切戻しなし。前版の保存済み証跡と再現結果の照合が必要。

## 当日・今後の予想（JST）
| 発走 | 場コード・レース | 状態 | モデル | 印・馬名・勝率 | S5の仮想配分・理由／S1の対照 |
|---|---|---|---|---|---|
| 12-21 10:30 | NAR 11 / 1R | 発走前ロック | race_relative_calibrated_v4 / S1_equal_5types | ◎6 シンギュラーレディ 66.2% / ○10 キタノフローラ 10.2% / ▲1 シャイニーテースト 5.6% / △7 エスカルチャ 4.1% / ★9 エーデルムート 3.0% | 単勝 6 ¥2,000 / 複勝 6 ¥3,000 / 馬連 6-10 ¥700 / 馬連 1-6 ¥700 / 馬連 6-7 ¥600 / ワイド 6-10 ¥1,500 / ワイド 1-6 ¥1,500。未投資 ¥0。三連複を外し、単勝2,000円・複勝3,000円・馬連2,000円・ワイド3,000円。 |
| 12-21 10:30 | NAR 11 / 1R | 発走前ロック | race_relative_calibrated_v4 / S5_adaptive_allocator | ◎6 シンギュラーレディ 66.2% / ○10 キタノフローラ 10.2% / ▲1 シャイニーテースト 5.6% / △7 エスカルチャ 4.1% / ★9 エーデルムート 3.0% | 単勝 6 ¥5,000 / 馬連 6-10 ¥1,600 / 馬連 1-6 ¥800 / 馬連 6-7 ¥600 / 複勝 6 ¥2,000。未投資 ¥0。首位優勢なので、単勝5,000円・馬連3,000円・◎複勝2,000円。 p1=0.662、上位差=0.560、エントロピー=0.572。 |
| 12-21 10:30 | NAR 11 / 1R | 発走前ロック | strong_logistic_c010_v2 / S1_equal_5types | ◎6 シンギュラーレディ 27.7% / ○10 キタノフローラ 14.8% / ▲1 シャイニーテースト 9.9% / △8 セジールレーヴ 8.8% / ★3 ノースショアガール 8.4% | 単勝 6 ¥2,000 / 複勝 6 ¥3,000 / 馬連 6-10 ¥700 / 馬連 1-6 ¥700 / 馬連 6-8 ¥600 / ワイド 6-10 ¥1,500 / ワイド 1-6 ¥1,500。未投資 ¥0。三連複を外し、単勝2,000円・複勝3,000円・馬連2,000円・ワイド3,000円。 |
| 12-21 10:30 | NAR 11 / 1R | 発走前ロック | strong_logistic_c010_v2 / S5_adaptive_allocator | ◎6 シンギュラーレディ 27.7% / ○10 キタノフローラ 14.8% / ▲1 シャイニーテースト 9.9% / △8 セジールレーヴ 8.8% / ★3 ノースショアガール 8.4% | ワイド 6-10 ¥4,700 / ワイド 1-6 ¥3,300 / 馬連 6-10 ¥900 / 馬連 1-6 ¥600 / 馬連 6-8 ¥500。未投資 ¥0。予測が分散しているため、ワイド8,000円・馬連2,000円を仮想配分。 p1=0.277、上位差=0.129、エントロピー=0.928。 |
| 12-21 11:05 | NAR 11 / 2R | 未ロック | ― | ― | ― |
| 12-21 11:35 | NAR 11 / 3R | 未ロック | ― | ― | ― |
| 12-21 12:10 | NAR 11 / 4R | 未ロック | ― | ― | ― |
| 12-21 12:20 | NAR 18 / 1R | 未ロック | ― | ― | ― |
| 12-21 12:45 | NAR 11 / 5R | 未ロック | ― | ― | ― |
| 12-21 12:50 | NAR 18 / 2R | 未ロック | ― | ― | ― |
| 12-21 13:20 | NAR 18 / 3R | 未ロック | ― | ― | ― |
| 12-21 13:25 | NAR 11 / 6R | 未ロック | ― | ― | ― |
| 12-21 13:50 | NAR 18 / 4R | 未ロック | ― | ― | ― |
| 12-21 14:00 | NAR 11 / 7R | 未ロック | ― | ― | ― |
| 12-21 14:20 | NAR 18 / 5R | 未ロック | ― | ― | ― |
| 12-21 14:30 | NAR 24 / 1R | 未ロック | ― | ― | ― |
| 12-21 14:35 | NAR 11 / 8R | 未ロック | ― | ― | ― |
| 12-21 14:45 | NAR 32 / 1R | 未ロック | ― | ― | ― |
| 12-21 14:50 | NAR 18 / 6R | 未ロック | ― | ― | ― |
| 12-21 15:00 | NAR 24 / 2R | 未ロック | ― | ― | ― |
| 12-21 15:10 | NAR 11 / 9R | 未ロック | ― | ― | ― |
| 12-21 15:15 | NAR 32 / 2R | 未ロック | ― | ― | ― |
| 12-21 15:25 | NAR 18 / 7R | 未ロック | ― | ― | ― |
| 12-21 15:35 | NAR 24 / 3R | 未ロック | ― | ― | ― |
| 12-21 15:45 | NAR 11 / 10R | 未ロック | ― | ― | ― |
| 12-21 15:50 | NAR 32 / 3R | 未ロック | ― | ― | ― |
| 12-21 16:00 | NAR 18 / 8R | 未ロック | ― | ― | ― |
| 12-21 16:10 | NAR 24 / 4R | 未ロック | ― | ― | ― |
| 12-21 16:20 | NAR 11 / 11R | 未ロック | ― | ― | ― |
| 12-21 16:25 | NAR 32 / 4R | 未ロック | ― | ― | ― |
| 12-21 16:35 | NAR 18 / 9R | 未ロック | ― | ― | ― |
| 12-21 16:45 | NAR 24 / 5R | 未ロック | ― | ― | ― |
| 12-21 16:55 | NAR 11 / 12R | 未ロック | ― | ― | ― |
| 12-21 17:00 | NAR 32 / 5R | 未ロック | ― | ― | ― |
| 12-21 17:10 | NAR 18 / 10R | 未ロック | ― | ― | ― |
| 12-21 17:20 | NAR 24 / 6R | 未ロック | ― | ― | ― |
| 12-21 17:35 | NAR 32 / 6R | 未ロック | ― | ― | ― |
| 12-21 17:45 | NAR 18 / 11R | 未ロック | ― | ― | ― |
| 12-21 17:55 | NAR 24 / 7R | 未ロック | ― | ― | ― |
| 12-21 18:10 | NAR 32 / 7R | 未ロック | ― | ― | ― |
| 12-21 18:20 | NAR 18 / 12R | 未ロック | ― | ― | ― |
| 12-21 18:30 | NAR 24 / 8R | 未ロック | ― | ― | ― |
| 12-21 18:45 | NAR 32 / 8R | 未ロック | ― | ― | ― |
| 12-21 19:00 | NAR 24 / 9R | 未ロック | ― | ― | ― |
| 12-21 19:15 | NAR 32 / 9R | 未ロック | ― | ― | ― |
| 12-21 19:30 | NAR 24 / 10R | 未ロック | ― | ― | ― |
| 12-21 19:45 | NAR 32 / 10R | 未ロック | ― | ― | ― |
| 12-21 20:05 | NAR 24 / 11R | 未ロック | ― | ― | ― |
| 12-21 20:20 | NAR 32 / 11R | 未ロック | ― | ― | ― |
| 12-21 20:40 | NAR 24 / 12R | 未ロック | ― | ― | ― |
| 12-21 20:50 | NAR 32 / 12R | 未ロック | ― | ― | ― |
| 12-22 10:40 | NAR 27 / 1R | 未ロック | ― | ― | ― |
| 12-22 11:10 | NAR 27 / 2R | 未ロック | ― | ― | ― |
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
| 12-24 12:20 | NAR 27 / 4R | 未ロック | ― | ― | ― |
| 12-24 12:55 | NAR 27 / 5R | 未ロック | ― | ― | ― |
| 12-24 13:30 | NAR 27 / 6R | 未ロック | ― | ― | ― |
| 12-24 14:00 | NAR 27 / 7R | 未ロック | ― | ― | ― |
| 12-24 14:30 | NAR 27 / 8R | 未ロック | ― | ― | ― |
| 12-24 15:05 | NAR 27 / 9R | 未ロック | ― | ― | ― |
| 12-24 15:40 | NAR 27 / 10R | 未ロック | ― | ― | ― |
| 12-24 16:15 | NAR 27 / 11R | 未ロック | ― | ― | ― |
| 12-24 16:45 | NAR 27 / 12R | 未ロック | ― | ― | ― |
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
| NAR | baseline | S1_equal_5types | 177 | 0.0% | 63.8% | 36.7% | 1770000 | 1200 | 1359270 | -409530 | -23.2%（版混在・区間なし） | 423510 | 104.94 | -0.221 |
| NAR | baseline | S2_core_low_variance | 177 | 0.0% | 63.8% | 31.1% | 1770000 | 0 | 1311150 | -458850 | -25.9%（版混在・区間なし） | 472950 | 72.93 | -0.355 |
| NAR | baseline | S3_quinella_wide_focus | 177 | 0.0% | 57.1% | 27.7% | 1770000 | 4900 | 1422120 | -342980 | -19.4%（版混在・区間なし） | 364560 | 178.61 | -0.109 |
| NAR | baseline | S4_trio_leverage | 177 | 0.0% | 63.8% | 30.5% | 1770000 | 0 | 1333900 | -436100 | -24.6%（版混在・区間なし） | 459700 | 86.10 | -0.286 |
| NAR | baseline | S5_adaptive_allocator | 177 | 0.0% | 57.6% | 31.1% | 1770000 | 2500 | 1384820 | -382680 | -21.7%（版混在・区間なし） | 413590 | 176.79 | -0.123 |
| NAR | shadow | S1_equal_5types | 546 | 0.0% | 58.1% | 35.7% | 5460000 | 115600 | 3821900 | -1522500 | -28.5%（版混在・区間なし） | 1617120 | 136.71 | -0.208 |
| NAR | shadow | S2_core_low_variance | 546 | 0.0% | 58.1% | 29.9% | 5460000 | 113000 | 3957550 | -1389450 | -26.0%（版混在・区間なし） | 1464650 | 105.14 | -0.247 |
| NAR | shadow | S3_quinella_wide_focus | 546 | 0.0% | 48.0% | 27.5% | 5460000 | 122400 | 3937090 | -1400510 | -26.2%（版混在・区間なし） | 1834600 | 231.40 | -0.113 |
| NAR | shadow | S4_trio_leverage | 546 | 0.0% | 58.1% | 29.3% | 5460000 | 112000 | 4108340 | -1239660 | -23.2%（版混在・区間なし） | 1454100 | 137.55 | -0.168 |
| NAR | shadow | S5_adaptive_allocator | 546 | 0.0% | 49.0% | 24.9% | 5460000 | 119800 | 3699390 | -1640810 | -30.7%（版混在・区間なし） | 1681620 | 138.04 | -0.218 |
| TOTAL | baseline | S1_equal_5types | 177 | 0.0% | 63.8% | 36.7% | 1770000 | 1200 | 1359270 | -409530 | -23.2%（版混在・区間なし） | 423510 | 104.94 | -0.221 |
| TOTAL | baseline | S2_core_low_variance | 177 | 0.0% | 63.8% | 31.1% | 1770000 | 0 | 1311150 | -458850 | -25.9%（版混在・区間なし） | 472950 | 72.93 | -0.355 |
| TOTAL | baseline | S3_quinella_wide_focus | 177 | 0.0% | 57.1% | 27.7% | 1770000 | 4900 | 1422120 | -342980 | -19.4%（版混在・区間なし） | 364560 | 178.61 | -0.109 |
| TOTAL | baseline | S4_trio_leverage | 177 | 0.0% | 63.8% | 30.5% | 1770000 | 0 | 1333900 | -436100 | -24.6%（版混在・区間なし） | 459700 | 86.10 | -0.286 |
| TOTAL | baseline | S5_adaptive_allocator | 177 | 0.0% | 57.6% | 31.1% | 1770000 | 2500 | 1384820 | -382680 | -21.7%（版混在・区間なし） | 413590 | 176.79 | -0.123 |
| TOTAL | shadow | S1_equal_5types | 582 | 0.0% | 57.1% | 34.2% | 5820000 | 115600 | 4145630 | -1558770 | -27.3%（版混在・区間なし） | 1674220 | 141.00 | -0.193 |
| TOTAL | shadow | S2_core_low_variance | 582 | 0.0% | 57.1% | 28.5% | 5820000 | 113000 | 4301350 | -1405650 | -24.6%（版混在・区間なし） | 1464650 | 108.35 | -0.227 |
| TOTAL | shadow | S3_quinella_wide_focus | 582 | 0.0% | 47.1% | 26.1% | 5820000 | 122400 | 4451750 | -1245850 | -21.9%（版混在・区間なし） | 1844360 | 246.98 | -0.088 |
| TOTAL | shadow | S4_trio_leverage | 582 | 0.0% | 55.5% | 28.0% | 5820000 | 112000 | 4164540 | -1543460 | -27.0%（版混在・区間なし） | 1558260 | 134.30 | -0.201 |
| TOTAL | shadow | S5_adaptive_allocator | 582 | 0.0% | 48.0% | 23.6% | 5820000 | 119800 | 4096130 | -1604070 | -28.1%（版混在・区間なし） | 1701690 | 150.21 | -0.183 |
| JRA | shadow | S6_equalized_win | 23 | 0.0% | 52.2% | 17.4% | 230000 | 0 | 238650 | 8650 | 3.8%（標本不足） | 70240 | 176.74 | 0.021 |
| NAR | baseline | S6_equalized_win | 159 | 0.0% | 83.6% | 62.9% | 1590000 | 0 | 1132740 | -457260 | -28.8%（標本不足） | 461540 | 49.98 | -0.575 |
| NAR | shadow | S6_equalized_win | 475 | 0.0% | 79.4% | 54.7% | 4750000 | 56200 | 3658960 | -1034840 | -22.0%（版混在・区間なし） | 1113960 | 79.83 | -0.277 |
| TOTAL | baseline | S6_equalized_win | 159 | 0.0% | 83.6% | 62.9% | 1590000 | 0 | 1132740 | -457260 | -28.8%（標本不足） | 461540 | 49.98 | -0.575 |
| TOTAL | shadow | S6_equalized_win | 498 | 0.0% | 78.1% | 52.9% | 4980000 | 56200 | 3897610 | -1026190 | -20.8%（版混在・区間なし） | 1113960 | 86.61 | -0.241 |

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
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v2 | S2_core_low_variance | 177 | 0.0% | 63.8% | 31.1% | 1770000 | 0 | 1311150 | -458850 | -25.9%（標本不足） | 472950 | 72.93 | -0.355 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v2 | S3_quinella_wide_focus | 177 | 0.0% | 57.1% | 27.7% | 1770000 | 4900 | 1422120 | -342980 | -19.4%（標本不足） | 364560 | 178.61 | -0.109 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v2 | S4_trio_leverage | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v2 | S5_adaptive_allocator | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v3 | S1_equal_5types | 177 | 0.0% | 63.8% | 36.7% | 1770000 | 1200 | 1359270 | -409530 | -23.2%（標本不足） | 423510 | 104.94 | -0.221 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v3 | S2_core_low_variance | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v3 | S3_quinella_wide_focus | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v3 | S4_trio_leverage | 177 | 0.0% | 63.8% | 30.5% | 1770000 | 0 | 1333900 | -436100 | -24.6%（標本不足） | 459700 | 86.10 | -0.286 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v3 | S5_adaptive_allocator | 177 | 0.0% | 57.6% | 31.1% | 1770000 | 2500 | 1384820 | -382680 | -21.7%（標本不足） | 413590 | 176.79 | -0.123 |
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
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v2 | S2_core_low_variance | 177 | 0.0% | 54.2% | 30.5% | 1770000 | 1500 | 1297450 | -471050 | -26.6%（標本不足） | 489450 | 126.71 | -0.209 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v2 | S3_quinella_wide_focus | 177 | 0.0% | 41.8% | 27.1% | 1770000 | 6200 | 1534610 | -229190 | -13.0%（標本不足） | 590450 | 370.71 | -0.034 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v2 | S4_trio_leverage | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v2 | S5_adaptive_allocator | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v3 | S1_equal_5types | 177 | 0.0% | 54.2% | 37.3% | 1770000 | 2800 | 1355360 | -411840 | -23.3%（標本不足） | 488800 | 200.35 | -0.115 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v3 | S2_core_low_variance | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v3 | S3_quinella_wide_focus | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v3 | S4_trio_leverage | 177 | 0.0% | 54.2% | 30.5% | 1770000 | 1000 | 1347500 | -421500 | -23.8%（標本不足） | 436300 | 151.03 | -0.156 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v3 | S5_adaptive_allocator | 177 | 0.0% | 45.2% | 25.4% | 1770000 | 4900 | 1351070 | -414030 | -23.5%（標本不足） | 420190 | 188.43 | -0.114 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v2 | S1_equal_5types | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v2 | S2_core_low_variance | 177 | 0.0% | 63.8% | 31.1% | 1770000 | 0 | 1311150 | -458850 | -25.9%（標本不足） | 472950 | 72.93 | -0.355 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v2 | S3_quinella_wide_focus | 177 | 0.0% | 57.1% | 27.7% | 1770000 | 4900 | 1422120 | -342980 | -19.4%（標本不足） | 364560 | 178.61 | -0.109 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v2 | S4_trio_leverage | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v2 | S5_adaptive_allocator | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v3 | S1_equal_5types | 177 | 0.0% | 63.8% | 36.7% | 1770000 | 1200 | 1359270 | -409530 | -23.2%（標本不足） | 423510 | 104.94 | -0.221 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v3 | S2_core_low_variance | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v3 | S3_quinella_wide_focus | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v3 | S4_trio_leverage | 177 | 0.0% | 63.8% | 30.5% | 1770000 | 0 | 1333900 | -436100 | -24.6%（標本不足） | 459700 | 86.10 | -0.286 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v3 | S5_adaptive_allocator | 177 | 0.0% | 57.6% | 31.1% | 1770000 | 2500 | 1384820 | -382680 | -21.7%（標本不足） | 413590 | 176.79 | -0.123 |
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
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v2 | S2_core_low_variance | 177 | 0.0% | 54.2% | 30.5% | 1770000 | 1500 | 1297450 | -471050 | -26.6%（標本不足） | 489450 | 126.71 | -0.209 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v2 | S3_quinella_wide_focus | 177 | 0.0% | 41.8% | 27.1% | 1770000 | 6200 | 1534610 | -229190 | -13.0%（標本不足） | 590450 | 370.71 | -0.034 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v2 | S4_trio_leverage | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v2 | S5_adaptive_allocator | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v3 | S1_equal_5types | 177 | 0.0% | 54.2% | 37.3% | 1770000 | 2800 | 1355360 | -411840 | -23.3%（標本不足） | 488800 | 200.35 | -0.115 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v3 | S2_core_low_variance | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v3 | S3_quinella_wide_focus | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v3 | S4_trio_leverage | 177 | 0.0% | 54.2% | 30.5% | 1770000 | 1000 | 1347500 | -421500 | -23.8%（標本不足） | 436300 | 151.03 | -0.156 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v3 | S5_adaptive_allocator | 177 | 0.0% | 45.2% | 25.4% | 1770000 | 4900 | 1351070 | -414030 | -23.5%（標本不足） | 420190 | 188.43 | -0.114 |
| JRA | shadow | race_relative_calibrated_v4 | win_odds_equalized_v1 | S6_equalized_win | 23 | 0.0% | 52.2% | 17.4% | 230000 | 0 | 238650 | 8650 | 3.8%（標本不足） | 70240 | 176.74 | 0.021 |
| NAR | baseline | race_relative_calibrated_v4 | win_odds_equalized_v1 | S6_equalized_win | 159 | 0.0% | 83.6% | 62.9% | 1590000 | 0 | 1132740 | -457260 | -28.8%（標本不足） | 461540 | 49.98 | -0.575 |
| NAR | shadow | race_relative_calibrated_v4 | win_odds_equalized_v1 | S6_equalized_win | 316 | 0.0% | 82.3% | 59.5% | 3160000 | 55200 | 2478050 | -626750 | -20.2%（-29.4%〜-9.6%） | 722020 | 84.72 | -0.240 |
| NAR | shadow | strong_logistic_c010_v2 | win_odds_equalized_v1 | S6_equalized_win | 159 | 0.0% | 73.6% | 45.3% | 1590000 | 1000 | 1180910 | -408090 | -25.7%（標本不足） | 417280 | 69.37 | -0.369 |
| TOTAL | baseline | race_relative_calibrated_v4 | win_odds_equalized_v1 | S6_equalized_win | 159 | 0.0% | 83.6% | 62.9% | 1590000 | 0 | 1132740 | -457260 | -28.8%（標本不足） | 461540 | 49.98 | -0.575 |
| TOTAL | shadow | race_relative_calibrated_v4 | win_odds_equalized_v1 | S6_equalized_win | 339 | 0.0% | 80.2% | 56.6% | 3390000 | 55200 | 2716700 | -618100 | -18.5%（-28.0%〜-8.0%） | 722020 | 93.72 | -0.199 |
| TOTAL | shadow | strong_logistic_c010_v2 | win_odds_equalized_v1 | S6_equalized_win | 159 | 0.0% | 73.6% | 45.3% | 1590000 | 1000 | 1180910 | -408090 | -25.7%（標本不足） | 417280 | 69.37 | -0.369 |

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
| NAR | baseline | race_relative_calibrated_v4 | 複勝 | 177 | 111 | 62.7% | 17700 | 0 | 13440 | -4260 | -24.1% | 4290 |
| NAR | baseline | race_relative_calibrated_v4 | 馬連 | 177 | 68 | 38.4% | 53100 | 200 | 47590 | -5310 | -10.0% | 8770 |
| NAR | baseline | race_relative_calibrated_v4 | 三連複 | 177 | 46 | 26.0% | 53100 | 300 | 31170 | -21630 | -41.0% | 26720 |
| NAR | baseline | race_relative_calibrated_v4 | ワイド | 177 | 89 | 50.3% | 35400 | 0 | 25450 | -9950 | -28.1% | 10470 |
| NAR | baseline | race_relative_calibrated_v4 | 単勝 | 177 | 57 | 32.2% | 17700 | 0 | 12870 | -4830 | -27.3% | 5580 |
| NAR | shadow | race_relative_calibrated_v4 | 複勝 | 369 | 213 | 59.5% | 36900 | 1100 | 29180 | -6620 | -18.5% | 7560 |
| NAR | shadow | race_relative_calibrated_v4 | 馬連 | 369 | 101 | 28.2% | 110700 | 3500 | 59990 | -47210 | -44.0% | 50860 |
| NAR | shadow | race_relative_calibrated_v4 | 三連複 | 369 | 65 | 18.2% | 110700 | 3800 | 61390 | -45510 | -42.6% | 45510 |
| NAR | shadow | race_relative_calibrated_v4 | ワイド | 369 | 146 | 40.8% | 73800 | 2300 | 52300 | -19200 | -26.9% | 22510 |
| NAR | shadow | race_relative_calibrated_v4 | 単勝 | 369 | 108 | 30.2% | 36900 | 1100 | 20830 | -14970 | -41.8% | 15140 |
| NAR | shadow | strong_logistic_c010_v2 | 複勝 | 177 | 94 | 53.1% | 17700 | 0 | 15430 | -2270 | -12.8% | 2860 |
| NAR | shadow | strong_logistic_c010_v2 | 馬連 | 177 | 38 | 21.5% | 53100 | 200 | 54210 | 1310 | 2.5% | 23080 |
| NAR | shadow | strong_logistic_c010_v2 | 三連複 | 177 | 25 | 14.1% | 53100 | 400 | 35070 | -17630 | -33.5% | 17910 |
| NAR | shadow | strong_logistic_c010_v2 | ワイド | 177 | 59 | 33.3% | 35400 | 100 | 24050 | -11250 | -31.9% | 11250 |
| NAR | shadow | strong_logistic_c010_v2 | 単勝 | 177 | 32 | 18.1% | 17700 | 0 | 8260 | -9440 | -53.3% | 10500 |
| TOTAL | baseline | race_relative_calibrated_v4 | 複勝 | 177 | 111 | 62.7% | 17700 | 0 | 13440 | -4260 | -24.1% | 4290 |
| TOTAL | baseline | race_relative_calibrated_v4 | 馬連 | 177 | 68 | 38.4% | 53100 | 200 | 47590 | -5310 | -10.0% | 8770 |
| TOTAL | baseline | race_relative_calibrated_v4 | 三連複 | 177 | 46 | 26.0% | 53100 | 300 | 31170 | -21630 | -41.0% | 26720 |
| TOTAL | baseline | race_relative_calibrated_v4 | ワイド | 177 | 89 | 50.3% | 35400 | 0 | 25450 | -9950 | -28.1% | 10470 |
| TOTAL | baseline | race_relative_calibrated_v4 | 単勝 | 177 | 57 | 32.2% | 17700 | 0 | 12870 | -4830 | -27.3% | 5580 |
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
| TOTAL | shadow | strong_logistic_c010_v2 | 複勝 | 177 | 94 | 53.1% | 17700 | 0 | 15430 | -2270 | -12.8% | 2860 |
| TOTAL | shadow | strong_logistic_c010_v2 | 馬連 | 177 | 38 | 21.5% | 53100 | 200 | 54210 | 1310 | 2.5% | 23080 |
| TOTAL | shadow | strong_logistic_c010_v2 | 三連複 | 177 | 25 | 14.1% | 53100 | 400 | 35070 | -17630 | -33.5% | 17910 |
| TOTAL | shadow | strong_logistic_c010_v2 | ワイド | 177 | 59 | 33.3% | 35400 | 100 | 24050 | -11250 | -31.9% | 11250 |
| TOTAL | shadow | strong_logistic_c010_v2 | 単勝 | 177 | 32 | 18.1% | 17700 | 0 | 8260 | -9440 | -53.3% | 10500 |

## 直近の精算（20レースまで）

| 発走 | レース | モデル | 戦略 | 印 | 確定上位 | 的中券種 | 投資 | 返還 | 払戻 | 純損益 |
|---|---|---|---|---|---|---|---|---|---|---|
| 12-20 20:50 | NAR nar-20261220-31-11 | race_relative_calibrated_v4 | S1_equal_5types | ◎9 ヴァリアントマーチ 28.6% / ○1 プリティスーチャン 15.1% / ▲8 チョットヤバイヨネ 11.3% / △5 コスモアミュレット 8.1% / ★3 ミアソレイユ 7.9% | 1着:7番／2着:4番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 20:50 | NAR nar-20261220-31-11 | race_relative_calibrated_v4 | S2_core_low_variance | ◎9 ヴァリアントマーチ 28.6% / ○1 プリティスーチャン 15.1% / ▲8 チョットヤバイヨネ 11.3% / △5 コスモアミュレット 8.1% / ★3 ミアソレイユ 7.9% | 1着:7番／2着:4番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 20:50 | NAR nar-20261220-31-11 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎9 ヴァリアントマーチ 28.6% / ○1 プリティスーチャン 15.1% / ▲8 チョットヤバイヨネ 11.3% / △5 コスモアミュレット 8.1% / ★3 ミアソレイユ 7.9% | 1着:7番／2着:4番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 20:50 | NAR nar-20261220-31-11 | race_relative_calibrated_v4 | S4_trio_leverage | ◎9 ヴァリアントマーチ 28.6% / ○1 プリティスーチャン 15.1% / ▲8 チョットヤバイヨネ 11.3% / △5 コスモアミュレット 8.1% / ★3 ミアソレイユ 7.9% | 1着:7番／2着:4番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 20:50 | NAR nar-20261220-31-11 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎9 ヴァリアントマーチ 28.6% / ○1 プリティスーチャン 15.1% / ▲8 チョットヤバイヨネ 11.3% / △5 コスモアミュレット 8.1% / ★3 ミアソレイユ 7.9% | 1着:7番／2着:4番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 20:50 | NAR nar-20261220-31-11 | race_relative_calibrated_v4 | S6_equalized_win | ◎9 ヴァリアントマーチ 28.6% / ○1 プリティスーチャン 15.1% / ▲8 チョットヤバイヨネ 11.3% / △5 コスモアミュレット 8.1% / ★3 ミアソレイユ 7.9% | 1着:7番／2着:4番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 20:50 | NAR nar-20261220-31-11 | strong_logistic_c010_v2 | S1_equal_5types | ◎8 チョットヤバイヨネ 21.1% / ○5 コスモアミュレット 14.6% / ▲3 ミアソレイユ 10.0% / △9 ヴァリアントマーチ 9.7% / ★1 プリティスーチャン 9.2% | 1着:7番／2着:4番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 20:50 | NAR nar-20261220-31-11 | strong_logistic_c010_v2 | S2_core_low_variance | ◎8 チョットヤバイヨネ 21.1% / ○5 コスモアミュレット 14.6% / ▲3 ミアソレイユ 10.0% / △9 ヴァリアントマーチ 9.7% / ★1 プリティスーチャン 9.2% | 1着:7番／2着:4番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 20:50 | NAR nar-20261220-31-11 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎8 チョットヤバイヨネ 21.1% / ○5 コスモアミュレット 14.6% / ▲3 ミアソレイユ 10.0% / △9 ヴァリアントマーチ 9.7% / ★1 プリティスーチャン 9.2% | 1着:7番／2着:4番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 20:50 | NAR nar-20261220-31-11 | strong_logistic_c010_v2 | S4_trio_leverage | ◎8 チョットヤバイヨネ 21.1% / ○5 コスモアミュレット 14.6% / ▲3 ミアソレイユ 10.0% / △9 ヴァリアントマーチ 9.7% / ★1 プリティスーチャン 9.2% | 1着:7番／2着:4番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 20:50 | NAR nar-20261220-31-11 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎8 チョットヤバイヨネ 21.1% / ○5 コスモアミュレット 14.6% / ▲3 ミアソレイユ 10.0% / △9 ヴァリアントマーチ 9.7% / ★1 プリティスーチャン 9.2% | 1着:7番／2着:4番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 20:50 | NAR nar-20261220-31-11 | strong_logistic_c010_v2 | S6_equalized_win | ◎8 チョットヤバイヨネ 21.1% / ○5 コスモアミュレット 14.6% / ▲3 ミアソレイユ 10.0% / △9 ヴァリアントマーチ 9.7% / ★1 プリティスーチャン 9.2% | 1着:7番／2着:4番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 20:40 | NAR nar-20261220-32-11 | race_relative_calibrated_v4 | S1_equal_5types | ◎12 アリーワーク 13.0% / ○9 テイエムスワーブ 11.2% / ▲2 エイシンコラソン 10.4% / △1 ビーチボール 8.4% / ★6 レッドファイブ 7.9% | 1着:5番／2着:9番／3着:14番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 20:40 | NAR nar-20261220-32-11 | race_relative_calibrated_v4 | S2_core_low_variance | ◎12 アリーワーク 13.0% / ○9 テイエムスワーブ 11.2% / ▲2 エイシンコラソン 10.4% / △1 ビーチボール 8.4% / ★6 レッドファイブ 7.9% | 1着:5番／2着:9番／3着:14番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 20:40 | NAR nar-20261220-32-11 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎12 アリーワーク 13.0% / ○9 テイエムスワーブ 11.2% / ▲2 エイシンコラソン 10.4% / △1 ビーチボール 8.4% / ★6 レッドファイブ 7.9% | 1着:5番／2着:9番／3着:14番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 20:40 | NAR nar-20261220-32-11 | race_relative_calibrated_v4 | S4_trio_leverage | ◎12 アリーワーク 13.0% / ○9 テイエムスワーブ 11.2% / ▲2 エイシンコラソン 10.4% / △1 ビーチボール 8.4% / ★6 レッドファイブ 7.9% | 1着:5番／2着:9番／3着:14番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 20:40 | NAR nar-20261220-32-11 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎12 アリーワーク 13.0% / ○9 テイエムスワーブ 11.2% / ▲2 エイシンコラソン 10.4% / △1 ビーチボール 8.4% / ★6 レッドファイブ 7.9% | 1着:5番／2着:9番／3着:14番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 20:40 | NAR nar-20261220-32-11 | race_relative_calibrated_v4 | S6_equalized_win | ◎12 アリーワーク 13.0% / ○9 テイエムスワーブ 11.2% / ▲2 エイシンコラソン 10.4% / △1 ビーチボール 8.4% / ★6 レッドファイブ 7.9% | 1着:5番／2着:9番／3着:14番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 20:40 | NAR nar-20261220-32-11 | strong_logistic_c010_v2 | S1_equal_5types | ◎5 ウメボシ 15.0% / ○12 アリーワーク 9.8% / ▲6 レッドファイブ 9.0% / △9 テイエムスワーブ 8.8% / ★8 ジーティーカメリア 7.8% | 1着:5番／2着:9番／3着:14番 | 単勝／複勝／馬連 | 10000 | 0 | 57360 | 47360 |
| 12-20 20:40 | NAR nar-20261220-32-11 | strong_logistic_c010_v2 | S2_core_low_variance | ◎5 ウメボシ 15.0% / ○12 アリーワーク 9.8% / ▲6 レッドファイブ 9.0% / △9 テイエムスワーブ 8.8% / ★8 ジーティーカメリア 7.8% | 1着:5番／2着:9番／3着:14番 | 複勝／単勝 | 10000 | 0 | 38400 | 28400 |
| 12-20 20:40 | NAR nar-20261220-32-11 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎5 ウメボシ 15.0% / ○12 アリーワーク 9.8% / ▲6 レッドファイブ 9.0% / △9 テイエムスワーブ 8.8% / ★8 ジーティーカメリア 7.8% | 1着:5番／2着:9番／3着:14番 | 馬連／ワイド | 10000 | 0 | 90120 | 80120 |
| 12-20 20:40 | NAR nar-20261220-32-11 | strong_logistic_c010_v2 | S4_trio_leverage | ◎5 ウメボシ 15.0% / ○12 アリーワーク 9.8% / ▲6 レッドファイブ 9.0% / △9 テイエムスワーブ 8.8% / ★8 ジーティーカメリア 7.8% | 1着:5番／2着:9番／3着:14番 | 単勝／複勝 | 10000 | 0 | 34800 | 24800 |
| 12-20 20:40 | NAR nar-20261220-32-11 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎5 ウメボシ 15.0% / ○12 アリーワーク 9.8% / ▲6 レッドファイブ 9.0% / △9 テイエムスワーブ 8.8% / ★8 ジーティーカメリア 7.8% | 1着:5番／2着:9番／3着:14番 | 馬連 | 10000 | 0 | 26160 | 16160 |
| 12-20 20:40 | NAR nar-20261220-32-11 | strong_logistic_c010_v2 | S6_equalized_win | ◎5 ウメボシ 15.0% / ○12 アリーワーク 9.8% / ▲6 レッドファイブ 9.0% / △9 テイエムスワーブ 8.8% / ★8 ジーティーカメリア 7.8% | 1着:5番／2着:9番／3着:14番 | 単勝 | 10000 | 0 | 22440 | 12440 |
| 12-20 20:20 | NAR nar-20261220-31-10 | race_relative_calibrated_v4 | S1_equal_5types | ◎4 ライトニングゼウス 35.6% / ○3 ジュゲムーン 16.0% / ▲9 ゴーマックス 10.8% / △5 フクノユリディズ 10.5% / ★7 モズリッキー 7.2% | 1着:5番／2着:7番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 20:20 | NAR nar-20261220-31-10 | race_relative_calibrated_v4 | S2_core_low_variance | ◎4 ライトニングゼウス 35.6% / ○3 ジュゲムーン 16.0% / ▲9 ゴーマックス 10.8% / △5 フクノユリディズ 10.5% / ★7 モズリッキー 7.2% | 1着:5番／2着:7番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 20:20 | NAR nar-20261220-31-10 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎4 ライトニングゼウス 35.6% / ○3 ジュゲムーン 16.0% / ▲9 ゴーマックス 10.8% / △5 フクノユリディズ 10.5% / ★7 モズリッキー 7.2% | 1着:5番／2着:7番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 20:20 | NAR nar-20261220-31-10 | race_relative_calibrated_v4 | S4_trio_leverage | ◎4 ライトニングゼウス 35.6% / ○3 ジュゲムーン 16.0% / ▲9 ゴーマックス 10.8% / △5 フクノユリディズ 10.5% / ★7 モズリッキー 7.2% | 1着:5番／2着:7番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 20:20 | NAR nar-20261220-31-10 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎4 ライトニングゼウス 35.6% / ○3 ジュゲムーン 16.0% / ▲9 ゴーマックス 10.8% / △5 フクノユリディズ 10.5% / ★7 モズリッキー 7.2% | 1着:5番／2着:7番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 20:20 | NAR nar-20261220-31-10 | strong_logistic_c010_v2 | S1_equal_5types | ◎9 ゴーマックス 19.0% / ○4 ライトニングゼウス 14.8% / ▲3 ジュゲムーン 13.5% / △5 フクノユリディズ 10.9% / ★7 モズリッキー 9.0% | 1着:5番／2着:7番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 20:20 | NAR nar-20261220-31-10 | strong_logistic_c010_v2 | S2_core_low_variance | ◎9 ゴーマックス 19.0% / ○4 ライトニングゼウス 14.8% / ▲3 ジュゲムーン 13.5% / △5 フクノユリディズ 10.9% / ★7 モズリッキー 9.0% | 1着:5番／2着:7番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 20:20 | NAR nar-20261220-31-10 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎9 ゴーマックス 19.0% / ○4 ライトニングゼウス 14.8% / ▲3 ジュゲムーン 13.5% / △5 フクノユリディズ 10.9% / ★7 モズリッキー 9.0% | 1着:5番／2着:7番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 20:20 | NAR nar-20261220-31-10 | strong_logistic_c010_v2 | S4_trio_leverage | ◎9 ゴーマックス 19.0% / ○4 ライトニングゼウス 14.8% / ▲3 ジュゲムーン 13.5% / △5 フクノユリディズ 10.9% / ★7 モズリッキー 9.0% | 1着:5番／2着:7番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 20:20 | NAR nar-20261220-31-10 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎9 ゴーマックス 19.0% / ○4 ライトニングゼウス 14.8% / ▲3 ジュゲムーン 13.5% / △5 フクノユリディズ 10.9% / ★7 モズリッキー 9.0% | 1着:5番／2着:7番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 20:10 | NAR nar-20261220-32-10 | race_relative_calibrated_v4 | S1_equal_5types | ◎2 ウイントールキン 55.7% / ○7 ヤマニンレセディ 20.5% / ▲11 ダバイシュクレ 8.1% / △4 ソイジャガー 5.7% / ★9 ミッキースピナッチ 2.3% | 1着:2番／2着:11番／3着:8番 | 単勝／複勝／馬連／ワイド | 10000 | 0 | 16960 | 6960 |
| 12-20 20:10 | NAR nar-20261220-32-10 | race_relative_calibrated_v4 | S2_core_low_variance | ◎2 ウイントールキン 55.7% / ○7 ヤマニンレセディ 20.5% / ▲11 ダバイシュクレ 8.1% / △4 ソイジャガー 5.7% / ★9 ミッキースピナッチ 2.3% | 1着:2番／2着:11番／3着:8番 | 複勝／単勝／ワイド | 10000 | 0 | 15500 | 5500 |
| 12-20 20:10 | NAR nar-20261220-32-10 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎2 ウイントールキン 55.7% / ○7 ヤマニンレセディ 20.5% / ▲11 ダバイシュクレ 8.1% / △4 ソイジャガー 5.7% / ★9 ミッキースピナッチ 2.3% | 1着:2番／2着:11番／3着:8番 | 馬連／ワイド | 10000 | 0 | 9980 | -20 |
| 12-20 20:10 | NAR nar-20261220-32-10 | race_relative_calibrated_v4 | S4_trio_leverage | ◎2 ウイントールキン 55.7% / ○7 ヤマニンレセディ 20.5% / ▲11 ダバイシュクレ 8.1% / △4 ソイジャガー 5.7% / ★9 ミッキースピナッチ 2.3% | 1着:2番／2着:11番／3着:8番 | 単勝／複勝／ワイド | 10000 | 0 | 12800 | 2800 |
| 12-20 20:10 | NAR nar-20261220-32-10 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎2 ウイントールキン 55.7% / ○7 ヤマニンレセディ 20.5% / ▲11 ダバイシュクレ 8.1% / △4 ソイジャガー 5.7% / ★9 ミッキースピナッチ 2.3% | 1着:2番／2着:11番／3着:8番 | 単勝／馬連／複勝 | 10000 | 0 | 18660 | 8660 |
| 12-20 20:10 | NAR nar-20261220-32-10 | race_relative_calibrated_v4 | S6_equalized_win | ◎2 ウイントールキン 55.7% / ○7 ヤマニンレセディ 20.5% / ▲11 ダバイシュクレ 8.1% / △4 ソイジャガー 5.7% / ★9 ミッキースピナッチ 2.3% | 1着:2番／2着:11番／3着:8番 | 単勝 | 10000 | 0 | 6000 | -4000 |
| 12-20 20:10 | NAR nar-20261220-32-10 | strong_logistic_c010_v2 | S1_equal_5types | ◎4 ソイジャガー 19.4% / ○2 ウイントールキン 17.1% / ▲7 ヤマニンレセディ 15.2% / △11 ダバイシュクレ 11.9% / ★6 キトーウィン 9.8% | 1着:2番／2着:11番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 20:10 | NAR nar-20261220-32-10 | strong_logistic_c010_v2 | S2_core_low_variance | ◎4 ソイジャガー 19.4% / ○2 ウイントールキン 17.1% / ▲7 ヤマニンレセディ 15.2% / △11 ダバイシュクレ 11.9% / ★6 キトーウィン 9.8% | 1着:2番／2着:11番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 20:10 | NAR nar-20261220-32-10 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎4 ソイジャガー 19.4% / ○2 ウイントールキン 17.1% / ▲7 ヤマニンレセディ 15.2% / △11 ダバイシュクレ 11.9% / ★6 キトーウィン 9.8% | 1着:2番／2着:11番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 20:10 | NAR nar-20261220-32-10 | strong_logistic_c010_v2 | S4_trio_leverage | ◎4 ソイジャガー 19.4% / ○2 ウイントールキン 17.1% / ▲7 ヤマニンレセディ 15.2% / △11 ダバイシュクレ 11.9% / ★6 キトーウィン 9.8% | 1着:2番／2着:11番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 20:10 | NAR nar-20261220-32-10 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎4 ソイジャガー 19.4% / ○2 ウイントールキン 17.1% / ▲7 ヤマニンレセディ 15.2% / △11 ダバイシュクレ 11.9% / ★6 キトーウィン 9.8% | 1着:2番／2着:11番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 20:10 | NAR nar-20261220-32-10 | strong_logistic_c010_v2 | S6_equalized_win | ◎4 ソイジャガー 19.4% / ○2 ウイントールキン 17.1% / ▲7 ヤマニンレセディ 15.2% / △11 ダバイシュクレ 11.9% / ★6 キトーウィン 9.8% | 1着:2番／2着:11番／3着:8番 | 単勝 | 10000 | 0 | 5760 | -4240 |
| 12-20 19:50 | NAR nar-20261220-31-09 | race_relative_calibrated_v4 | S1_equal_5types | ◎8 ビステル 28.7% / ○7 ミズワリヲクダサイ 18.9% / ▲1 エナジーポコアポコ 17.8% / △6 メイショウヒューマ 10.2% / ★2 プレイサーゴールド 9.2% | 1着:2番／2着:3番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 19:50 | NAR nar-20261220-31-09 | race_relative_calibrated_v4 | S2_core_low_variance | ◎8 ビステル 28.7% / ○7 ミズワリヲクダサイ 18.9% / ▲1 エナジーポコアポコ 17.8% / △6 メイショウヒューマ 10.2% / ★2 プレイサーゴールド 9.2% | 1着:2番／2着:3番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 19:50 | NAR nar-20261220-31-09 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎8 ビステル 28.7% / ○7 ミズワリヲクダサイ 18.9% / ▲1 エナジーポコアポコ 17.8% / △6 メイショウヒューマ 10.2% / ★2 プレイサーゴールド 9.2% | 1着:2番／2着:3番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 19:50 | NAR nar-20261220-31-09 | race_relative_calibrated_v4 | S4_trio_leverage | ◎8 ビステル 28.7% / ○7 ミズワリヲクダサイ 18.9% / ▲1 エナジーポコアポコ 17.8% / △6 メイショウヒューマ 10.2% / ★2 プレイサーゴールド 9.2% | 1着:2番／2着:3番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 19:50 | NAR nar-20261220-31-09 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎8 ビステル 28.7% / ○7 ミズワリヲクダサイ 18.9% / ▲1 エナジーポコアポコ 17.8% / △6 メイショウヒューマ 10.2% / ★2 プレイサーゴールド 9.2% | 1着:2番／2着:3番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 19:50 | NAR nar-20261220-31-09 | race_relative_calibrated_v4 | S6_equalized_win | ◎8 ビステル 28.7% / ○7 ミズワリヲクダサイ 18.9% / ▲1 エナジーポコアポコ 17.8% / △6 メイショウヒューマ 10.2% / ★2 プレイサーゴールド 9.2% | 1着:2番／2着:3番／3着:5番 | 単勝 | 10000 | 0 | 7050 | -2950 |
| 12-20 19:50 | NAR nar-20261220-31-09 | strong_logistic_c010_v2 | S1_equal_5types | ◎8 ビステル 22.3% / ○6 メイショウヒューマ 19.6% / ▲3 サンダーゼウス 13.0% / △7 ミズワリヲクダサイ 12.7% / ★1 エナジーポコアポコ 11.1% | 1着:2番／2着:3番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 19:50 | NAR nar-20261220-31-09 | strong_logistic_c010_v2 | S2_core_low_variance | ◎8 ビステル 22.3% / ○6 メイショウヒューマ 19.6% / ▲3 サンダーゼウス 13.0% / △7 ミズワリヲクダサイ 12.7% / ★1 エナジーポコアポコ 11.1% | 1着:2番／2着:3番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 19:50 | NAR nar-20261220-31-09 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎8 ビステル 22.3% / ○6 メイショウヒューマ 19.6% / ▲3 サンダーゼウス 13.0% / △7 ミズワリヲクダサイ 12.7% / ★1 エナジーポコアポコ 11.1% | 1着:2番／2着:3番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 19:50 | NAR nar-20261220-31-09 | strong_logistic_c010_v2 | S4_trio_leverage | ◎8 ビステル 22.3% / ○6 メイショウヒューマ 19.6% / ▲3 サンダーゼウス 13.0% / △7 ミズワリヲクダサイ 12.7% / ★1 エナジーポコアポコ 11.1% | 1着:2番／2着:3番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 19:50 | NAR nar-20261220-31-09 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎8 ビステル 22.3% / ○6 メイショウヒューマ 19.6% / ▲3 サンダーゼウス 13.0% / △7 ミズワリヲクダサイ 12.7% / ★1 エナジーポコアポコ 11.1% | 1着:2番／2着:3番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 19:50 | NAR nar-20261220-31-09 | strong_logistic_c010_v2 | S6_equalized_win | ◎8 ビステル 22.3% / ○6 メイショウヒューマ 19.6% / ▲3 サンダーゼウス 13.0% / △7 ミズワリヲクダサイ 12.7% / ★1 エナジーポコアポコ 11.1% | 1着:2番／2着:3番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 19:40 | NAR nar-20261220-32-09 | race_relative_calibrated_v4 | S1_equal_5types | ◎8 グランワールド 50.6% / ○5 チカマヨルキーナ 21.0% / ▲1 オールズフェア 5.4% / △3 ラグアイリータ 4.7% / ★2 ヒーローエフエー 4.5% | 1着:5番／2着:8番／3着:7番 | 複勝／馬連／ワイド | 10000 | 0 | 6170 | -3830 |
| 12-20 19:40 | NAR nar-20261220-32-09 | race_relative_calibrated_v4 | S2_core_low_variance | ◎8 グランワールド 50.6% / ○5 チカマヨルキーナ 21.0% / ▲1 オールズフェア 5.4% / △3 ラグアイリータ 4.7% / ★2 ヒーローエフエー 4.5% | 1着:5番／2着:8番／3着:7番 | 複勝／ワイド | 10000 | 0 | 7800 | -2200 |
| 12-20 19:40 | NAR nar-20261220-32-09 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎8 グランワールド 50.6% / ○5 チカマヨルキーナ 21.0% / ▲1 オールズフェア 5.4% / △3 ラグアイリータ 4.7% / ★2 ヒーローエフエー 4.5% | 1着:5番／2着:8番／3着:7番 | 馬連／ワイド | 10000 | 0 | 7290 | -2710 |
| 12-20 19:40 | NAR nar-20261220-32-09 | race_relative_calibrated_v4 | S4_trio_leverage | ◎8 グランワールド 50.6% / ○5 チカマヨルキーナ 21.0% / ▲1 オールズフェア 5.4% / △3 ラグアイリータ 4.7% / ★2 ヒーローエフエー 4.5% | 1着:5番／2着:8番／3着:7番 | 複勝／ワイド | 10000 | 0 | 8400 | -1600 |
| 12-20 19:40 | NAR nar-20261220-32-09 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎8 グランワールド 50.6% / ○5 チカマヨルキーナ 21.0% / ▲1 オールズフェア 5.4% / △3 ラグアイリータ 4.7% / ★2 ヒーローエフエー 4.5% | 1着:5番／2着:8番／3着:7番 | 馬連／複勝 | 10000 | 0 | 4710 | -5290 |
| 12-20 19:40 | NAR nar-20261220-32-09 | race_relative_calibrated_v4 | S6_equalized_win | ◎8 グランワールド 50.6% / ○5 チカマヨルキーナ 21.0% / ▲1 オールズフェア 5.4% / △3 ラグアイリータ 4.7% / ★2 ヒーローエフエー 4.5% | 1着:5番／2着:8番／3着:7番 | 単勝 | 10000 | 0 | 6560 | -3440 |
| 12-20 19:40 | NAR nar-20261220-32-09 | strong_logistic_c010_v2 | S1_equal_5types | ◎8 グランワールド 21.9% / ○5 チカマヨルキーナ 11.9% / ▲9 ベラジオボッキーニ 11.0% / △1 オールズフェア 10.8% / ★4 フリューゲル 9.4% | 1着:5番／2着:8番／3着:7番 | 複勝／馬連／ワイド | 10000 | 0 | 6170 | -3830 |
| 12-20 19:40 | NAR nar-20261220-32-09 | strong_logistic_c010_v2 | S2_core_low_variance | ◎8 グランワールド 21.9% / ○5 チカマヨルキーナ 11.9% / ▲9 ベラジオボッキーニ 11.0% / △1 オールズフェア 10.8% / ★4 フリューゲル 9.4% | 1着:5番／2着:8番／3着:7番 | 複勝／ワイド | 10000 | 0 | 7800 | -2200 |
| 12-20 19:40 | NAR nar-20261220-32-09 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎8 グランワールド 21.9% / ○5 チカマヨルキーナ 11.9% / ▲9 ベラジオボッキーニ 11.0% / △1 オールズフェア 10.8% / ★4 フリューゲル 9.4% | 1着:5番／2着:8番／3着:7番 | 馬連／ワイド | 10000 | 0 | 4060 | -5940 |
| 12-20 19:40 | NAR nar-20261220-32-09 | strong_logistic_c010_v2 | S4_trio_leverage | ◎8 グランワールド 21.9% / ○5 チカマヨルキーナ 11.9% / ▲9 ベラジオボッキーニ 11.0% / △1 オールズフェア 10.8% / ★4 フリューゲル 9.4% | 1着:5番／2着:8番／3着:7番 | 複勝／ワイド | 10000 | 0 | 8400 | -1600 |
| 12-20 19:40 | NAR nar-20261220-32-09 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎8 グランワールド 21.9% / ○5 チカマヨルキーナ 11.9% / ▲9 ベラジオボッキーニ 11.0% / △1 オールズフェア 10.8% / ★4 フリューゲル 9.4% | 1着:5番／2着:8番／3着:7番 | ワイド／馬連 | 10000 | 0 | 5810 | -4190 |
| 12-20 19:40 | NAR nar-20261220-32-09 | strong_logistic_c010_v2 | S6_equalized_win | ◎8 グランワールド 21.9% / ○5 チカマヨルキーナ 11.9% / ▲9 ベラジオボッキーニ 11.0% / △1 オールズフェア 10.8% / ★4 フリューゲル 9.4% | 1着:5番／2着:8番／3着:7番 | 単勝 | 10000 | 0 | 6560 | -3440 |
| 12-20 19:20 | NAR nar-20261220-31-08 | race_relative_calibrated_v4 | S1_equal_5types | ◎1 クラウンシューター 14.9% / ○5 サーブルミラージュ 14.1% / ▲10 リーチアディール 12.9% / △3 ネオブレイブ 12.8% / ★9 ストーミーデイ 11.5% | 1着:1番／2着:8番／3着:2番 | 単勝／複勝 | 10000 | 0 | 24100 | 14100 |
| 12-20 19:20 | NAR nar-20261220-31-08 | race_relative_calibrated_v4 | S2_core_low_variance | ◎1 クラウンシューター 14.9% / ○5 サーブルミラージュ 14.1% / ▲10 リーチアディール 12.9% / △3 ネオブレイブ 12.8% / ★9 ストーミーデイ 11.5% | 1着:1番／2着:8番／3着:2番 | 複勝／単勝 | 10000 | 0 | 30300 | 20300 |
| 12-20 19:20 | NAR nar-20261220-31-08 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎1 クラウンシューター 14.9% / ○5 サーブルミラージュ 14.1% / ▲10 リーチアディール 12.9% / △3 ネオブレイブ 12.8% / ★9 ストーミーデイ 11.5% | 1着:1番／2着:8番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 19:20 | NAR nar-20261220-31-08 | race_relative_calibrated_v4 | S4_trio_leverage | ◎1 クラウンシューター 14.9% / ○5 サーブルミラージュ 14.1% / ▲10 リーチアディール 12.9% / △3 ネオブレイブ 12.8% / ★9 ストーミーデイ 11.5% | 1着:1番／2着:8番／3着:2番 | 単勝／複勝 | 10000 | 0 | 27200 | 17200 |
| 12-20 19:20 | NAR nar-20261220-31-08 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎1 クラウンシューター 14.9% / ○5 サーブルミラージュ 14.1% / ▲10 リーチアディール 12.9% / △3 ネオブレイブ 12.8% / ★9 ストーミーデイ 11.5% | 1着:1番／2着:8番／3着:2番 | 複勝／単勝 | 10000 | 0 | 26000 | 16000 |
| 12-20 19:20 | NAR nar-20261220-31-08 | race_relative_calibrated_v4 | S6_equalized_win | ◎1 クラウンシューター 14.9% / ○5 サーブルミラージュ 14.1% / ▲10 リーチアディール 12.9% / △3 ネオブレイブ 12.8% / ★9 ストーミーデイ 11.5% | 1着:1番／2着:8番／3着:2番 | 単勝 | 10000 | 0 | 8880 | -1120 |
| 12-20 19:20 | NAR nar-20261220-31-08 | strong_logistic_c010_v2 | S1_equal_5types | ◎1 クラウンシューター 15.2% / ○10 リーチアディール 13.4% / ▲3 ネオブレイブ 10.5% / △8 スピードイエロー 10.4% / ★9 ストーミーデイ 10.0% | 1着:1番／2着:8番／3着:2番 | 単勝／複勝／馬連 | 10000 | 0 | 51280 | 41280 |
| 12-20 19:20 | NAR nar-20261220-31-08 | strong_logistic_c010_v2 | S2_core_low_variance | ◎1 クラウンシューター 15.2% / ○10 リーチアディール 13.4% / ▲3 ネオブレイブ 10.5% / △8 スピードイエロー 10.4% / ★9 ストーミーデイ 10.0% | 1着:1番／2着:8番／3着:2番 | 複勝／単勝 | 10000 | 0 | 30300 | 20300 |
| 12-20 19:20 | NAR nar-20261220-31-08 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎1 クラウンシューター 15.2% / ○10 リーチアディール 13.4% / ▲3 ネオブレイブ 10.5% / △8 スピードイエロー 10.4% / ★9 ストーミーデイ 10.0% | 1着:1番／2着:8番／3着:2番 | 馬連／ワイド | 10000 | 0 | 82260 | 72260 |
| 12-20 19:20 | NAR nar-20261220-31-08 | strong_logistic_c010_v2 | S4_trio_leverage | ◎1 クラウンシューター 15.2% / ○10 リーチアディール 13.4% / ▲3 ネオブレイブ 10.5% / △8 スピードイエロー 10.4% / ★9 ストーミーデイ 10.0% | 1着:1番／2着:8番／3着:2番 | 単勝／複勝 | 10000 | 0 | 27200 | 17200 |
| 12-20 19:20 | NAR nar-20261220-31-08 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎1 クラウンシューター 15.2% / ○10 リーチアディール 13.4% / ▲3 ネオブレイブ 10.5% / △8 スピードイエロー 10.4% / ★9 ストーミーデイ 10.0% | 1着:1番／2着:8番／3着:2番 | 複勝／単勝 | 10000 | 0 | 26000 | 16000 |
| 12-20 19:20 | NAR nar-20261220-31-08 | strong_logistic_c010_v2 | S6_equalized_win | ◎1 クラウンシューター 15.2% / ○10 リーチアディール 13.4% / ▲3 ネオブレイブ 10.5% / △8 スピードイエロー 10.4% / ★9 ストーミーデイ 10.0% | 1着:1番／2着:8番／3着:2番 | 単勝 | 10000 | 0 | 8880 | -1120 |
| 12-20 19:10 | NAR nar-20261220-32-08 | race_relative_calibrated_v4 | S1_equal_5types | ◎8 スターチスブーケ 25.2% / ○11 ヘラクレステソーロ 17.5% / ▲4 シャーマンズケイブ 14.1% / △10 オールニッポン 13.9% / ★5 ダンツアラーム 11.0% | 1着:11番／2着:5番／3着:8番 | 複勝／ワイド | 10000 | 0 | 5100 | -4900 |
| 12-20 19:10 | NAR nar-20261220-32-08 | race_relative_calibrated_v4 | S2_core_low_variance | ◎8 スターチスブーケ 25.2% / ○11 ヘラクレステソーロ 17.5% / ▲4 シャーマンズケイブ 14.1% / △10 オールニッポン 13.9% / ★5 ダンツアラーム 11.0% | 1着:11番／2着:5番／3着:8番 | 複勝／ワイド | 10000 | 0 | 7100 | -2900 |
| 12-20 19:10 | NAR nar-20261220-32-08 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎8 スターチスブーケ 25.2% / ○11 ヘラクレステソーロ 17.5% / ▲4 シャーマンズケイブ 14.1% / △10 オールニッポン 13.9% / ★5 ダンツアラーム 11.0% | 1着:11番／2着:5番／3着:8番 | ワイド | 10000 | 0 | 3220 | -6780 |
| 12-20 19:10 | NAR nar-20261220-32-08 | race_relative_calibrated_v4 | S4_trio_leverage | ◎8 スターチスブーケ 25.2% / ○11 ヘラクレステソーロ 17.5% / ▲4 シャーマンズケイブ 14.1% / △10 オールニッポン 13.9% / ★5 ダンツアラーム 11.0% | 1着:11番／2着:5番／3着:8番 | 複勝／ワイド | 10000 | 0 | 8200 | -1800 |
| 12-20 19:10 | NAR nar-20261220-32-08 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎8 スターチスブーケ 25.2% / ○11 ヘラクレステソーロ 17.5% / ▲4 シャーマンズケイブ 14.1% / △10 オールニッポン 13.9% / ★5 ダンツアラーム 11.0% | 1着:11番／2着:5番／3着:8番 | ワイド | 10000 | 0 | 3220 | -6780 |
| 12-20 19:10 | NAR nar-20261220-32-08 | race_relative_calibrated_v4 | S6_equalized_win | ◎8 スターチスブーケ 25.2% / ○11 ヘラクレステソーロ 17.5% / ▲4 シャーマンズケイブ 14.1% / △10 オールニッポン 13.9% / ★5 ダンツアラーム 11.0% | 1着:11番／2着:5番／3着:8番 | 単勝 | 10000 | 0 | 6970 | -3030 |
| 12-20 19:10 | NAR nar-20261220-32-08 | strong_logistic_c010_v2 | S1_equal_5types | ◎8 スターチスブーケ 17.3% / ○4 シャーマンズケイブ 13.8% / ▲10 オールニッポン 11.4% / △11 ヘラクレステソーロ 11.4% / ★7 シシ 10.8% | 1着:11番／2着:5番／3着:8番 | 複勝 | 10000 | 0 | 3000 | -7000 |
| 12-20 19:10 | NAR nar-20261220-32-08 | strong_logistic_c010_v2 | S2_core_low_variance | ◎8 スターチスブーケ 17.3% / ○4 シャーマンズケイブ 13.8% / ▲10 オールニッポン 11.4% / △11 ヘラクレステソーロ 11.4% / ★7 シシ 10.8% | 1着:11番／2着:5番／3着:8番 | 複勝 | 10000 | 0 | 5000 | -5000 |
| 12-20 19:10 | NAR nar-20261220-32-08 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎8 スターチスブーケ 17.3% / ○4 シャーマンズケイブ 13.8% / ▲10 オールニッポン 11.4% / △11 ヘラクレステソーロ 11.4% / ★7 シシ 10.8% | 1着:11番／2着:5番／3着:8番 | ワイド | 10000 | 0 | 2660 | -7340 |
| 12-20 19:10 | NAR nar-20261220-32-08 | strong_logistic_c010_v2 | S4_trio_leverage | ◎8 スターチスブーケ 17.3% / ○4 シャーマンズケイブ 13.8% / ▲10 オールニッポン 11.4% / △11 ヘラクレステソーロ 11.4% / ★7 シシ 10.8% | 1着:11番／2着:5番／3着:8番 | 複勝 | 10000 | 0 | 4000 | -6000 |
| 12-20 19:10 | NAR nar-20261220-32-08 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎8 スターチスブーケ 17.3% / ○4 シャーマンズケイブ 13.8% / ▲10 オールニッポン 11.4% / △11 ヘラクレステソーロ 11.4% / ★7 シシ 10.8% | 1着:11番／2着:5番／3着:8番 | 複勝 | 10000 | 0 | 6000 | -4000 |
| 12-20 19:10 | NAR nar-20261220-32-08 | strong_logistic_c010_v2 | S6_equalized_win | ◎8 スターチスブーケ 17.3% / ○4 シャーマンズケイブ 13.8% / ▲10 オールニッポン 11.4% / △11 ヘラクレステソーロ 11.4% / ★7 シシ 10.8% | 1着:11番／2着:5番／3着:8番 | 単勝 | 10000 | 0 | 6560 | -3440 |
| 12-20 18:50 | NAR nar-20261220-31-07 | race_relative_calibrated_v4 | S1_equal_5types | ◎7 クスダマ 37.5% / ○5 ベストディシジョン 12.9% / ▲6 ウィズユアドリーム 11.3% / △9 ショウサンキズナ 10.1% / ★2 ブルグミューラー 7.5% | 1着:8番／2着:3番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 18:50 | NAR nar-20261220-31-07 | race_relative_calibrated_v4 | S2_core_low_variance | ◎7 クスダマ 37.5% / ○5 ベストディシジョン 12.9% / ▲6 ウィズユアドリーム 11.3% / △9 ショウサンキズナ 10.1% / ★2 ブルグミューラー 7.5% | 1着:8番／2着:3番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 18:50 | NAR nar-20261220-31-07 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎7 クスダマ 37.5% / ○5 ベストディシジョン 12.9% / ▲6 ウィズユアドリーム 11.3% / △9 ショウサンキズナ 10.1% / ★2 ブルグミューラー 7.5% | 1着:8番／2着:3番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 18:50 | NAR nar-20261220-31-07 | race_relative_calibrated_v4 | S4_trio_leverage | ◎7 クスダマ 37.5% / ○5 ベストディシジョン 12.9% / ▲6 ウィズユアドリーム 11.3% / △9 ショウサンキズナ 10.1% / ★2 ブルグミューラー 7.5% | 1着:8番／2着:3番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 18:50 | NAR nar-20261220-31-07 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎7 クスダマ 37.5% / ○5 ベストディシジョン 12.9% / ▲6 ウィズユアドリーム 11.3% / △9 ショウサンキズナ 10.1% / ★2 ブルグミューラー 7.5% | 1着:8番／2着:3番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 18:50 | NAR nar-20261220-31-07 | race_relative_calibrated_v4 | S6_equalized_win | ◎7 クスダマ 37.5% / ○5 ベストディシジョン 12.9% / ▲6 ウィズユアドリーム 11.3% / △9 ショウサンキズナ 10.1% / ★2 ブルグミューラー 7.5% | 1着:8番／2着:3番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 18:50 | NAR nar-20261220-31-07 | strong_logistic_c010_v2 | S1_equal_5types | ◎5 ベストディシジョン 16.3% / ○9 ショウサンキズナ 13.4% / ▲7 クスダマ 12.9% / △2 ブルグミューラー 12.5% / ★1 ダノンダンサー 10.8% | 1着:8番／2着:3番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 18:50 | NAR nar-20261220-31-07 | strong_logistic_c010_v2 | S2_core_low_variance | ◎5 ベストディシジョン 16.3% / ○9 ショウサンキズナ 13.4% / ▲7 クスダマ 12.9% / △2 ブルグミューラー 12.5% / ★1 ダノンダンサー 10.8% | 1着:8番／2着:3番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 18:50 | NAR nar-20261220-31-07 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎5 ベストディシジョン 16.3% / ○9 ショウサンキズナ 13.4% / ▲7 クスダマ 12.9% / △2 ブルグミューラー 12.5% / ★1 ダノンダンサー 10.8% | 1着:8番／2着:3番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 18:50 | NAR nar-20261220-31-07 | strong_logistic_c010_v2 | S4_trio_leverage | ◎5 ベストディシジョン 16.3% / ○9 ショウサンキズナ 13.4% / ▲7 クスダマ 12.9% / △2 ブルグミューラー 12.5% / ★1 ダノンダンサー 10.8% | 1着:8番／2着:3番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 18:50 | NAR nar-20261220-31-07 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎5 ベストディシジョン 16.3% / ○9 ショウサンキズナ 13.4% / ▲7 クスダマ 12.9% / △2 ブルグミューラー 12.5% / ★1 ダノンダンサー 10.8% | 1着:8番／2着:3番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 18:50 | NAR nar-20261220-31-07 | strong_logistic_c010_v2 | S6_equalized_win | ◎5 ベストディシジョン 16.3% / ○9 ショウサンキズナ 13.4% / ▲7 クスダマ 12.9% / △2 ブルグミューラー 12.5% / ★1 ダノンダンサー 10.8% | 1着:8番／2着:3番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 18:40 | NAR nar-20261220-32-07 | race_relative_calibrated_v4 | S1_equal_5types | ◎3 ミラクルスパート 26.3% / ○11 タマモマリアージュ 14.0% / ▲8 リメンバーシドニー 12.7% / △12 アステリアート 12.5% / ★7 イサゴールド 10.8% | 1着:12番／2着:3番／3着:1番 | 複勝／馬連 | 10000 | 0 | 13680 | 3680 |
| 12-20 18:40 | NAR nar-20261220-32-07 | race_relative_calibrated_v4 | S2_core_low_variance | ◎3 ミラクルスパート 26.3% / ○11 タマモマリアージュ 14.0% / ▲8 リメンバーシドニー 12.7% / △12 アステリアート 12.5% / ★7 イサゴールド 10.8% | 1着:12番／2着:3番／3着:1番 | 複勝 | 10000 | 0 | 9000 | -1000 |
| 12-20 18:40 | NAR nar-20261220-32-07 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎3 ミラクルスパート 26.3% / ○11 タマモマリアージュ 14.0% / ▲8 リメンバーシドニー 12.7% / △12 アステリアート 12.5% / ★7 イサゴールド 10.8% | 1着:12番／2着:3番／3着:1番 | 馬連／ワイド | 10000 | 0 | 26680 | 16680 |
| 12-20 18:40 | NAR nar-20261220-32-07 | race_relative_calibrated_v4 | S4_trio_leverage | ◎3 ミラクルスパート 26.3% / ○11 タマモマリアージュ 14.0% / ▲8 リメンバーシドニー 12.7% / △12 アステリアート 12.5% / ★7 イサゴールド 10.8% | 1着:12番／2着:3番／3着:1番 | 複勝 | 10000 | 0 | 7200 | -2800 |
| 12-20 18:40 | NAR nar-20261220-32-07 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎3 ミラクルスパート 26.3% / ○11 タマモマリアージュ 14.0% / ▲8 リメンバーシドニー 12.7% / △12 アステリアート 12.5% / ★7 イサゴールド 10.8% | 1着:12番／2着:3番／3着:1番 | ワイド／馬連 | 10000 | 0 | 26680 | 16680 |
| 12-20 18:40 | NAR nar-20261220-32-07 | race_relative_calibrated_v4 | S6_equalized_win | ◎3 ミラクルスパート 26.3% / ○11 タマモマリアージュ 14.0% / ▲8 リメンバーシドニー 12.7% / △12 アステリアート 12.5% / ★7 イサゴールド 10.8% | 1着:12番／2着:3番／3着:1番 | 単勝 | 10000 | 0 | 6000 | -4000 |
| 12-20 18:40 | NAR nar-20261220-32-07 | strong_logistic_c010_v2 | S1_equal_5types | ◎3 ミラクルスパート 14.4% / ○12 アステリアート 12.9% / ▲7 イサゴールド 10.6% / △8 リメンバーシドニー 10.2% / ★11 タマモマリアージュ 9.7% | 1着:12番／2着:3番／3着:1番 | 複勝／馬連／ワイド | 10000 | 0 | 21960 | 11960 |
| 12-20 18:40 | NAR nar-20261220-32-07 | strong_logistic_c010_v2 | S2_core_low_variance | ◎3 ミラクルスパート 14.4% / ○12 アステリアート 12.9% / ▲7 イサゴールド 10.6% / △8 リメンバーシドニー 10.2% / ★11 タマモマリアージュ 9.7% | 1着:12番／2着:3番／3着:1番 | 複勝／ワイド | 10000 | 0 | 15900 | 5900 |
| 12-20 18:40 | NAR nar-20261220-32-07 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎3 ミラクルスパート 14.4% / ○12 アステリアート 12.9% / ▲7 イサゴールド 10.6% / △8 リメンバーシドニー 10.2% / ★11 タマモマリアージュ 9.7% | 1着:12番／2着:3番／3着:1番 | 馬連／ワイド | 10000 | 0 | 31280 | 21280 |
| 12-20 18:40 | NAR nar-20261220-32-07 | strong_logistic_c010_v2 | S4_trio_leverage | ◎3 ミラクルスパート 14.4% / ○12 アステリアート 12.9% / ▲7 イサゴールド 10.6% / △8 リメンバーシドニー 10.2% / ★11 タマモマリアージュ 9.7% | 1着:12番／2着:3番／3着:1番 | 複勝／ワイド | 10000 | 0 | 21000 | 11000 |
| 12-20 18:40 | NAR nar-20261220-32-07 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎3 ミラクルスパート 14.4% / ○12 アステリアート 12.9% / ▲7 イサゴールド 10.6% / △8 リメンバーシドニー 10.2% / ★11 タマモマリアージュ 9.7% | 1着:12番／2着:3番／3着:1番 | 複勝／ワイド | 10000 | 0 | 18160 | 8160 |
| 12-20 18:40 | NAR nar-20261220-32-07 | strong_logistic_c010_v2 | S6_equalized_win | ◎3 ミラクルスパート 14.4% / ○12 アステリアート 12.9% / ▲7 イサゴールド 10.6% / △8 リメンバーシドニー 10.2% / ★11 タマモマリアージュ 9.7% | 1着:12番／2着:3番／3着:1番 | 単勝 | 10000 | 0 | 6000 | -4000 |
| 12-20 18:15 | NAR nar-20261220-31-06 | race_relative_calibrated_v4 | S1_equal_5types | ◎8 サンマルパトロール 20.9% / ○9 メイショウジェンマ 20.5% / ▲3 ジーティーオウジャ 18.2% / △10 ケイアイシェルビー 14.5% / ★4 テンカハル 12.6% | 1着:3番／2着:7番／3着:8番 | 複勝／ワイド | 10000 | 0 | 8250 | -1750 |
| 12-20 18:15 | NAR nar-20261220-31-06 | race_relative_calibrated_v4 | S2_core_low_variance | ◎8 サンマルパトロール 20.9% / ○9 メイショウジェンマ 20.5% / ▲3 ジーティーオウジャ 18.2% / △10 ケイアイシェルビー 14.5% / ★4 テンカハル 12.6% | 1着:3番／2着:7番／3着:8番 | 複勝／ワイド | 10000 | 0 | 10850 | 850 |
| 12-20 18:15 | NAR nar-20261220-31-06 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎8 サンマルパトロール 20.9% / ○9 メイショウジェンマ 20.5% / ▲3 ジーティーオウジャ 18.2% / △10 ケイアイシェルビー 14.5% / ★4 テンカハル 12.6% | 1着:3番／2着:7番／3着:8番 | ワイド | 10000 | 0 | 5800 | -4200 |
| 12-20 18:15 | NAR nar-20261220-31-06 | race_relative_calibrated_v4 | S4_trio_leverage | ◎8 サンマルパトロール 20.9% / ○9 メイショウジェンマ 20.5% / ▲3 ジーティーオウジャ 18.2% / △10 ケイアイシェルビー 14.5% / ★4 テンカハル 12.6% | 1着:3番／2着:7番／3着:8番 | 複勝／ワイド | 10000 | 0 | 8100 | -1900 |
| 12-20 18:15 | NAR nar-20261220-31-06 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎8 サンマルパトロール 20.9% / ○9 メイショウジェンマ 20.5% / ▲3 ジーティーオウジャ 18.2% / △10 ケイアイシェルビー 14.5% / ★4 テンカハル 12.6% | 1着:3番／2着:7番／3着:8番 | ワイド | 10000 | 0 | 5800 | -4200 |
| 12-20 18:15 | NAR nar-20261220-31-06 | race_relative_calibrated_v4 | S6_equalized_win | ◎8 サンマルパトロール 20.9% / ○9 メイショウジェンマ 20.5% / ▲3 ジーティーオウジャ 18.2% / △10 ケイアイシェルビー 14.5% / ★4 テンカハル 12.6% | 1着:3番／2着:7番／3着:8番 | 単勝 | 10000 | 0 | 11590 | 1590 |
| 12-20 18:15 | NAR nar-20261220-31-06 | strong_logistic_c010_v2 | S1_equal_5types | ◎9 メイショウジェンマ 20.1% / ○8 サンマルパトロール 16.7% / ▲4 テンカハル 13.1% / △3 ジーティーオウジャ 12.2% / ★10 ケイアイシェルビー 9.1% | 1着:3番／2着:7番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 18:15 | NAR nar-20261220-31-06 | strong_logistic_c010_v2 | S2_core_low_variance | ◎9 メイショウジェンマ 20.1% / ○8 サンマルパトロール 16.7% / ▲4 テンカハル 13.1% / △3 ジーティーオウジャ 12.2% / ★10 ケイアイシェルビー 9.1% | 1着:3番／2着:7番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 18:15 | NAR nar-20261220-31-06 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎9 メイショウジェンマ 20.1% / ○8 サンマルパトロール 16.7% / ▲4 テンカハル 13.1% / △3 ジーティーオウジャ 12.2% / ★10 ケイアイシェルビー 9.1% | 1着:3番／2着:7番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 18:15 | NAR nar-20261220-31-06 | strong_logistic_c010_v2 | S4_trio_leverage | ◎9 メイショウジェンマ 20.1% / ○8 サンマルパトロール 16.7% / ▲4 テンカハル 13.1% / △3 ジーティーオウジャ 12.2% / ★10 ケイアイシェルビー 9.1% | 1着:3番／2着:7番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 18:15 | NAR nar-20261220-31-06 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎9 メイショウジェンマ 20.1% / ○8 サンマルパトロール 16.7% / ▲4 テンカハル 13.1% / △3 ジーティーオウジャ 12.2% / ★10 ケイアイシェルビー 9.1% | 1着:3番／2着:7番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 18:15 | NAR nar-20261220-31-06 | strong_logistic_c010_v2 | S6_equalized_win | ◎9 メイショウジェンマ 20.1% / ○8 サンマルパトロール 16.7% / ▲4 テンカハル 13.1% / △3 ジーティーオウジャ 12.2% / ★10 ケイアイシェルビー 9.1% | 1着:3番／2着:7番／3着:8番 | 単勝 | 10000 | 0 | 11590 | 1590 |
| 12-20 18:05 | NAR nar-20261220-32-06 | race_relative_calibrated_v4 | S1_equal_5types | ◎5 リケアルンバ 16.0% / ○6 ブラックタイクーン 14.4% / ▲9 テムグロリア 12.9% / △11 スターオブヴェイズ 11.6% / ★7 クインテットホープ 9.9% | 1着:5番／2着:9番／3着:6番 | 単勝／複勝／馬連／ワイド | 10000 | 0 | 20470 | 10470 |
| 12-20 18:05 | NAR nar-20261220-32-06 | race_relative_calibrated_v4 | S2_core_low_variance | ◎5 リケアルンバ 16.0% / ○6 ブラックタイクーン 14.4% / ▲9 テムグロリア 12.9% / △11 スターオブヴェイズ 11.6% / ★7 クインテットホープ 9.9% | 1着:5番／2着:9番／3着:6番 | 複勝／単勝／ワイド | 10000 | 0 | 16450 | 6450 |
| 12-20 18:05 | NAR nar-20261220-32-06 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎5 リケアルンバ 16.0% / ○6 ブラックタイクーン 14.4% / ▲9 テムグロリア 12.9% / △11 スターオブヴェイズ 11.6% / ★7 クインテットホープ 9.9% | 1着:5番／2着:9番／3着:6番 | 馬連／ワイド | 10000 | 0 | 24320 | 14320 |
| 12-20 18:05 | NAR nar-20261220-32-06 | race_relative_calibrated_v4 | S4_trio_leverage | ◎5 リケアルンバ 16.0% / ○6 ブラックタイクーン 14.4% / ▲9 テムグロリア 12.9% / △11 スターオブヴェイズ 11.6% / ★7 クインテットホープ 9.9% | 1着:5番／2着:9番／3着:6番 | 単勝／複勝／ワイド | 10000 | 0 | 17700 | 7700 |
| 12-20 18:05 | NAR nar-20261220-32-06 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎5 リケアルンバ 16.0% / ○6 ブラックタイクーン 14.4% / ▲9 テムグロリア 12.9% / △11 スターオブヴェイズ 11.6% / ★7 クインテットホープ 9.9% | 1着:5番／2着:9番／3着:6番 | ワイド／馬連 | 10000 | 0 | 31040 | 21040 |
| 12-20 18:05 | NAR nar-20261220-32-06 | race_relative_calibrated_v4 | S6_equalized_win | ◎5 リケアルンバ 16.0% / ○6 ブラックタイクーン 14.4% / ▲9 テムグロリア 12.9% / △11 スターオブヴェイズ 11.6% / ★7 クインテットホープ 9.9% | 1着:5番／2着:9番／3着:6番 | 単勝 | 10000 | 0 | 8200 | -1800 |
| 12-20 18:05 | NAR nar-20261220-32-06 | strong_logistic_c010_v2 | S1_equal_5types | ◎2 ミヤノグッドリー 13.3% / ○11 スターオブヴェイズ 13.0% / ▲9 テムグロリア 12.7% / △5 リケアルンバ 12.7% / ★3 ブリーズホープ 9.7% | 1着:5番／2着:9番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 18:05 | NAR nar-20261220-32-06 | strong_logistic_c010_v2 | S2_core_low_variance | ◎2 ミヤノグッドリー 13.3% / ○11 スターオブヴェイズ 13.0% / ▲9 テムグロリア 12.7% / △5 リケアルンバ 12.7% / ★3 ブリーズホープ 9.7% | 1着:5番／2着:9番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 18:05 | NAR nar-20261220-32-06 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎2 ミヤノグッドリー 13.3% / ○11 スターオブヴェイズ 13.0% / ▲9 テムグロリア 12.7% / △5 リケアルンバ 12.7% / ★3 ブリーズホープ 9.7% | 1着:5番／2着:9番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 18:05 | NAR nar-20261220-32-06 | strong_logistic_c010_v2 | S4_trio_leverage | ◎2 ミヤノグッドリー 13.3% / ○11 スターオブヴェイズ 13.0% / ▲9 テムグロリア 12.7% / △5 リケアルンバ 12.7% / ★3 ブリーズホープ 9.7% | 1着:5番／2着:9番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 18:05 | NAR nar-20261220-32-06 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎2 ミヤノグッドリー 13.3% / ○11 スターオブヴェイズ 13.0% / ▲9 テムグロリア 12.7% / △5 リケアルンバ 12.7% / ★3 ブリーズホープ 9.7% | 1着:5番／2着:9番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 18:05 | NAR nar-20261220-32-06 | strong_logistic_c010_v2 | S6_equalized_win | ◎2 ミヤノグッドリー 13.3% / ○11 スターオブヴェイズ 13.0% / ▲9 テムグロリア 12.7% / △5 リケアルンバ 12.7% / ★3 ブリーズホープ 9.7% | 1着:5番／2着:9番／3着:6番 | 単勝 | 10000 | 0 | 8400 | -1600 |
| 12-20 17:40 | NAR nar-20261220-31-05 | race_relative_calibrated_v4 | S1_equal_5types | ◎3 ニクソンテソーロ 30.3% / ○1 ミシェラドラータ 23.7% / ▲6 マイネルシトラス 21.1% / △5 シンリンゲンカイ 13.0% / ★7 ティアップエックス 5.6% | 1着:4番／2着:5番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 17:40 | NAR nar-20261220-31-05 | race_relative_calibrated_v4 | S2_core_low_variance | ◎3 ニクソンテソーロ 30.3% / ○1 ミシェラドラータ 23.7% / ▲6 マイネルシトラス 21.1% / △5 シンリンゲンカイ 13.0% / ★7 ティアップエックス 5.6% | 1着:4番／2着:5番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 17:40 | NAR nar-20261220-31-05 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎3 ニクソンテソーロ 30.3% / ○1 ミシェラドラータ 23.7% / ▲6 マイネルシトラス 21.1% / △5 シンリンゲンカイ 13.0% / ★7 ティアップエックス 5.6% | 1着:4番／2着:5番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 17:40 | NAR nar-20261220-31-05 | race_relative_calibrated_v4 | S4_trio_leverage | ◎3 ニクソンテソーロ 30.3% / ○1 ミシェラドラータ 23.7% / ▲6 マイネルシトラス 21.1% / △5 シンリンゲンカイ 13.0% / ★7 ティアップエックス 5.6% | 1着:4番／2着:5番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 17:40 | NAR nar-20261220-31-05 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎3 ニクソンテソーロ 30.3% / ○1 ミシェラドラータ 23.7% / ▲6 マイネルシトラス 21.1% / △5 シンリンゲンカイ 13.0% / ★7 ティアップエックス 5.6% | 1着:4番／2着:5番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 17:40 | NAR nar-20261220-31-05 | race_relative_calibrated_v4 | S6_equalized_win | ◎3 ニクソンテソーロ 30.3% / ○1 ミシェラドラータ 23.7% / ▲6 マイネルシトラス 21.1% / △5 シンリンゲンカイ 13.0% / ★7 ティアップエックス 5.6% | 1着:4番／2着:5番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 17:40 | NAR nar-20261220-31-05 | strong_logistic_c010_v2 | S1_equal_5types | ◎6 マイネルシトラス 31.5% / ○3 ニクソンテソーロ 17.8% / ▲1 ミシェラドラータ 15.6% / △7 ティアップエックス 10.3% / ★4 グラティアスグー 9.9% | 1着:4番／2着:5番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 17:40 | NAR nar-20261220-31-05 | strong_logistic_c010_v2 | S2_core_low_variance | ◎6 マイネルシトラス 31.5% / ○3 ニクソンテソーロ 17.8% / ▲1 ミシェラドラータ 15.6% / △7 ティアップエックス 10.3% / ★4 グラティアスグー 9.9% | 1着:4番／2着:5番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 17:40 | NAR nar-20261220-31-05 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎6 マイネルシトラス 31.5% / ○3 ニクソンテソーロ 17.8% / ▲1 ミシェラドラータ 15.6% / △7 ティアップエックス 10.3% / ★4 グラティアスグー 9.9% | 1着:4番／2着:5番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 17:40 | NAR nar-20261220-31-05 | strong_logistic_c010_v2 | S4_trio_leverage | ◎6 マイネルシトラス 31.5% / ○3 ニクソンテソーロ 17.8% / ▲1 ミシェラドラータ 15.6% / △7 ティアップエックス 10.3% / ★4 グラティアスグー 9.9% | 1着:4番／2着:5番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 17:40 | NAR nar-20261220-31-05 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎6 マイネルシトラス 31.5% / ○3 ニクソンテソーロ 17.8% / ▲1 ミシェラドラータ 15.6% / △7 ティアップエックス 10.3% / ★4 グラティアスグー 9.9% | 1着:4番／2着:5番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 17:40 | NAR nar-20261220-31-05 | strong_logistic_c010_v2 | S6_equalized_win | ◎6 マイネルシトラス 31.5% / ○3 ニクソンテソーロ 17.8% / ▲1 ミシェラドラータ 15.6% / △7 ティアップエックス 10.3% / ★4 グラティアスグー 9.9% | 1着:4番／2着:5番／3着:2番 | 単勝 | 10000 | 0 | 23270 | 13270 |
| 12-20 17:30 | NAR nar-20261220-32-05 | race_relative_calibrated_v4 | S1_equal_5types | ◎3 ラムゼイテソーロ 19.4% / ○7 レジェンダイズ 18.8% / ▲4 ダノンプレリュード 14.6% / △12 ウルトラキッド 12.3% / ★8 タガノアルテミス 9.6% | 1着:8番／2着:12番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 17:30 | NAR nar-20261220-32-05 | race_relative_calibrated_v4 | S2_core_low_variance | ◎3 ラムゼイテソーロ 19.4% / ○7 レジェンダイズ 18.8% / ▲4 ダノンプレリュード 14.6% / △12 ウルトラキッド 12.3% / ★8 タガノアルテミス 9.6% | 1着:8番／2着:12番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 17:30 | NAR nar-20261220-32-05 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎3 ラムゼイテソーロ 19.4% / ○7 レジェンダイズ 18.8% / ▲4 ダノンプレリュード 14.6% / △12 ウルトラキッド 12.3% / ★8 タガノアルテミス 9.6% | 1着:8番／2着:12番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 17:30 | NAR nar-20261220-32-05 | race_relative_calibrated_v4 | S4_trio_leverage | ◎3 ラムゼイテソーロ 19.4% / ○7 レジェンダイズ 18.8% / ▲4 ダノンプレリュード 14.6% / △12 ウルトラキッド 12.3% / ★8 タガノアルテミス 9.6% | 1着:8番／2着:12番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 17:30 | NAR nar-20261220-32-05 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎3 ラムゼイテソーロ 19.4% / ○7 レジェンダイズ 18.8% / ▲4 ダノンプレリュード 14.6% / △12 ウルトラキッド 12.3% / ★8 タガノアルテミス 9.6% | 1着:8番／2着:12番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 17:30 | NAR nar-20261220-32-05 | race_relative_calibrated_v4 | S6_equalized_win | ◎3 ラムゼイテソーロ 19.4% / ○7 レジェンダイズ 18.8% / ▲4 ダノンプレリュード 14.6% / △12 ウルトラキッド 12.3% / ★8 タガノアルテミス 9.6% | 1着:8番／2着:12番／3着:4番 | 単勝 | 10000 | 0 | 4800 | -5200 |
| 12-20 17:30 | NAR nar-20261220-32-05 | strong_logistic_c010_v2 | S1_equal_5types | ◎7 レジェンダイズ 24.3% / ○12 ウルトラキッド 15.0% / ▲3 ラムゼイテソーロ 10.4% / △11 ムーンパスゴールド 9.3% / ★4 ダノンプレリュード 8.6% | 1着:8番／2着:12番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 17:30 | NAR nar-20261220-32-05 | strong_logistic_c010_v2 | S2_core_low_variance | ◎7 レジェンダイズ 24.3% / ○12 ウルトラキッド 15.0% / ▲3 ラムゼイテソーロ 10.4% / △11 ムーンパスゴールド 9.3% / ★4 ダノンプレリュード 8.6% | 1着:8番／2着:12番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 17:30 | NAR nar-20261220-32-05 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎7 レジェンダイズ 24.3% / ○12 ウルトラキッド 15.0% / ▲3 ラムゼイテソーロ 10.4% / △11 ムーンパスゴールド 9.3% / ★4 ダノンプレリュード 8.6% | 1着:8番／2着:12番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 17:30 | NAR nar-20261220-32-05 | strong_logistic_c010_v2 | S4_trio_leverage | ◎7 レジェンダイズ 24.3% / ○12 ウルトラキッド 15.0% / ▲3 ラムゼイテソーロ 10.4% / △11 ムーンパスゴールド 9.3% / ★4 ダノンプレリュード 8.6% | 1着:8番／2着:12番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 17:30 | NAR nar-20261220-32-05 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎7 レジェンダイズ 24.3% / ○12 ウルトラキッド 15.0% / ▲3 ラムゼイテソーロ 10.4% / △11 ムーンパスゴールド 9.3% / ★4 ダノンプレリュード 8.6% | 1着:8番／2着:12番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 17:30 | NAR nar-20261220-32-05 | strong_logistic_c010_v2 | S6_equalized_win | ◎7 レジェンダイズ 24.3% / ○12 ウルトラキッド 15.0% / ▲3 ラムゼイテソーロ 10.4% / △11 ムーンパスゴールド 9.3% / ★4 ダノンプレリュード 8.6% | 1着:8番／2着:12番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 17:05 | NAR nar-20261220-31-04 | race_relative_calibrated_v4 | S1_equal_5types | ◎6 ロジルーラー 68.1% / ○5 クレレガール 10.8% / ▲11 ジュンクロノシップ 5.4% / △3 ラヴィニアパーク 3.2% / ★9 ジョウショーレーヴ 2.6% | 1着:11番／2着:6番／3着:5番 | 複勝／馬連／ワイド | 10000 | 0 | 9870 | -130 |
| 12-20 17:05 | NAR nar-20261220-31-04 | race_relative_calibrated_v4 | S2_core_low_variance | ◎6 ロジルーラー 68.1% / ○5 クレレガール 10.8% / ▲11 ジュンクロノシップ 5.4% / △3 ラヴィニアパーク 3.2% / ★9 ジョウショーレーヴ 2.6% | 1着:11番／2着:6番／3着:5番 | 複勝／ワイド | 10000 | 0 | 10400 | 400 |
| 12-20 17:05 | NAR nar-20261220-31-04 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎6 ロジルーラー 68.1% / ○5 クレレガール 10.8% / ▲11 ジュンクロノシップ 5.4% / △3 ラヴィニアパーク 3.2% / ★9 ジョウショーレーヴ 2.6% | 1着:11番／2着:6番／3着:5番 | 馬連／ワイド | 10000 | 0 | 11650 | 1650 |
| 12-20 17:05 | NAR nar-20261220-31-04 | race_relative_calibrated_v4 | S4_trio_leverage | ◎6 ロジルーラー 68.1% / ○5 クレレガール 10.8% / ▲11 ジュンクロノシップ 5.4% / △3 ラヴィニアパーク 3.2% / ★9 ジョウショーレーヴ 2.6% | 1着:11番／2着:6番／3着:5番 | 複勝／ワイド | 10000 | 0 | 12000 | 2000 |
| 12-20 17:05 | NAR nar-20261220-31-04 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎6 ロジルーラー 68.1% / ○5 クレレガール 10.8% / ▲11 ジュンクロノシップ 5.4% / △3 ラヴィニアパーク 3.2% / ★9 ジョウショーレーヴ 2.6% | 1着:11番／2着:6番／3着:5番 | 馬連／複勝 | 10000 | 0 | 3680 | -6320 |
| 12-20 17:05 | NAR nar-20261220-31-04 | race_relative_calibrated_v4 | S6_equalized_win | ◎6 ロジルーラー 68.1% / ○5 クレレガール 10.8% / ▲11 ジュンクロノシップ 5.4% / △3 ラヴィニアパーク 3.2% / ★9 ジョウショーレーヴ 2.6% | 1着:11番／2着:6番／3着:5番 | 単勝 | 10000 | 0 | 2720 | -7280 |
| 12-20 17:05 | NAR nar-20261220-31-04 | strong_logistic_c010_v2 | S1_equal_5types | ◎6 ロジルーラー 26.0% / ○5 クレレガール 15.7% / ▲11 ジュンクロノシップ 12.1% / △3 ラヴィニアパーク 9.1% / ★7 デスピナ 8.1% | 1着:11番／2着:6番／3着:5番 | 複勝／馬連／ワイド | 10000 | 0 | 9870 | -130 |
| 12-20 17:05 | NAR nar-20261220-31-04 | strong_logistic_c010_v2 | S2_core_low_variance | ◎6 ロジルーラー 26.0% / ○5 クレレガール 15.7% / ▲11 ジュンクロノシップ 12.1% / △3 ラヴィニアパーク 9.1% / ★7 デスピナ 8.1% | 1着:11番／2着:6番／3着:5番 | 複勝／ワイド | 10000 | 0 | 10400 | 400 |
| 12-20 17:05 | NAR nar-20261220-31-04 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎6 ロジルーラー 26.0% / ○5 クレレガール 15.7% / ▲11 ジュンクロノシップ 12.1% / △3 ラヴィニアパーク 9.1% / ★7 デスピナ 8.1% | 1着:11番／2着:6番／3着:5番 | 馬連／ワイド | 10000 | 0 | 11030 | 1030 |
| 12-20 17:05 | NAR nar-20261220-31-04 | strong_logistic_c010_v2 | S4_trio_leverage | ◎6 ロジルーラー 26.0% / ○5 クレレガール 15.7% / ▲11 ジュンクロノシップ 12.1% / △3 ラヴィニアパーク 9.1% / ★7 デスピナ 8.1% | 1着:11番／2着:6番／3着:5番 | 複勝／ワイド | 10000 | 0 | 12000 | 2000 |
| 12-20 17:05 | NAR nar-20261220-31-04 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎6 ロジルーラー 26.0% / ○5 クレレガール 15.7% / ▲11 ジュンクロノシップ 12.1% / △3 ラヴィニアパーク 9.1% / ★7 デスピナ 8.1% | 1着:11番／2着:6番／3着:5番 | ワイド／馬連 | 10000 | 0 | 16060 | 6060 |
| 12-20 17:05 | NAR nar-20261220-31-04 | strong_logistic_c010_v2 | S6_equalized_win | ◎6 ロジルーラー 26.0% / ○5 クレレガール 15.7% / ▲11 ジュンクロノシップ 12.1% / △3 ラヴィニアパーク 9.1% / ★7 デスピナ 8.1% | 1着:11番／2着:6番／3着:5番 | 単勝 | 10000 | 0 | 2720 | -7280 |
| 12-20 17:00 | NAR nar-20261220-11-12 | race_relative_calibrated_v4 | S1_equal_5types | ◎6 プリンスミノル 38.1% / ○3 トーセンマッシモ 26.4% / ▲1 ボウトロイ 14.7% / △8 アーマルコライト 3.9% / ★7 ギャラクシーナイト 3.4% | 1着:3番／2着:6番／3着:11番 | 複勝／馬連／ワイド | 10000 | 0 | 7590 | -2410 |
| 12-20 17:00 | NAR nar-20261220-11-12 | race_relative_calibrated_v4 | S2_core_low_variance | ◎6 プリンスミノル 38.1% / ○3 トーセンマッシモ 26.4% / ▲1 ボウトロイ 14.7% / △8 アーマルコライト 3.9% / ★7 ギャラクシーナイト 3.4% | 1着:3番／2着:6番／3着:11番 | 複勝／ワイド | 10000 | 0 | 8100 | -1900 |
| 12-20 17:00 | NAR nar-20261220-11-12 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎6 プリンスミノル 38.1% / ○3 トーセンマッシモ 26.4% / ▲1 ボウトロイ 14.7% / △8 アーマルコライト 3.9% / ★7 ギャラクシーナイト 3.4% | 1着:3番／2着:6番／3着:11番 | 馬連／ワイド | 10000 | 0 | 10960 | 960 |
| 12-20 17:00 | NAR nar-20261220-11-12 | race_relative_calibrated_v4 | S4_trio_leverage | ◎6 プリンスミノル 38.1% / ○3 トーセンマッシモ 26.4% / ▲1 ボウトロイ 14.7% / △8 アーマルコライト 3.9% / ★7 ギャラクシーナイト 3.4% | 1着:3番／2着:6番／3着:11番 | 複勝／ワイド | 10000 | 0 | 9000 | -1000 |
| 12-20 17:00 | NAR nar-20261220-11-12 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎6 プリンスミノル 38.1% / ○3 トーセンマッシモ 26.4% / ▲1 ボウトロイ 14.7% / △8 アーマルコライト 3.9% / ★7 ギャラクシーナイト 3.4% | 1着:3番／2着:6番／3着:11番 | ワイド／馬連 | 10000 | 0 | 10960 | 960 |
| 12-20 17:00 | NAR nar-20261220-11-12 | race_relative_calibrated_v4 | S6_equalized_win | ◎6 プリンスミノル 38.1% / ○3 トーセンマッシモ 26.4% / ▲1 ボウトロイ 14.7% / △8 アーマルコライト 3.9% / ★7 ギャラクシーナイト 3.4% | 1着:3番／2着:6番／3着:11番 | 単勝 | 10000 | 0 | 10290 | 290 |
| 12-20 17:00 | NAR nar-20261220-11-12 | strong_logistic_c010_v2 | S1_equal_5types | ◎6 プリンスミノル 19.3% / ○3 トーセンマッシモ 12.6% / ▲1 ボウトロイ 12.1% / △7 ギャラクシーナイト 11.2% / ★8 アーマルコライト 8.2% | 1着:3番／2着:6番／3着:11番 | 複勝／馬連／ワイド | 10000 | 0 | 7590 | -2410 |
| 12-20 17:00 | NAR nar-20261220-11-12 | strong_logistic_c010_v2 | S2_core_low_variance | ◎6 プリンスミノル 19.3% / ○3 トーセンマッシモ 12.6% / ▲1 ボウトロイ 12.1% / △7 ギャラクシーナイト 11.2% / ★8 アーマルコライト 8.2% | 1着:3番／2着:6番／3着:11番 | 複勝／ワイド | 10000 | 0 | 8100 | -1900 |
| 12-20 17:00 | NAR nar-20261220-11-12 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎6 プリンスミノル 19.3% / ○3 トーセンマッシモ 12.6% / ▲1 ボウトロイ 12.1% / △7 ギャラクシーナイト 11.2% / ★8 アーマルコライト 8.2% | 1着:3番／2着:6番／3着:11番 | 馬連／ワイド | 10000 | 0 | 6720 | -3280 |
| 12-20 17:00 | NAR nar-20261220-11-12 | strong_logistic_c010_v2 | S4_trio_leverage | ◎6 プリンスミノル 19.3% / ○3 トーセンマッシモ 12.6% / ▲1 ボウトロイ 12.1% / △7 ギャラクシーナイト 11.2% / ★8 アーマルコライト 8.2% | 1着:3番／2着:6番／3着:11番 | 複勝／ワイド | 10000 | 0 | 9000 | -1000 |
| 12-20 17:00 | NAR nar-20261220-11-12 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎6 プリンスミノル 19.3% / ○3 トーセンマッシモ 12.6% / ▲1 ボウトロイ 12.1% / △7 ギャラクシーナイト 11.2% / ★8 アーマルコライト 8.2% | 1着:3番／2着:6番／3着:11番 | ワイド／馬連 | 10000 | 0 | 7630 | -2370 |
| 12-20 17:00 | NAR nar-20261220-11-12 | strong_logistic_c010_v2 | S6_equalized_win | ◎6 プリンスミノル 19.3% / ○3 トーセンマッシモ 12.6% / ▲1 ボウトロイ 12.1% / △7 ギャラクシーナイト 11.2% / ★8 アーマルコライト 8.2% | 1着:3番／2着:6番／3着:11番 | 単勝 | 10000 | 0 | 10290 | 290 |
| 12-20 16:55 | NAR nar-20261220-32-04 | race_relative_calibrated_v4 | S1_equal_5types | ◎2 マイネルアース 52.5% / ○8 モズプリフォール 30.4% / ▲7 ダンスインザリング 5.9% / △5 ニルアドミラリ 3.7% / ★1 ミスファントム 2.8% | 1着:2番／2着:8番／3着:1番 | 単勝／複勝／馬連／ワイド | 10000 | 0 | 8760 | -1240 |
| 12-20 16:55 | NAR nar-20261220-32-04 | race_relative_calibrated_v4 | S2_core_low_variance | ◎2 マイネルアース 52.5% / ○8 モズプリフォール 30.4% / ▲7 ダンスインザリング 5.9% / △5 ニルアドミラリ 3.7% / ★1 ミスファントム 2.8% | 1着:2番／2着:8番／3着:1番 | 複勝／単勝／ワイド | 10000 | 0 | 9500 | -500 |
| 12-20 16:55 | NAR nar-20261220-32-04 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎2 マイネルアース 52.5% / ○8 モズプリフォール 30.4% / ▲7 ダンスインザリング 5.9% / △5 ニルアドミラリ 3.7% / ★1 ミスファントム 2.8% | 1着:2番／2着:8番／3着:1番 | 馬連／ワイド | 10000 | 0 | 10620 | 620 |
| 12-20 16:55 | NAR nar-20261220-32-04 | race_relative_calibrated_v4 | S4_trio_leverage | ◎2 マイネルアース 52.5% / ○8 モズプリフォール 30.4% / ▲7 ダンスインザリング 5.9% / △5 ニルアドミラリ 3.7% / ★1 ミスファントム 2.8% | 1着:2番／2着:8番／3着:1番 | 単勝／複勝／ワイド | 10000 | 0 | 10600 | 600 |
| 12-20 16:55 | NAR nar-20261220-32-04 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎2 マイネルアース 52.5% / ○8 モズプリフォール 30.4% / ▲7 ダンスインザリング 5.9% / △5 ニルアドミラリ 3.7% / ★1 ミスファントム 2.8% | 1着:2番／2着:8番／3着:1番 | 単勝／馬連／複勝 | 10000 | 0 | 12140 | 2140 |
| 12-20 16:55 | NAR nar-20261220-32-04 | race_relative_calibrated_v4 | S6_equalized_win | ◎2 マイネルアース 52.5% / ○8 モズプリフォール 30.4% / ▲7 ダンスインザリング 5.9% / △5 ニルアドミラリ 3.7% / ★1 ミスファントム 2.8% | 1着:2番／2着:8番／3着:1番 | 単勝 | 10000 | 0 | 6480 | -3520 |
| 12-20 16:55 | NAR nar-20261220-32-04 | strong_logistic_c010_v2 | S1_equal_5types | ◎2 マイネルアース 36.2% / ○8 モズプリフォール 22.0% / ▲7 ダンスインザリング 14.7% / △5 ニルアドミラリ 7.4% / ★6 クラウンアラビアン 6.4% | 1着:2番／2着:8番／3着:1番 | 単勝／複勝／馬連／ワイド | 10000 | 0 | 8760 | -1240 |
| 12-20 16:55 | NAR nar-20261220-32-04 | strong_logistic_c010_v2 | S2_core_low_variance | ◎2 マイネルアース 36.2% / ○8 モズプリフォール 22.0% / ▲7 ダンスインザリング 14.7% / △5 ニルアドミラリ 7.4% / ★6 クラウンアラビアン 6.4% | 1着:2番／2着:8番／3着:1番 | 複勝／単勝／ワイド | 10000 | 0 | 9500 | -500 |
| 12-20 16:55 | NAR nar-20261220-32-04 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎2 マイネルアース 36.2% / ○8 モズプリフォール 22.0% / ▲7 ダンスインザリング 14.7% / △5 ニルアドミラリ 7.4% / ★6 クラウンアラビアン 6.4% | 1着:2番／2着:8番／3着:1番 | 馬連／ワイド | 10000 | 0 | 7700 | -2300 |
| 12-20 16:55 | NAR nar-20261220-32-04 | strong_logistic_c010_v2 | S4_trio_leverage | ◎2 マイネルアース 36.2% / ○8 モズプリフォール 22.0% / ▲7 ダンスインザリング 14.7% / △5 ニルアドミラリ 7.4% / ★6 クラウンアラビアン 6.4% | 1着:2番／2着:8番／3着:1番 | 単勝／複勝／ワイド | 10000 | 0 | 10600 | 600 |
| 12-20 16:55 | NAR nar-20261220-32-04 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎2 マイネルアース 36.2% / ○8 モズプリフォール 22.0% / ▲7 ダンスインザリング 14.7% / △5 ニルアドミラリ 7.4% / ★6 クラウンアラビアン 6.4% | 1着:2番／2着:8番／3着:1番 | ワイド／馬連 | 10000 | 0 | 7700 | -2300 |
| 12-20 16:55 | NAR nar-20261220-32-04 | strong_logistic_c010_v2 | S6_equalized_win | ◎2 マイネルアース 36.2% / ○8 モズプリフォール 22.0% / ▲7 ダンスインザリング 14.7% / △5 ニルアドミラリ 7.4% / ★6 クラウンアラビアン 6.4% | 1着:2番／2着:8番／3着:1番 | 単勝 | 10000 | 0 | 6720 | -3280 |
| 12-20 16:35 | NAR nar-20261220-31-03 | race_relative_calibrated_v4 | S1_equal_5types | ◎5 ロイガヴェーグル 70.3% / ○6 ミッキーロビン 8.7% / ▲7 ショービット 6.7% / △10 アカリボーイ 2.6% / ★12 ベンテンカグラ 2.3% | 1着:6番／2着:5番／3着:7番 | 複勝／馬連／ワイド | 10000 | 0 | 9870 | -130 |
| 12-20 16:35 | NAR nar-20261220-31-03 | race_relative_calibrated_v4 | S2_core_low_variance | ◎5 ロイガヴェーグル 70.3% / ○6 ミッキーロビン 8.7% / ▲7 ショービット 6.7% / △10 アカリボーイ 2.6% / ★12 ベンテンカグラ 2.3% | 1着:6番／2着:5番／3着:7番 | 複勝／ワイド | 10000 | 0 | 9350 | -650 |
| 12-20 16:35 | NAR nar-20261220-31-03 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎5 ロイガヴェーグル 70.3% / ○6 ミッキーロビン 8.7% / ▲7 ショービット 6.7% / △10 アカリボーイ 2.6% / ★12 ベンテンカグラ 2.3% | 1着:6番／2着:5番／3着:7番 | 馬連／ワイド | 10000 | 0 | 14260 | 4260 |
| 12-20 16:35 | NAR nar-20261220-31-03 | race_relative_calibrated_v4 | S4_trio_leverage | ◎5 ロイガヴェーグル 70.3% / ○6 ミッキーロビン 8.7% / ▲7 ショービット 6.7% / △10 アカリボーイ 2.6% / ★12 ベンテンカグラ 2.3% | 1着:6番／2着:5番／3着:7番 | 複勝／ワイド | 10000 | 0 | 9900 | -100 |
| 12-20 16:35 | NAR nar-20261220-31-03 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎5 ロイガヴェーグル 70.3% / ○6 ミッキーロビン 8.7% / ▲7 ショービット 6.7% / △10 アカリボーイ 2.6% / ★12 ベンテンカグラ 2.3% | 1着:6番／2着:5番／3着:7番 | 馬連／複勝 | 10000 | 0 | 7400 | -2600 |
| 12-20 16:35 | NAR nar-20261220-31-03 | race_relative_calibrated_v4 | S6_equalized_win | ◎5 ロイガヴェーグル 70.3% / ○6 ミッキーロビン 8.7% / ▲7 ショービット 6.7% / △10 アカリボーイ 2.6% / ★12 ベンテンカグラ 2.3% | 1着:6番／2着:5番／3着:7番 | 単勝 | 10000 | 0 | 7760 | -2240 |
| 12-20 16:35 | NAR nar-20261220-31-03 | strong_logistic_c010_v2 | S1_equal_5types | ◎5 ロイガヴェーグル 21.4% / ○6 ミッキーロビン 17.0% / ▲10 アカリボーイ 13.1% / △3 ナチュラルスマイル 7.0% / ★7 ショービット 6.8% | 1着:6番／2着:5番／3着:7番 | 複勝／馬連／ワイド | 10000 | 0 | 7770 | -2230 |
| 12-20 16:35 | NAR nar-20261220-31-03 | strong_logistic_c010_v2 | S2_core_low_variance | ◎5 ロイガヴェーグル 21.4% / ○6 ミッキーロビン 17.0% / ▲10 アカリボーイ 13.1% / △3 ナチュラルスマイル 7.0% / ★7 ショービット 6.8% | 1着:6番／2着:5番／3着:7番 | 複勝／ワイド | 10000 | 0 | 7250 | -2750 |
| 12-20 16:35 | NAR nar-20261220-31-03 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎5 ロイガヴェーグル 21.4% / ○6 ミッキーロビン 17.0% / ▲10 アカリボーイ 13.1% / △3 ナチュラルスマイル 7.0% / ★7 ショービット 6.8% | 1着:6番／2着:5番／3着:7番 | 馬連／ワイド | 10000 | 0 | 10890 | 890 |
| 12-20 16:35 | NAR nar-20261220-31-03 | strong_logistic_c010_v2 | S4_trio_leverage | ◎5 ロイガヴェーグル 21.4% / ○6 ミッキーロビン 17.0% / ▲10 アカリボーイ 13.1% / △3 ナチュラルスマイル 7.0% / ★7 ショービット 6.8% | 1着:6番／2着:5番／3着:7番 | 複勝／ワイド | 10000 | 0 | 8500 | -1500 |
| 12-20 16:35 | NAR nar-20261220-31-03 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎5 ロイガヴェーグル 21.4% / ○6 ミッキーロビン 17.0% / ▲10 アカリボーイ 13.1% / △3 ナチュラルスマイル 7.0% / ★7 ショービット 6.8% | 1着:6番／2着:5番／3着:7番 | ワイド／馬連 | 10000 | 0 | 9990 | -10 |
| 12-20 16:35 | NAR nar-20261220-31-03 | strong_logistic_c010_v2 | S6_equalized_win | ◎5 ロイガヴェーグル 21.4% / ○6 ミッキーロビン 17.0% / ▲10 アカリボーイ 13.1% / △3 ナチュラルスマイル 7.0% / ★7 ショービット 6.8% | 1着:6番／2着:5番／3着:7番 | 単勝 | 10000 | 0 | 7760 | -2240 |
| 12-20 16:30 | NAR nar-20261220-11-11 | race_relative_calibrated_v4 | S1_equal_5types | ◎8 サンエイブレーヴ 24.6% / ○1 ラティサワー 22.0% / ▲6 リアルライン 11.7% / △10 タイセイストラーダ 10.0% / ★4 ローザレイア 7.6% | 1着:3番／2着:10番／3着:11番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 16:30 | NAR nar-20261220-11-11 | race_relative_calibrated_v4 | S2_core_low_variance | ◎8 サンエイブレーヴ 24.6% / ○1 ラティサワー 22.0% / ▲6 リアルライン 11.7% / △10 タイセイストラーダ 10.0% / ★4 ローザレイア 7.6% | 1着:3番／2着:10番／3着:11番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 16:30 | NAR nar-20261220-11-11 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎8 サンエイブレーヴ 24.6% / ○1 ラティサワー 22.0% / ▲6 リアルライン 11.7% / △10 タイセイストラーダ 10.0% / ★4 ローザレイア 7.6% | 1着:3番／2着:10番／3着:11番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 16:30 | NAR nar-20261220-11-11 | race_relative_calibrated_v4 | S4_trio_leverage | ◎8 サンエイブレーヴ 24.6% / ○1 ラティサワー 22.0% / ▲6 リアルライン 11.7% / △10 タイセイストラーダ 10.0% / ★4 ローザレイア 7.6% | 1着:3番／2着:10番／3着:11番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 16:30 | NAR nar-20261220-11-11 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎8 サンエイブレーヴ 24.6% / ○1 ラティサワー 22.0% / ▲6 リアルライン 11.7% / △10 タイセイストラーダ 10.0% / ★4 ローザレイア 7.6% | 1着:3番／2着:10番／3着:11番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 16:30 | NAR nar-20261220-11-11 | race_relative_calibrated_v4 | S6_equalized_win | ◎8 サンエイブレーヴ 24.6% / ○1 ラティサワー 22.0% / ▲6 リアルライン 11.7% / △10 タイセイストラーダ 10.0% / ★4 ローザレイア 7.6% | 1着:3番／2着:10番／3着:11番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 16:30 | NAR nar-20261220-11-11 | strong_logistic_c010_v2 | S1_equal_5types | ◎8 サンエイブレーヴ 20.5% / ○10 タイセイストラーダ 16.1% / ▲6 リアルライン 15.5% / △1 ラティサワー 13.9% / ★3 ソラーロ 8.6% | 1着:3番／2着:10番／3着:11番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 16:30 | NAR nar-20261220-11-11 | strong_logistic_c010_v2 | S2_core_low_variance | ◎8 サンエイブレーヴ 20.5% / ○10 タイセイストラーダ 16.1% / ▲6 リアルライン 15.5% / △1 ラティサワー 13.9% / ★3 ソラーロ 8.6% | 1着:3番／2着:10番／3着:11番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 16:30 | NAR nar-20261220-11-11 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎8 サンエイブレーヴ 20.5% / ○10 タイセイストラーダ 16.1% / ▲6 リアルライン 15.5% / △1 ラティサワー 13.9% / ★3 ソラーロ 8.6% | 1着:3番／2着:10番／3着:11番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 16:30 | NAR nar-20261220-11-11 | strong_logistic_c010_v2 | S4_trio_leverage | ◎8 サンエイブレーヴ 20.5% / ○10 タイセイストラーダ 16.1% / ▲6 リアルライン 15.5% / △1 ラティサワー 13.9% / ★3 ソラーロ 8.6% | 1着:3番／2着:10番／3着:11番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 16:30 | NAR nar-20261220-11-11 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎8 サンエイブレーヴ 20.5% / ○10 タイセイストラーダ 16.1% / ▲6 リアルライン 15.5% / △1 ラティサワー 13.9% / ★3 ソラーロ 8.6% | 1着:3番／2着:10番／3着:11番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 16:30 | NAR nar-20261220-11-11 | strong_logistic_c010_v2 | S6_equalized_win | ◎8 サンエイブレーヴ 20.5% / ○10 タイセイストラーダ 16.1% / ▲6 リアルライン 15.5% / △1 ラティサワー 13.9% / ★3 ソラーロ 8.6% | 1着:3番／2着:10番／3着:11番 | 単勝 | 10000 | 0 | 5170 | -4830 |
| 12-20 16:25 | NAR nar-20261220-32-03 | race_relative_calibrated_v4 | S1_equal_5types | ◎4 ボールドフロント 35.4% / ○7 グラデュエール 19.3% / ▲9 ウェイヴメカニクス 15.2% / △2 クボウサマ 13.7% / ★10 フライトブルー 5.5% | 1着:7番／2着:9番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 16:25 | NAR nar-20261220-32-03 | race_relative_calibrated_v4 | S2_core_low_variance | ◎4 ボールドフロント 35.4% / ○7 グラデュエール 19.3% / ▲9 ウェイヴメカニクス 15.2% / △2 クボウサマ 13.7% / ★10 フライトブルー 5.5% | 1着:7番／2着:9番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 16:25 | NAR nar-20261220-32-03 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎4 ボールドフロント 35.4% / ○7 グラデュエール 19.3% / ▲9 ウェイヴメカニクス 15.2% / △2 クボウサマ 13.7% / ★10 フライトブルー 5.5% | 1着:7番／2着:9番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 16:25 | NAR nar-20261220-32-03 | race_relative_calibrated_v4 | S4_trio_leverage | ◎4 ボールドフロント 35.4% / ○7 グラデュエール 19.3% / ▲9 ウェイヴメカニクス 15.2% / △2 クボウサマ 13.7% / ★10 フライトブルー 5.5% | 1着:7番／2着:9番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 16:25 | NAR nar-20261220-32-03 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎4 ボールドフロント 35.4% / ○7 グラデュエール 19.3% / ▲9 ウェイヴメカニクス 15.2% / △2 クボウサマ 13.7% / ★10 フライトブルー 5.5% | 1着:7番／2着:9番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 16:25 | NAR nar-20261220-32-03 | race_relative_calibrated_v4 | S6_equalized_win | ◎4 ボールドフロント 35.4% / ○7 グラデュエール 19.3% / ▲9 ウェイヴメカニクス 15.2% / △2 クボウサマ 13.7% / ★10 フライトブルー 5.5% | 1着:7番／2着:9番／3着:3番 | 単勝 | 10000 | 0 | 4080 | -5920 |
| 12-20 16:25 | NAR nar-20261220-32-03 | strong_logistic_c010_v2 | S1_equal_5types | ◎9 ウェイヴメカニクス 15.8% / ○4 ボールドフロント 14.0% / ▲10 フライトブルー 12.0% / △2 クボウサマ 11.6% / ★7 グラデュエール 10.3% | 1着:7番／2着:9番／3着:3番 | 複勝 | 10000 | 0 | 3600 | -6400 |
| 12-20 16:25 | NAR nar-20261220-32-03 | strong_logistic_c010_v2 | S2_core_low_variance | ◎9 ウェイヴメカニクス 15.8% / ○4 ボールドフロント 14.0% / ▲10 フライトブルー 12.0% / △2 クボウサマ 11.6% / ★7 グラデュエール 10.3% | 1着:7番／2着:9番／3着:3番 | 複勝 | 10000 | 0 | 6000 | -4000 |
| 12-20 16:25 | NAR nar-20261220-32-03 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎9 ウェイヴメカニクス 15.8% / ○4 ボールドフロント 14.0% / ▲10 フライトブルー 12.0% / △2 クボウサマ 11.6% / ★7 グラデュエール 10.3% | 1着:7番／2着:9番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 16:25 | NAR nar-20261220-32-03 | strong_logistic_c010_v2 | S4_trio_leverage | ◎9 ウェイヴメカニクス 15.8% / ○4 ボールドフロント 14.0% / ▲10 フライトブルー 12.0% / △2 クボウサマ 11.6% / ★7 グラデュエール 10.3% | 1着:7番／2着:9番／3着:3番 | 複勝 | 10000 | 0 | 4800 | -5200 |
| 12-20 16:25 | NAR nar-20261220-32-03 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎9 ウェイヴメカニクス 15.8% / ○4 ボールドフロント 14.0% / ▲10 フライトブルー 12.0% / △2 クボウサマ 11.6% / ★7 グラデュエール 10.3% | 1着:7番／2着:9番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 16:25 | NAR nar-20261220-32-03 | strong_logistic_c010_v2 | S6_equalized_win | ◎9 ウェイヴメカニクス 15.8% / ○4 ボールドフロント 14.0% / ▲10 フライトブルー 12.0% / △2 クボウサマ 11.6% / ★7 グラデュエール 10.3% | 1着:7番／2着:9番／3着:3番 | 単勝 | 10000 | 0 | 4080 | -5920 |


## 事後の定量診断研究（Layer A/B）
独立した事後診断。事前封印された昇格用レースを除外し、本番判定や配分を書き換えません。
診断入力コミット: 1ff70c3866479c7e9991b5570d38360f172b5553。候補取得 124 R、封印済み除外 485 R。
定量診断データSHA: 6de01ef98909a024a806a16efd6421c93fad0dd704815a836ba38ee5d53b4b54
JRA: 適格精算 20 R、採点 0 R / 0 開催日。判定なし（標本不足または未計測）。
NAR: 適格精算 104 R、採点 47 R / 7 開催日。判定なし（標本不足または未計測）。
仮説 6 件、PR候補 0 件。


[統合研究モニターへ戻る](UNIFIED_MONITOR.md)
