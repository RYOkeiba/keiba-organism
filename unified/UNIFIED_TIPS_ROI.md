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
NAR: 稼働モデル race_relative_calibrated_v4。適格学習 644件（学習済み）、候補 なし、比較 0件。新候補なし。
前の試験: race_relative_calibrated_v4 対 非公開の研究対照、300件。
昇格後監視: 標本不足（221件）。自動切戻しなし。前版の保存済み証跡と再現結果の照合が必要。

## 当日・今後の予想（JST）
| 発走 | 場コード・レース | 状態 | モデル | 印・馬名・勝率 | S5の仮想配分・理由／S1の対照 |
|---|---|---|---|---|---|
| 12-23 10:40 | NAR 27 / 1R | 発走前ロック | race_relative_calibrated_v4 / S1_equal_5types | ◎1 ヤシロボーイ 36.6% / ○7 ランボシ 13.2% / ▲2 フェイスナイン 12.1% / △9 グランロゼ 8.9% / ★6 メイショウセツゲツ 7.0% | 単勝 1 ¥2,000 / 複勝 1 ¥3,000 / 馬連 1-7 ¥700 / 馬連 1-2 ¥700 / 馬連 1-9 ¥600 / ワイド 1-7 ¥1,500 / ワイド 1-2 ¥1,500。未投資 ¥0。三連複を外し、単勝2,000円・複勝3,000円・馬連2,000円・ワイド3,000円。 |
| 12-23 10:40 | NAR 27 / 1R | 発走前ロック | race_relative_calibrated_v4 / S5_adaptive_allocator | ◎1 ヤシロボーイ 36.6% / ○7 ランボシ 13.2% / ▲2 フェイスナイン 12.1% / △9 グランロゼ 8.9% / ★6 メイショウセツゲツ 7.0% | ワイド 1-7 ¥2,300 / ワイド 1-2 ¥2,100 / ワイド 1-9 ¥1,600 / 馬連 1-7 ¥1,600 / 馬連 1-2 ¥1,400 / 馬連 1-9 ¥1,000。未投資 ¥0。上位が競るためワイド・馬連へ配分。 p1=0.366、上位差=0.234、エントロピー=0.852。 |
| 12-23 10:40 | NAR 27 / 1R | 発走前ロック | strong_logistic_c010_v2 / S1_equal_5types | ◎7 ランボシ 18.0% / ○1 ヤシロボーイ 15.4% / ▲9 グランロゼ 15.3% / △6 メイショウセツゲツ 9.6% / ★8 クリノコウテイ 9.0% | 単勝 7 ¥2,000 / 複勝 7 ¥3,000 / 馬連 1-7 ¥700 / 馬連 7-9 ¥700 / 馬連 6-7 ¥600 / ワイド 1-7 ¥1,500 / ワイド 7-9 ¥1,500。未投資 ¥0。三連複を外し、単勝2,000円・複勝3,000円・馬連2,000円・ワイド3,000円。 |
| 12-23 10:40 | NAR 27 / 1R | 発走前ロック | strong_logistic_c010_v2 / S5_adaptive_allocator | ◎7 ランボシ 18.0% / ○1 ヤシロボーイ 15.4% / ▲9 グランロゼ 15.3% / △6 メイショウセツゲツ 9.6% / ★8 クリノコウテイ 9.0% | 複勝 7 ¥6,000 / ワイド 1-7 ¥1,500 / ワイド 7-9 ¥1,500 / 単勝 7 ¥1,000。未投資 ¥0。一様・横並びなので、複勝6,000円・ワイド3,000円・単勝1,000円を仮想配分。 p1=0.180、上位差=0.026、エントロピー=0.957。 |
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
| 12-25 12:05 | NAR 22 / 1R | 未ロック | ― | ― | ― |
| 12-25 12:10 | NAR 18 / 1R | 未ロック | ― | ― | ― |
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
| NAR | baseline | S1_equal_5types | 273 | 0.0% | 61.2% | 34.4% | 2730000 | 4000 | 1932120 | -793880 | -29.1%（版混在・区間なし） | 807860 | 93.42 | -0.312 |
| NAR | baseline | S2_core_low_variance | 273 | 0.0% | 61.2% | 28.2% | 2730000 | 1500 | 1924300 | -804200 | -29.5%（版混在・区間なし） | 818300 | 69.87 | -0.422 |
| NAR | baseline | S3_quinella_wide_focus | 273 | 0.0% | 55.7% | 27.1% | 2730000 | 9400 | 1996710 | -723890 | -26.6%（版混在・区間なし） | 745470 | 151.26 | -0.176 |
| NAR | baseline | S4_trio_leverage | 273 | 0.0% | 61.2% | 26.7% | 2730000 | 1000 | 1958800 | -770200 | -28.2%（版混在・区間なし） | 793800 | 80.21 | -0.352 |
| NAR | baseline | S5_adaptive_allocator | 273 | 0.0% | 57.1% | 30.8% | 2730000 | 6000 | 1910040 | -813960 | -29.9%（版混在・区間なし） | 832760 | 148.75 | -0.201 |
| NAR | shadow | S1_equal_5types | 642 | 0.0% | 58.2% | 35.2% | 6420000 | 116200 | 4542600 | -1761200 | -27.9%（版混在・区間なし） | 1778860 | 136.01 | -0.205 |
| NAR | shadow | S2_core_low_variance | 642 | 0.0% | 58.2% | 29.0% | 6420000 | 113000 | 4742150 | -1564850 | -24.8%（版混在・区間なし） | 1621650 | 110.33 | -0.225 |
| NAR | shadow | S3_quinella_wide_focus | 642 | 0.0% | 48.5% | 27.7% | 6420000 | 125400 | 4609140 | -1685460 | -26.8%（版混在・区間なし） | 1834600 | 220.40 | -0.120 |
| NAR | shadow | S4_trio_leverage | 642 | 0.0% | 58.2% | 29.0% | 6420000 | 112000 | 4859140 | -1448860 | -23.0%（版混在・区間なし） | 1648500 | 135.26 | -0.169 |
| NAR | shadow | S5_adaptive_allocator | 642 | 0.0% | 49.3% | 24.7% | 6420000 | 119800 | 4541220 | -1758980 | -27.9%（版混在・区間なし） | 1807490 | 153.06 | -0.179 |
| TOTAL | baseline | S1_equal_5types | 273 | 0.0% | 61.2% | 34.4% | 2730000 | 4000 | 1932120 | -793880 | -29.1%（版混在・区間なし） | 807860 | 93.42 | -0.312 |
| TOTAL | baseline | S2_core_low_variance | 273 | 0.0% | 61.2% | 28.2% | 2730000 | 1500 | 1924300 | -804200 | -29.5%（版混在・区間なし） | 818300 | 69.87 | -0.422 |
| TOTAL | baseline | S3_quinella_wide_focus | 273 | 0.0% | 55.7% | 27.1% | 2730000 | 9400 | 1996710 | -723890 | -26.6%（版混在・区間なし） | 745470 | 151.26 | -0.176 |
| TOTAL | baseline | S4_trio_leverage | 273 | 0.0% | 61.2% | 26.7% | 2730000 | 1000 | 1958800 | -770200 | -28.2%（版混在・区間なし） | 793800 | 80.21 | -0.352 |
| TOTAL | baseline | S5_adaptive_allocator | 273 | 0.0% | 57.1% | 30.8% | 2730000 | 6000 | 1910040 | -813960 | -29.9%（版混在・区間なし） | 832760 | 148.75 | -0.201 |
| TOTAL | shadow | S1_equal_5types | 678 | 0.0% | 57.3% | 33.9% | 6780000 | 116200 | 4866330 | -1797470 | -27.0%（版混在・区間なし） | 1835960 | 139.75 | -0.193 |
| TOTAL | shadow | S2_core_low_variance | 678 | 0.0% | 57.3% | 27.9% | 6780000 | 113000 | 5085950 | -1581050 | -23.7%（版混在・区間なし） | 1621650 | 112.68 | -0.210 |
| TOTAL | shadow | S3_quinella_wide_focus | 678 | 0.0% | 47.7% | 26.5% | 6780000 | 125400 | 5123800 | -1530800 | -23.0%（版混在・区間なし） | 1844360 | 235.01 | -0.097 |
| TOTAL | shadow | S4_trio_leverage | 678 | 0.0% | 55.9% | 27.9% | 6780000 | 112000 | 4915340 | -1752660 | -26.3%（版混在・区間なし） | 1752660 | 132.57 | -0.198 |
| TOTAL | shadow | S5_adaptive_allocator | 678 | 0.0% | 48.4% | 23.7% | 6780000 | 119800 | 4937960 | -1722240 | -25.9%（版混在・区間なし） | 1827560 | 161.81 | -0.157 |
| JRA | shadow | S6_equalized_win | 23 | 0.0% | 52.2% | 17.4% | 230000 | 0 | 238650 | 8650 | 3.8%（標本不足） | 70240 | 176.74 | 0.021 |
| NAR | baseline | S6_equalized_win | 247 | 0.0% | 83.0% | 62.8% | 2470000 | 2000 | 1784830 | -683170 | -27.7%（-31.8%〜-23.5%） | 687450 | 50.52 | -0.548 |
| NAR | shadow | S6_equalized_win | 563 | 0.0% | 78.3% | 53.8% | 5630000 | 58100 | 4277730 | -1294170 | -23.2%（版混在・区間なし） | 1370850 | 76.88 | -0.303 |
| TOTAL | baseline | S6_equalized_win | 247 | 0.0% | 83.0% | 62.8% | 2470000 | 2000 | 1784830 | -683170 | -27.7%（-31.8%〜-23.5%） | 687450 | 50.52 | -0.548 |
| TOTAL | shadow | S6_equalized_win | 586 | 0.0% | 77.3% | 52.3% | 5860000 | 58100 | 4516380 | -1285520 | -22.2%（版混在・区間なし） | 1370850 | 82.99 | -0.268 |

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
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v2 | S2_core_low_variance | 273 | 0.0% | 61.2% | 28.2% | 2730000 | 1500 | 1924300 | -804200 | -29.5%（-36.8%〜-19.5%） | 818300 | 69.87 | -0.422 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v2 | S3_quinella_wide_focus | 273 | 0.0% | 55.7% | 27.1% | 2730000 | 9400 | 1996710 | -723890 | -26.6%（-42.0%〜-1.3%） | 745470 | 151.26 | -0.176 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v2 | S4_trio_leverage | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v2 | S5_adaptive_allocator | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v3 | S1_equal_5types | 273 | 0.0% | 61.2% | 34.4% | 2730000 | 4000 | 1932120 | -793880 | -29.1%（-39.1%〜-13.1%） | 807860 | 93.42 | -0.312 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v3 | S2_core_low_variance | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v3 | S3_quinella_wide_focus | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v3 | S4_trio_leverage | 273 | 0.0% | 61.2% | 26.7% | 2730000 | 1000 | 1958800 | -770200 | -28.2%（-36.5%〜-16.6%） | 793800 | 80.21 | -0.352 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v3 | S5_adaptive_allocator | 273 | 0.0% | 57.1% | 30.8% | 2730000 | 6000 | 1910040 | -813960 | -29.9%（-44.4%〜-4.8%） | 832760 | 148.75 | -0.201 |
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
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v2 | S2_core_low_variance | 273 | 0.0% | 55.7% | 28.2% | 2730000 | 1500 | 2082050 | -646450 | -23.7%（-41.8%〜-7.5%） | 646450 | 129.92 | -0.181 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v2 | S3_quinella_wide_focus | 273 | 0.0% | 45.1% | 27.8% | 2730000 | 9200 | 2206660 | -514140 | -18.9%（-53.7%〜31.8%） | 590450 | 310.44 | -0.059 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v2 | S4_trio_leverage | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v2 | S5_adaptive_allocator | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v3 | S1_equal_5types | 273 | 0.0% | 55.7% | 35.5% | 2730000 | 3400 | 2076060 | -650540 | -23.9%（-45.1%〜3.7%） | 650540 | 179.24 | -0.132 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v3 | S2_core_low_variance | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v3 | S3_quinella_wide_focus | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v3 | S4_trio_leverage | 273 | 0.0% | 55.7% | 29.3% | 2730000 | 1000 | 2098300 | -630700 | -23.1%（-41.3%〜-3.6%） | 630700 | 141.38 | -0.162 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v3 | S5_adaptive_allocator | 273 | 0.0% | 47.3% | 24.9% | 2730000 | 4900 | 2192900 | -532200 | -19.5%（-43.3%〜2.6%） | 546060 | 199.38 | -0.091 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v2 | S1_equal_5types | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v2 | S2_core_low_variance | 273 | 0.0% | 61.2% | 28.2% | 2730000 | 1500 | 1924300 | -804200 | -29.5%（-36.8%〜-19.5%） | 818300 | 69.87 | -0.422 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v2 | S3_quinella_wide_focus | 273 | 0.0% | 55.7% | 27.1% | 2730000 | 9400 | 1996710 | -723890 | -26.6%（-42.0%〜-1.3%） | 745470 | 151.26 | -0.176 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v2 | S4_trio_leverage | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v2 | S5_adaptive_allocator | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v3 | S1_equal_5types | 273 | 0.0% | 61.2% | 34.4% | 2730000 | 4000 | 1932120 | -793880 | -29.1%（-39.1%〜-13.1%） | 807860 | 93.42 | -0.312 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v3 | S2_core_low_variance | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v3 | S3_quinella_wide_focus | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v3 | S4_trio_leverage | 273 | 0.0% | 61.2% | 26.7% | 2730000 | 1000 | 1958800 | -770200 | -28.2%（-36.5%〜-16.6%） | 793800 | 80.21 | -0.352 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v3 | S5_adaptive_allocator | 273 | 0.0% | 57.1% | 30.8% | 2730000 | 6000 | 1910040 | -813960 | -29.9%（-44.4%〜-4.8%） | 832760 | 148.75 | -0.201 |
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
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v2 | S2_core_low_variance | 273 | 0.0% | 55.7% | 28.2% | 2730000 | 1500 | 2082050 | -646450 | -23.7%（-41.8%〜-7.5%） | 646450 | 129.92 | -0.181 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v2 | S3_quinella_wide_focus | 273 | 0.0% | 45.1% | 27.8% | 2730000 | 9200 | 2206660 | -514140 | -18.9%（-53.7%〜31.8%） | 590450 | 310.44 | -0.059 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v2 | S4_trio_leverage | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v2 | S5_adaptive_allocator | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v3 | S1_equal_5types | 273 | 0.0% | 55.7% | 35.5% | 2730000 | 3400 | 2076060 | -650540 | -23.9%（-45.1%〜3.7%） | 650540 | 179.24 | -0.132 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v3 | S2_core_low_variance | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v3 | S3_quinella_wide_focus | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v3 | S4_trio_leverage | 273 | 0.0% | 55.7% | 29.3% | 2730000 | 1000 | 2098300 | -630700 | -23.1%（-41.3%〜-3.6%） | 630700 | 141.38 | -0.162 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v3 | S5_adaptive_allocator | 273 | 0.0% | 47.3% | 24.9% | 2730000 | 4900 | 2192900 | -532200 | -19.5%（-43.3%〜2.6%） | 546060 | 199.38 | -0.091 |
| JRA | shadow | race_relative_calibrated_v4 | win_odds_equalized_v1 | S6_equalized_win | 23 | 0.0% | 52.2% | 17.4% | 230000 | 0 | 238650 | 8650 | 3.8%（標本不足） | 70240 | 176.74 | 0.021 |
| NAR | baseline | race_relative_calibrated_v4 | win_odds_equalized_v1 | S6_equalized_win | 247 | 0.0% | 83.0% | 62.8% | 2470000 | 2000 | 1784830 | -683170 | -27.7%（-31.8%〜-23.5%） | 687450 | 50.52 | -0.548 |
| NAR | shadow | race_relative_calibrated_v4 | win_odds_equalized_v1 | S6_equalized_win | 316 | 0.0% | 82.3% | 59.5% | 3160000 | 55200 | 2478050 | -626750 | -20.2%（-29.4%〜-9.6%） | 722020 | 84.72 | -0.240 |
| NAR | shadow | strong_logistic_c010_v2 | win_odds_equalized_v1 | S6_equalized_win | 247 | 0.0% | 73.3% | 46.6% | 2470000 | 2900 | 1799680 | -667420 | -27.1%（-34.0%〜-19.3%） | 674170 | 65.65 | -0.412 |
| TOTAL | baseline | race_relative_calibrated_v4 | win_odds_equalized_v1 | S6_equalized_win | 247 | 0.0% | 83.0% | 62.8% | 2470000 | 2000 | 1784830 | -683170 | -27.7%（-31.8%〜-23.5%） | 687450 | 50.52 | -0.548 |
| TOTAL | shadow | race_relative_calibrated_v4 | win_odds_equalized_v1 | S6_equalized_win | 339 | 0.0% | 80.2% | 56.6% | 3390000 | 55200 | 2716700 | -618100 | -18.5%（-28.0%〜-8.0%） | 722020 | 93.72 | -0.199 |
| TOTAL | shadow | strong_logistic_c010_v2 | win_odds_equalized_v1 | S6_equalized_win | 247 | 0.0% | 73.3% | 46.6% | 2470000 | 2900 | 1799680 | -667420 | -27.1%（-34.0%〜-19.3%） | 674170 | 65.65 | -0.412 |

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
| NAR | baseline | race_relative_calibrated_v4 | 複勝 | 273 | 165 | 60.4% | 27300 | 0 | 20210 | -7090 | -26.0% | 7120 |
| NAR | baseline | race_relative_calibrated_v4 | 馬連 | 273 | 100 | 36.6% | 81900 | 400 | 61320 | -20180 | -24.8% | 22940 |
| NAR | baseline | race_relative_calibrated_v4 | 三連複 | 273 | 69 | 25.3% | 81900 | 700 | 45360 | -35840 | -44.1% | 40930 |
| NAR | baseline | race_relative_calibrated_v4 | ワイド | 273 | 136 | 49.8% | 54600 | 100 | 38160 | -16340 | -30.0% | 16860 |
| NAR | baseline | race_relative_calibrated_v4 | 単勝 | 273 | 79 | 28.9% | 27300 | 0 | 17070 | -10230 | -37.5% | 11030 |
| NAR | shadow | race_relative_calibrated_v4 | 複勝 | 369 | 213 | 59.5% | 36900 | 1100 | 29180 | -6620 | -18.5% | 7560 |
| NAR | shadow | race_relative_calibrated_v4 | 馬連 | 369 | 101 | 28.2% | 110700 | 3500 | 59990 | -47210 | -44.0% | 50860 |
| NAR | shadow | race_relative_calibrated_v4 | 三連複 | 369 | 65 | 18.2% | 110700 | 3800 | 61390 | -45510 | -42.6% | 45510 |
| NAR | shadow | race_relative_calibrated_v4 | ワイド | 369 | 146 | 40.8% | 73800 | 2300 | 52300 | -19200 | -26.9% | 22510 |
| NAR | shadow | race_relative_calibrated_v4 | 単勝 | 369 | 108 | 30.2% | 36900 | 1100 | 20830 | -14970 | -41.8% | 15140 |
| NAR | shadow | strong_logistic_c010_v2 | 複勝 | 273 | 150 | 54.9% | 27300 | 0 | 23050 | -4250 | -15.6% | 4250 |
| NAR | shadow | strong_logistic_c010_v2 | 馬連 | 273 | 67 | 24.5% | 81900 | 300 | 67190 | -14410 | -17.7% | 23080 |
| NAR | shadow | strong_logistic_c010_v2 | 三連複 | 273 | 43 | 15.8% | 81900 | 600 | 56250 | -25050 | -30.8% | 28460 |
| NAR | shadow | strong_logistic_c010_v2 | ワイド | 273 | 103 | 37.7% | 54600 | 100 | 41930 | -12570 | -23.1% | 12760 |
| NAR | shadow | strong_logistic_c010_v2 | 単勝 | 273 | 51 | 18.7% | 27300 | 0 | 15030 | -12270 | -44.9% | 14390 |
| TOTAL | baseline | race_relative_calibrated_v4 | 複勝 | 273 | 165 | 60.4% | 27300 | 0 | 20210 | -7090 | -26.0% | 7120 |
| TOTAL | baseline | race_relative_calibrated_v4 | 馬連 | 273 | 100 | 36.6% | 81900 | 400 | 61320 | -20180 | -24.8% | 22940 |
| TOTAL | baseline | race_relative_calibrated_v4 | 三連複 | 273 | 69 | 25.3% | 81900 | 700 | 45360 | -35840 | -44.1% | 40930 |
| TOTAL | baseline | race_relative_calibrated_v4 | ワイド | 273 | 136 | 49.8% | 54600 | 100 | 38160 | -16340 | -30.0% | 16860 |
| TOTAL | baseline | race_relative_calibrated_v4 | 単勝 | 273 | 79 | 28.9% | 27300 | 0 | 17070 | -10230 | -37.5% | 11030 |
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
| TOTAL | shadow | strong_logistic_c010_v2 | 複勝 | 273 | 150 | 54.9% | 27300 | 0 | 23050 | -4250 | -15.6% | 4250 |
| TOTAL | shadow | strong_logistic_c010_v2 | 馬連 | 273 | 67 | 24.5% | 81900 | 300 | 67190 | -14410 | -17.7% | 23080 |
| TOTAL | shadow | strong_logistic_c010_v2 | 三連複 | 273 | 43 | 15.8% | 81900 | 600 | 56250 | -25050 | -30.8% | 28460 |
| TOTAL | shadow | strong_logistic_c010_v2 | ワイド | 273 | 103 | 37.7% | 54600 | 100 | 41930 | -12570 | -23.1% | 12760 |
| TOTAL | shadow | strong_logistic_c010_v2 | 単勝 | 273 | 51 | 18.7% | 27300 | 0 | 15030 | -12270 | -44.9% | 14390 |

## 直近の精算（20レースまで）

| 発走 | レース | モデル | 戦略 | 印 | 確定上位 | 的中券種 | 投資 | 返還 | 払戻 | 純損益 |
|---|---|---|---|---|---|---|---|---|---|---|
| 12-22 20:50 | NAR nar-20261222-24-12 | race_relative_calibrated_v4 | S1_equal_5types | ◎10 ミスデルマー 35.2% / ○3 イニシオ 14.2% / ▲8 ミヤムーブメント 10.2% / △2 ルミナスレイナ 7.2% / ★4 クールロジック 6.3% | 1着:7番／2着:8番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 20:50 | NAR nar-20261222-24-12 | race_relative_calibrated_v4 | S2_core_low_variance | ◎10 ミスデルマー 35.2% / ○3 イニシオ 14.2% / ▲8 ミヤムーブメント 10.2% / △2 ルミナスレイナ 7.2% / ★4 クールロジック 6.3% | 1着:7番／2着:8番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 20:50 | NAR nar-20261222-24-12 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎10 ミスデルマー 35.2% / ○3 イニシオ 14.2% / ▲8 ミヤムーブメント 10.2% / △2 ルミナスレイナ 7.2% / ★4 クールロジック 6.3% | 1着:7番／2着:8番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 20:50 | NAR nar-20261222-24-12 | race_relative_calibrated_v4 | S4_trio_leverage | ◎10 ミスデルマー 35.2% / ○3 イニシオ 14.2% / ▲8 ミヤムーブメント 10.2% / △2 ルミナスレイナ 7.2% / ★4 クールロジック 6.3% | 1着:7番／2着:8番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 20:50 | NAR nar-20261222-24-12 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎10 ミスデルマー 35.2% / ○3 イニシオ 14.2% / ▲8 ミヤムーブメント 10.2% / △2 ルミナスレイナ 7.2% / ★4 クールロジック 6.3% | 1着:7番／2着:8番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 20:50 | NAR nar-20261222-24-12 | race_relative_calibrated_v4 | S6_equalized_win | ◎10 ミスデルマー 35.2% / ○3 イニシオ 14.2% / ▲8 ミヤムーブメント 10.2% / △2 ルミナスレイナ 7.2% / ★4 クールロジック 6.3% | 1着:7番／2着:8番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 20:50 | NAR nar-20261222-24-12 | strong_logistic_c010_v2 | S1_equal_5types | ◎12 マイネルアルゴー 15.1% / ○10 ミスデルマー 14.1% / ▲8 ミヤムーブメント 13.6% / △3 イニシオ 9.4% / ★1 ナムラカメコ 8.3% | 1着:7番／2着:8番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 20:50 | NAR nar-20261222-24-12 | strong_logistic_c010_v2 | S2_core_low_variance | ◎12 マイネルアルゴー 15.1% / ○10 ミスデルマー 14.1% / ▲8 ミヤムーブメント 13.6% / △3 イニシオ 9.4% / ★1 ナムラカメコ 8.3% | 1着:7番／2着:8番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 20:50 | NAR nar-20261222-24-12 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎12 マイネルアルゴー 15.1% / ○10 ミスデルマー 14.1% / ▲8 ミヤムーブメント 13.6% / △3 イニシオ 9.4% / ★1 ナムラカメコ 8.3% | 1着:7番／2着:8番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 20:50 | NAR nar-20261222-24-12 | strong_logistic_c010_v2 | S4_trio_leverage | ◎12 マイネルアルゴー 15.1% / ○10 ミスデルマー 14.1% / ▲8 ミヤムーブメント 13.6% / △3 イニシオ 9.4% / ★1 ナムラカメコ 8.3% | 1着:7番／2着:8番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 20:50 | NAR nar-20261222-24-12 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎12 マイネルアルゴー 15.1% / ○10 ミスデルマー 14.1% / ▲8 ミヤムーブメント 13.6% / △3 イニシオ 9.4% / ★1 ナムラカメコ 8.3% | 1着:7番／2着:8番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 20:50 | NAR nar-20261222-24-12 | strong_logistic_c010_v2 | S6_equalized_win | ◎12 マイネルアルゴー 15.1% / ○10 ミスデルマー 14.1% / ▲8 ミヤムーブメント 13.6% / △3 イニシオ 9.4% / ★1 ナムラカメコ 8.3% | 1着:7番／2着:8番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 20:15 | NAR nar-20261222-24-11 | race_relative_calibrated_v4 | S1_equal_5types | ◎10 ソレーヌ 35.5% / ○8 アルコパトリーナ 18.3% / ▲4 ネイティブダンス 12.8% / △1 レマンノソヨカゼ 10.0% / ★5 ロイヤルアンバー 7.4% | 1着:10番／2着:8番／3着:2番 | 単勝／複勝／馬連／ワイド | 10000 | 0 | 15530 | 5530 |
| 12-22 20:15 | NAR nar-20261222-24-11 | race_relative_calibrated_v4 | S2_core_low_variance | ◎10 ソレーヌ 35.5% / ○8 アルコパトリーナ 18.3% / ▲4 ネイティブダンス 12.8% / △1 レマンノソヨカゼ 10.0% / ★5 ロイヤルアンバー 7.4% | 1着:10番／2着:8番／3着:2番 | 複勝／単勝／ワイド | 10000 | 0 | 14150 | 4150 |
| 12-22 20:15 | NAR nar-20261222-24-11 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎10 ソレーヌ 35.5% / ○8 アルコパトリーナ 18.3% / ▲4 ネイティブダンス 12.8% / △1 レマンノソヨカゼ 10.0% / ★5 ロイヤルアンバー 7.4% | 1着:10番／2着:8番／3着:2番 | 馬連／ワイド | 10000 | 0 | 18300 | 8300 |
| 12-22 20:15 | NAR nar-20261222-24-11 | race_relative_calibrated_v4 | S4_trio_leverage | ◎10 ソレーヌ 35.5% / ○8 アルコパトリーナ 18.3% / ▲4 ネイティブダンス 12.8% / △1 レマンノソヨカゼ 10.0% / ★5 ロイヤルアンバー 7.4% | 1着:10番／2着:8番／3着:2番 | 単勝／複勝／ワイド | 10000 | 0 | 17900 | 7900 |
| 12-22 20:15 | NAR nar-20261222-24-11 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎10 ソレーヌ 35.5% / ○8 アルコパトリーナ 18.3% / ▲4 ネイティブダンス 12.8% / △1 レマンノソヨカゼ 10.0% / ★5 ロイヤルアンバー 7.4% | 1着:10番／2着:8番／3着:2番 | ワイド／馬連 | 10000 | 0 | 18300 | 8300 |
| 12-22 20:15 | NAR nar-20261222-24-11 | strong_logistic_c010_v2 | S1_equal_5types | ◎7 ナガノアリス 17.4% / ○4 ネイティブダンス 15.8% / ▲10 ソレーヌ 15.7% / △1 レマンノソヨカゼ 13.1% / ★2 フィリアアスティ 9.4% | 1着:10番／2着:8番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 20:15 | NAR nar-20261222-24-11 | strong_logistic_c010_v2 | S2_core_low_variance | ◎7 ナガノアリス 17.4% / ○4 ネイティブダンス 15.8% / ▲10 ソレーヌ 15.7% / △1 レマンノソヨカゼ 13.1% / ★2 フィリアアスティ 9.4% | 1着:10番／2着:8番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 20:15 | NAR nar-20261222-24-11 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎7 ナガノアリス 17.4% / ○4 ネイティブダンス 15.8% / ▲10 ソレーヌ 15.7% / △1 レマンノソヨカゼ 13.1% / ★2 フィリアアスティ 9.4% | 1着:10番／2着:8番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 20:15 | NAR nar-20261222-24-11 | strong_logistic_c010_v2 | S4_trio_leverage | ◎7 ナガノアリス 17.4% / ○4 ネイティブダンス 15.8% / ▲10 ソレーヌ 15.7% / △1 レマンノソヨカゼ 13.1% / ★2 フィリアアスティ 9.4% | 1着:10番／2着:8番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 20:15 | NAR nar-20261222-24-11 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎7 ナガノアリス 17.4% / ○4 ネイティブダンス 15.8% / ▲10 ソレーヌ 15.7% / △1 レマンノソヨカゼ 13.1% / ★2 フィリアアスティ 9.4% | 1着:10番／2着:8番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 19:40 | NAR nar-20261222-24-10 | race_relative_calibrated_v4 | S1_equal_5types | ◎3 イズルード 25.0% / ○12 レジーナチェリ 21.9% / ▲5 ヨッシーリオ 20.3% / △6 アオカミ 17.4% / ★10 ロングトーン 3.1% | 1着:10番／2着:5番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 19:40 | NAR nar-20261222-24-10 | race_relative_calibrated_v4 | S2_core_low_variance | ◎3 イズルード 25.0% / ○12 レジーナチェリ 21.9% / ▲5 ヨッシーリオ 20.3% / △6 アオカミ 17.4% / ★10 ロングトーン 3.1% | 1着:10番／2着:5番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 19:40 | NAR nar-20261222-24-10 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎3 イズルード 25.0% / ○12 レジーナチェリ 21.9% / ▲5 ヨッシーリオ 20.3% / △6 アオカミ 17.4% / ★10 ロングトーン 3.1% | 1着:10番／2着:5番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 19:40 | NAR nar-20261222-24-10 | race_relative_calibrated_v4 | S4_trio_leverage | ◎3 イズルード 25.0% / ○12 レジーナチェリ 21.9% / ▲5 ヨッシーリオ 20.3% / △6 アオカミ 17.4% / ★10 ロングトーン 3.1% | 1着:10番／2着:5番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 19:40 | NAR nar-20261222-24-10 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎3 イズルード 25.0% / ○12 レジーナチェリ 21.9% / ▲5 ヨッシーリオ 20.3% / △6 アオカミ 17.4% / ★10 ロングトーン 3.1% | 1着:10番／2着:5番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 19:40 | NAR nar-20261222-24-10 | race_relative_calibrated_v4 | S6_equalized_win | ◎3 イズルード 25.0% / ○12 レジーナチェリ 21.9% / ▲5 ヨッシーリオ 20.3% / △6 アオカミ 17.4% / ★10 ロングトーン 3.1% | 1着:10番／2着:5番／3着:1番 | 単勝 | 10000 | 0 | 6750 | -3250 |
| 12-22 19:40 | NAR nar-20261222-24-10 | strong_logistic_c010_v2 | S1_equal_5types | ◎6 アオカミ 21.3% / ○12 レジーナチェリ 19.5% / ▲3 イズルード 15.8% / △5 ヨッシーリオ 10.6% / ★11 スカイダンスタイム 9.3% | 1着:10番／2着:5番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 19:40 | NAR nar-20261222-24-10 | strong_logistic_c010_v2 | S2_core_low_variance | ◎6 アオカミ 21.3% / ○12 レジーナチェリ 19.5% / ▲3 イズルード 15.8% / △5 ヨッシーリオ 10.6% / ★11 スカイダンスタイム 9.3% | 1着:10番／2着:5番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 19:40 | NAR nar-20261222-24-10 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎6 アオカミ 21.3% / ○12 レジーナチェリ 19.5% / ▲3 イズルード 15.8% / △5 ヨッシーリオ 10.6% / ★11 スカイダンスタイム 9.3% | 1着:10番／2着:5番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 19:40 | NAR nar-20261222-24-10 | strong_logistic_c010_v2 | S4_trio_leverage | ◎6 アオカミ 21.3% / ○12 レジーナチェリ 19.5% / ▲3 イズルード 15.8% / △5 ヨッシーリオ 10.6% / ★11 スカイダンスタイム 9.3% | 1着:10番／2着:5番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 19:40 | NAR nar-20261222-24-10 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎6 アオカミ 21.3% / ○12 レジーナチェリ 19.5% / ▲3 イズルード 15.8% / △5 ヨッシーリオ 10.6% / ★11 スカイダンスタイム 9.3% | 1着:10番／2着:5番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 19:40 | NAR nar-20261222-24-10 | strong_logistic_c010_v2 | S6_equalized_win | ◎6 アオカミ 21.3% / ○12 レジーナチェリ 19.5% / ▲3 イズルード 15.8% / △5 ヨッシーリオ 10.6% / ★11 スカイダンスタイム 9.3% | 1着:10番／2着:5番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 19:05 | NAR nar-20261222-24-09 | race_relative_calibrated_v4 | S1_equal_5types | ◎10 ヤクジョ 48.6% / ○7 ザンテソーロ 21.0% / ▲8 パトリオットゲーム 8.0% / △12 ジェットブレイク 6.0% / ★4 シンガソング 3.8% | 1着:7番／2着:10番／3着:11番 | 複勝／馬連／ワイド | 10000 | 0 | 5710 | -4290 |
| 12-22 19:05 | NAR nar-20261222-24-09 | race_relative_calibrated_v4 | S2_core_low_variance | ◎10 ヤクジョ 48.6% / ○7 ザンテソーロ 21.0% / ▲8 パトリオットゲーム 8.0% / △12 ジェットブレイク 6.0% / ★4 シンガソング 3.8% | 1着:7番／2着:10番／3着:11番 | 複勝／ワイド | 10000 | 0 | 6800 | -3200 |
| 12-22 19:05 | NAR nar-20261222-24-09 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎10 ヤクジョ 48.6% / ○7 ザンテソーロ 21.0% / ▲8 パトリオットゲーム 8.0% / △12 ジェットブレイク 6.0% / ★4 シンガソング 3.8% | 1着:7番／2着:10番／3着:11番 | 馬連／ワイド | 10000 | 0 | 7090 | -2910 |
| 12-22 19:05 | NAR nar-20261222-24-09 | race_relative_calibrated_v4 | S4_trio_leverage | ◎10 ヤクジョ 48.6% / ○7 ザンテソーロ 21.0% / ▲8 パトリオットゲーム 8.0% / △12 ジェットブレイク 6.0% / ★4 シンガソング 3.8% | 1着:7番／2着:10番／3着:11番 | 複勝／ワイド | 10000 | 0 | 7600 | -2400 |
| 12-22 19:05 | NAR nar-20261222-24-09 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎10 ヤクジョ 48.6% / ○7 ザンテソーロ 21.0% / ▲8 パトリオットゲーム 8.0% / △12 ジェットブレイク 6.0% / ★4 シンガソング 3.8% | 1着:7番／2着:10番／3着:11番 | 馬連／複勝 | 10000 | 0 | 4340 | -5660 |
| 12-22 19:05 | NAR nar-20261222-24-09 | race_relative_calibrated_v4 | S6_equalized_win | ◎10 ヤクジョ 48.6% / ○7 ザンテソーロ 21.0% / ▲8 パトリオットゲーム 8.0% / △12 ジェットブレイク 6.0% / ★4 シンガソング 3.8% | 1着:7番／2着:10番／3着:11番 | 単勝 | 10000 | 0 | 6120 | -3880 |
| 12-22 19:05 | NAR nar-20261222-24-09 | strong_logistic_c010_v2 | S1_equal_5types | ◎7 ザンテソーロ 23.0% / ○10 ヤクジョ 17.8% / ▲4 シンガソング 13.3% / △2 オテンバムスメ 10.4% / ★11 イザベルソレイユ 6.7% | 1着:7番／2着:10番／3着:11番 | 単勝／複勝／馬連／ワイド | 10000 | 0 | 12810 | 2810 |
| 12-22 19:05 | NAR nar-20261222-24-09 | strong_logistic_c010_v2 | S2_core_low_variance | ◎7 ザンテソーロ 23.0% / ○10 ヤクジョ 17.8% / ▲4 シンガソング 13.3% / △2 オテンバムスメ 10.4% / ★11 イザベルソレイユ 6.7% | 1着:7番／2着:10番／3着:11番 | 複勝／単勝／ワイド | 10000 | 0 | 14100 | 4100 |
| 12-22 19:05 | NAR nar-20261222-24-09 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎7 ザンテソーロ 23.0% / ○10 ヤクジョ 17.8% / ▲4 シンガソング 13.3% / △2 オテンバムスメ 10.4% / ★11 イザベルソレイユ 6.7% | 1着:7番／2着:10番／3着:11番 | 馬連／ワイド | 10000 | 0 | 5210 | -4790 |
| 12-22 19:05 | NAR nar-20261222-24-09 | strong_logistic_c010_v2 | S4_trio_leverage | ◎7 ザンテソーロ 23.0% / ○10 ヤクジョ 17.8% / ▲4 シンガソング 13.3% / △2 オテンバムスメ 10.4% / ★11 イザベルソレイユ 6.7% | 1着:7番／2着:10番／3着:11番 | 単勝／複勝／ワイド | 10000 | 0 | 14800 | 4800 |
| 12-22 19:05 | NAR nar-20261222-24-09 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎7 ザンテソーロ 23.0% / ○10 ヤクジョ 17.8% / ▲4 シンガソング 13.3% / △2 オテンバムスメ 10.4% / ★11 イザベルソレイユ 6.7% | 1着:7番／2着:10番／3着:11番 | ワイド／馬連 | 10000 | 0 | 6570 | -3430 |
| 12-22 19:05 | NAR nar-20261222-24-09 | strong_logistic_c010_v2 | S6_equalized_win | ◎7 ザンテソーロ 23.0% / ○10 ヤクジョ 17.8% / ▲4 シンガソング 13.3% / △2 オテンバムスメ 10.4% / ★11 イザベルソレイユ 6.7% | 1着:7番／2着:10番／3着:11番 | 単勝 | 10000 | 0 | 5780 | -4220 |
| 12-22 18:50 | NAR nar-20261222-22-12 | race_relative_calibrated_v4 | S1_equal_5types | ◎7 カズロレアート 28.4% / ○10 リュウノタイタン 25.6% / ▲12 ワンカードフェロー 14.5% / △4 ゴールドブラボー 8.6% / ★2 テイコク 6.0% | 1着:7番／2着:12番／3着:2番 | 単勝／複勝／馬連／ワイド | 10000 | 0 | 25940 | 15940 |
| 12-22 18:50 | NAR nar-20261222-22-12 | race_relative_calibrated_v4 | S2_core_low_variance | ◎7 カズロレアート 28.4% / ○10 リュウノタイタン 25.6% / ▲12 ワンカードフェロー 14.5% / △4 ゴールドブラボー 8.6% / ★2 テイコク 6.0% | 1着:7番／2着:12番／3着:2番 | 複勝／単勝／ワイド | 10000 | 0 | 23700 | 13700 |
| 12-22 18:50 | NAR nar-20261222-22-12 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎7 カズロレアート 28.4% / ○10 リュウノタイタン 25.6% / ▲12 ワンカードフェロー 14.5% / △4 ゴールドブラボー 8.6% / ★2 テイコク 6.0% | 1着:7番／2着:12番／3着:2番 | 馬連／ワイド | 10000 | 0 | 12100 | 2100 |
| 12-22 18:50 | NAR nar-20261222-22-12 | race_relative_calibrated_v4 | S4_trio_leverage | ◎7 カズロレアート 28.4% / ○10 リュウノタイタン 25.6% / ▲12 ワンカードフェロー 14.5% / △4 ゴールドブラボー 8.6% / ★2 テイコク 6.0% | 1着:7番／2着:12番／3着:2番 | 単勝／複勝／ワイド | 10000 | 0 | 21200 | 11200 |
| 12-22 18:50 | NAR nar-20261222-22-12 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎7 カズロレアート 28.4% / ○10 リュウノタイタン 25.6% / ▲12 ワンカードフェロー 14.5% / △4 ゴールドブラボー 8.6% / ★2 テイコク 6.0% | 1着:7番／2着:12番／3着:2番 | ワイド／馬連 | 10000 | 0 | 12100 | 2100 |
| 12-22 18:50 | NAR nar-20261222-22-12 | race_relative_calibrated_v4 | S6_equalized_win | ◎7 カズロレアート 28.4% / ○10 リュウノタイタン 25.6% / ▲12 ワンカードフェロー 14.5% / △4 ゴールドブラボー 8.6% / ★2 テイコク 6.0% | 1着:7番／2着:12番／3着:2番 | 単勝 | 10000 | 0 | 7370 | -2630 |
| 12-22 18:50 | NAR nar-20261222-22-12 | strong_logistic_c010_v2 | S1_equal_5types | ◎10 リュウノタイタン 26.1% / ○12 ワンカードフェロー 15.2% / ▲7 カズロレアート 10.1% / △3 バルミーウェザー 6.7% / ★2 テイコク 6.4% | 1着:7番／2着:12番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 18:50 | NAR nar-20261222-22-12 | strong_logistic_c010_v2 | S2_core_low_variance | ◎10 リュウノタイタン 26.1% / ○12 ワンカードフェロー 15.2% / ▲7 カズロレアート 10.1% / △3 バルミーウェザー 6.7% / ★2 テイコク 6.4% | 1着:7番／2着:12番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 18:50 | NAR nar-20261222-22-12 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎10 リュウノタイタン 26.1% / ○12 ワンカードフェロー 15.2% / ▲7 カズロレアート 10.1% / △3 バルミーウェザー 6.7% / ★2 テイコク 6.4% | 1着:7番／2着:12番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 18:50 | NAR nar-20261222-22-12 | strong_logistic_c010_v2 | S4_trio_leverage | ◎10 リュウノタイタン 26.1% / ○12 ワンカードフェロー 15.2% / ▲7 カズロレアート 10.1% / △3 バルミーウェザー 6.7% / ★2 テイコク 6.4% | 1着:7番／2着:12番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 18:50 | NAR nar-20261222-22-12 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎10 リュウノタイタン 26.1% / ○12 ワンカードフェロー 15.2% / ▲7 カズロレアート 10.1% / △3 バルミーウェザー 6.7% / ★2 テイコク 6.4% | 1着:7番／2着:12番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 18:50 | NAR nar-20261222-22-12 | strong_logistic_c010_v2 | S6_equalized_win | ◎10 リュウノタイタン 26.1% / ○12 ワンカードフェロー 15.2% / ▲7 カズロレアート 10.1% / △3 バルミーウェザー 6.7% / ★2 テイコク 6.4% | 1着:7番／2着:12番／3着:2番 | 単勝 | 10000 | 0 | 8710 | -1290 |
| 12-22 18:35 | NAR nar-20261222-24-08 | race_relative_calibrated_v4 | S1_equal_5types | ◎9 イチトゼロノアイダ 52.7% / ○4 サンマイメ 17.8% / ▲6 トリスティ 8.2% / △11 パルヴェニュー 3.9% / ★10 グラスビジョン 2.9% | 1着:2番／2着:6番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 18:35 | NAR nar-20261222-24-08 | race_relative_calibrated_v4 | S2_core_low_variance | ◎9 イチトゼロノアイダ 52.7% / ○4 サンマイメ 17.8% / ▲6 トリスティ 8.2% / △11 パルヴェニュー 3.9% / ★10 グラスビジョン 2.9% | 1着:2番／2着:6番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 18:35 | NAR nar-20261222-24-08 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎9 イチトゼロノアイダ 52.7% / ○4 サンマイメ 17.8% / ▲6 トリスティ 8.2% / △11 パルヴェニュー 3.9% / ★10 グラスビジョン 2.9% | 1着:2番／2着:6番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 18:35 | NAR nar-20261222-24-08 | race_relative_calibrated_v4 | S4_trio_leverage | ◎9 イチトゼロノアイダ 52.7% / ○4 サンマイメ 17.8% / ▲6 トリスティ 8.2% / △11 パルヴェニュー 3.9% / ★10 グラスビジョン 2.9% | 1着:2番／2着:6番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 18:35 | NAR nar-20261222-24-08 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎9 イチトゼロノアイダ 52.7% / ○4 サンマイメ 17.8% / ▲6 トリスティ 8.2% / △11 パルヴェニュー 3.9% / ★10 グラスビジョン 2.9% | 1着:2番／2着:6番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 18:35 | NAR nar-20261222-24-08 | race_relative_calibrated_v4 | S6_equalized_win | ◎9 イチトゼロノアイダ 52.7% / ○4 サンマイメ 17.8% / ▲6 トリスティ 8.2% / △11 パルヴェニュー 3.9% / ★10 グラスビジョン 2.9% | 1着:2番／2着:6番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 18:35 | NAR nar-20261222-24-08 | strong_logistic_c010_v2 | S1_equal_5types | ◎9 イチトゼロノアイダ 27.0% / ○4 サンマイメ 13.6% / ▲7 アスキステソーロ 9.8% / △11 パルヴェニュー 9.4% / ★5 アカツキロットリー 7.2% | 1着:2番／2着:6番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 18:35 | NAR nar-20261222-24-08 | strong_logistic_c010_v2 | S2_core_low_variance | ◎9 イチトゼロノアイダ 27.0% / ○4 サンマイメ 13.6% / ▲7 アスキステソーロ 9.8% / △11 パルヴェニュー 9.4% / ★5 アカツキロットリー 7.2% | 1着:2番／2着:6番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 18:35 | NAR nar-20261222-24-08 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎9 イチトゼロノアイダ 27.0% / ○4 サンマイメ 13.6% / ▲7 アスキステソーロ 9.8% / △11 パルヴェニュー 9.4% / ★5 アカツキロットリー 7.2% | 1着:2番／2着:6番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 18:35 | NAR nar-20261222-24-08 | strong_logistic_c010_v2 | S4_trio_leverage | ◎9 イチトゼロノアイダ 27.0% / ○4 サンマイメ 13.6% / ▲7 アスキステソーロ 9.8% / △11 パルヴェニュー 9.4% / ★5 アカツキロットリー 7.2% | 1着:2番／2着:6番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 18:35 | NAR nar-20261222-24-08 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎9 イチトゼロノアイダ 27.0% / ○4 サンマイメ 13.6% / ▲7 アスキステソーロ 9.8% / △11 パルヴェニュー 9.4% / ★5 アカツキロットリー 7.2% | 1着:2番／2着:6番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 18:35 | NAR nar-20261222-24-08 | strong_logistic_c010_v2 | S6_equalized_win | ◎9 イチトゼロノアイダ 27.0% / ○4 サンマイメ 13.6% / ▲7 アスキステソーロ 9.8% / △11 パルヴェニュー 9.4% / ★5 アカツキロットリー 7.2% | 1着:2番／2着:6番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 18:20 | NAR nar-20261222-18-12 | race_relative_calibrated_v4 | S1_equal_5types | ◎6 ヴルールドロワ 38.3% / ○2 タフコール 15.3% / ▲1 ウォークアップ 15.3% / △7 ジャスパージェット 12.7% / ★8 サヨノゴーステッド 6.1% | 1着:1番／2着:6番／3着:10番 | 複勝／馬連／ワイド | 10000 | 0 | 8410 | -1590 |
| 12-22 18:20 | NAR nar-20261222-18-12 | race_relative_calibrated_v4 | S2_core_low_variance | ◎6 ヴルールドロワ 38.3% / ○2 タフコール 15.3% / ▲1 ウォークアップ 15.3% / △7 ジャスパージェット 12.7% / ★8 サヨノゴーステッド 6.1% | 1着:1番／2着:6番／3着:10番 | 複勝／ワイド | 10000 | 0 | 9050 | -950 |
| 12-22 18:20 | NAR nar-20261222-18-12 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎6 ヴルールドロワ 38.3% / ○2 タフコール 15.3% / ▲1 ウォークアップ 15.3% / △7 ジャスパージェット 12.7% / ★8 サヨノゴーステッド 6.1% | 1着:1番／2着:6番／3着:10番 | 馬連／ワイド | 10000 | 0 | 7490 | -2510 |
| 12-22 18:20 | NAR nar-20261222-18-12 | race_relative_calibrated_v4 | S4_trio_leverage | ◎6 ヴルールドロワ 38.3% / ○2 タフコール 15.3% / ▲1 ウォークアップ 15.3% / △7 ジャスパージェット 12.7% / ★8 サヨノゴーステッド 6.1% | 1着:1番／2着:6番／3着:10番 | 複勝／ワイド | 10000 | 0 | 6900 | -3100 |
| 12-22 18:20 | NAR nar-20261222-18-12 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎6 ヴルールドロワ 38.3% / ○2 タフコール 15.3% / ▲1 ウォークアップ 15.3% / △7 ジャスパージェット 12.7% / ★8 サヨノゴーステッド 6.1% | 1着:1番／2着:6番／3着:10番 | 馬連／複勝 | 10000 | 0 | 5400 | -4600 |
| 12-22 18:20 | NAR nar-20261222-18-12 | race_relative_calibrated_v4 | S6_equalized_win | ◎6 ヴルールドロワ 38.3% / ○2 タフコール 15.3% / ▲1 ウォークアップ 15.3% / △7 ジャスパージェット 12.7% / ★8 サヨノゴーステッド 6.1% | 1着:1番／2着:6番／3着:10番 | 単勝 | 10000 | 0 | 7840 | -2160 |
| 12-22 18:20 | NAR nar-20261222-18-12 | strong_logistic_c010_v2 | S1_equal_5types | ◎7 ジャスパージェット 19.3% / ○6 ヴルールドロワ 14.5% / ▲2 タフコール 14.1% / △1 ウォークアップ 11.4% / ★11 サンヨウスフィーダ 10.4% | 1着:1番／2着:6番／3着:10番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 18:20 | NAR nar-20261222-18-12 | strong_logistic_c010_v2 | S2_core_low_variance | ◎7 ジャスパージェット 19.3% / ○6 ヴルールドロワ 14.5% / ▲2 タフコール 14.1% / △1 ウォークアップ 11.4% / ★11 サンヨウスフィーダ 10.4% | 1着:1番／2着:6番／3着:10番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 18:20 | NAR nar-20261222-18-12 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎7 ジャスパージェット 19.3% / ○6 ヴルールドロワ 14.5% / ▲2 タフコール 14.1% / △1 ウォークアップ 11.4% / ★11 サンヨウスフィーダ 10.4% | 1着:1番／2着:6番／3着:10番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 18:20 | NAR nar-20261222-18-12 | strong_logistic_c010_v2 | S4_trio_leverage | ◎7 ジャスパージェット 19.3% / ○6 ヴルールドロワ 14.5% / ▲2 タフコール 14.1% / △1 ウォークアップ 11.4% / ★11 サンヨウスフィーダ 10.4% | 1着:1番／2着:6番／3着:10番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 18:20 | NAR nar-20261222-18-12 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎7 ジャスパージェット 19.3% / ○6 ヴルールドロワ 14.5% / ▲2 タフコール 14.1% / △1 ウォークアップ 11.4% / ★11 サンヨウスフィーダ 10.4% | 1着:1番／2着:6番／3着:10番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 18:20 | NAR nar-20261222-18-12 | strong_logistic_c010_v2 | S6_equalized_win | ◎7 ジャスパージェット 19.3% / ○6 ヴルールドロワ 14.5% / ▲2 タフコール 14.1% / △1 ウォークアップ 11.4% / ★11 サンヨウスフィーダ 10.4% | 1着:1番／2着:6番／3着:10番 | 単勝 | 10000 | 0 | 8160 | -1840 |
| 12-22 18:15 | NAR nar-20261222-22-11 | race_relative_calibrated_v4 | S1_equal_5types | ◎3 サンシップ 31.9% / ○11 トウショウクラウド 20.5% / ▲1 ハイエストポイント 17.5% / △7 ピースオーシャン 14.1% / ★6 エコロブレード 7.6% | 1着:5番／2着:2番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 18:15 | NAR nar-20261222-22-11 | race_relative_calibrated_v4 | S2_core_low_variance | ◎3 サンシップ 31.9% / ○11 トウショウクラウド 20.5% / ▲1 ハイエストポイント 17.5% / △7 ピースオーシャン 14.1% / ★6 エコロブレード 7.6% | 1着:5番／2着:2番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 18:15 | NAR nar-20261222-22-11 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎3 サンシップ 31.9% / ○11 トウショウクラウド 20.5% / ▲1 ハイエストポイント 17.5% / △7 ピースオーシャン 14.1% / ★6 エコロブレード 7.6% | 1着:5番／2着:2番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 18:15 | NAR nar-20261222-22-11 | race_relative_calibrated_v4 | S4_trio_leverage | ◎3 サンシップ 31.9% / ○11 トウショウクラウド 20.5% / ▲1 ハイエストポイント 17.5% / △7 ピースオーシャン 14.1% / ★6 エコロブレード 7.6% | 1着:5番／2着:2番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 18:15 | NAR nar-20261222-22-11 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎3 サンシップ 31.9% / ○11 トウショウクラウド 20.5% / ▲1 ハイエストポイント 17.5% / △7 ピースオーシャン 14.1% / ★6 エコロブレード 7.6% | 1着:5番／2着:2番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 18:15 | NAR nar-20261222-22-11 | race_relative_calibrated_v4 | S6_equalized_win | ◎3 サンシップ 31.9% / ○11 トウショウクラウド 20.5% / ▲1 ハイエストポイント 17.5% / △7 ピースオーシャン 14.1% / ★6 エコロブレード 7.6% | 1着:5番／2着:2番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 18:15 | NAR nar-20261222-22-11 | strong_logistic_c010_v2 | S1_equal_5types | ◎11 トウショウクラウド 17.0% / ○3 サンシップ 16.9% / ▲6 エコロブレード 15.8% / △7 ピースオーシャン 11.5% / ★2 ハクサンハナビ 10.2% | 1着:5番／2着:2番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 18:15 | NAR nar-20261222-22-11 | strong_logistic_c010_v2 | S2_core_low_variance | ◎11 トウショウクラウド 17.0% / ○3 サンシップ 16.9% / ▲6 エコロブレード 15.8% / △7 ピースオーシャン 11.5% / ★2 ハクサンハナビ 10.2% | 1着:5番／2着:2番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 18:15 | NAR nar-20261222-22-11 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎11 トウショウクラウド 17.0% / ○3 サンシップ 16.9% / ▲6 エコロブレード 15.8% / △7 ピースオーシャン 11.5% / ★2 ハクサンハナビ 10.2% | 1着:5番／2着:2番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 18:15 | NAR nar-20261222-22-11 | strong_logistic_c010_v2 | S4_trio_leverage | ◎11 トウショウクラウド 17.0% / ○3 サンシップ 16.9% / ▲6 エコロブレード 15.8% / △7 ピースオーシャン 11.5% / ★2 ハクサンハナビ 10.2% | 1着:5番／2着:2番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 18:15 | NAR nar-20261222-22-11 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎11 トウショウクラウド 17.0% / ○3 サンシップ 16.9% / ▲6 エコロブレード 15.8% / △7 ピースオーシャン 11.5% / ★2 ハクサンハナビ 10.2% | 1着:5番／2着:2番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 18:15 | NAR nar-20261222-22-11 | strong_logistic_c010_v2 | S6_equalized_win | ◎11 トウショウクラウド 17.0% / ○3 サンシップ 16.9% / ▲6 エコロブレード 15.8% / △7 ピースオーシャン 11.5% / ★2 ハクサンハナビ 10.2% | 1着:5番／2着:2番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 18:00 | NAR nar-20261222-24-07 | race_relative_calibrated_v4 | S1_equal_5types | ◎10 ナックスプレンダー 53.2% / ○2 ガーニュ 30.6% / ▲6 スカイレックス 4.1% / △3 エーティータキオン 2.4% / ★4 リョウライライ 2.1% | 1着:10番／2着:2番／3着:6番 | 単勝／複勝／馬連／ワイド | 10000 | 0 | 13930 | 3930 |
| 12-22 18:00 | NAR nar-20261222-24-07 | race_relative_calibrated_v4 | S2_core_low_variance | ◎10 ナックスプレンダー 53.2% / ○2 ガーニュ 30.6% / ▲6 スカイレックス 4.1% / △3 エーティータキオン 2.4% / ★4 リョウライライ 2.1% | 1着:10番／2着:2番／3着:6番 | 複勝／単勝／ワイド | 10000 | 0 | 13400 | 3400 |
| 12-22 18:00 | NAR nar-20261222-24-07 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎10 ナックスプレンダー 53.2% / ○2 ガーニュ 30.6% / ▲6 スカイレックス 4.1% / △3 エーティータキオン 2.4% / ★4 リョウライライ 2.1% | 1着:10番／2着:2番／3着:6番 | 馬連／ワイド | 10000 | 0 | 21480 | 11480 |
| 12-22 18:00 | NAR nar-20261222-24-07 | race_relative_calibrated_v4 | S4_trio_leverage | ◎10 ナックスプレンダー 53.2% / ○2 ガーニュ 30.6% / ▲6 スカイレックス 4.1% / △3 エーティータキオン 2.4% / ★4 リョウライライ 2.1% | 1着:10番／2着:2番／3着:6番 | 単勝／複勝／ワイド | 10000 | 0 | 14000 | 4000 |
| 12-22 18:00 | NAR nar-20261222-24-07 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎10 ナックスプレンダー 53.2% / ○2 ガーニュ 30.6% / ▲6 スカイレックス 4.1% / △3 エーティータキオン 2.4% / ★4 リョウライライ 2.1% | 1着:10番／2着:2番／3着:6番 | 単勝／馬連／複勝 | 10000 | 0 | 20450 | 10450 |
| 12-22 18:00 | NAR nar-20261222-24-07 | race_relative_calibrated_v4 | S6_equalized_win | ◎10 ナックスプレンダー 53.2% / ○2 ガーニュ 30.6% / ▲6 スカイレックス 4.1% / △3 エーティータキオン 2.4% / ★4 リョウライライ 2.1% | 1着:10番／2着:2番／3着:6番 | 単勝 | 10000 | 0 | 5270 | -4730 |
| 12-22 18:00 | NAR nar-20261222-24-07 | strong_logistic_c010_v2 | S1_equal_5types | ◎10 ナックスプレンダー 36.6% / ○2 ガーニュ 21.4% / ▲4 リョウライライ 6.2% / △1 バイバイダーリン 5.6% / ★8 ブルロッソ 5.4% | 1着:10番／2着:2番／3着:6番 | 単勝／複勝／馬連／ワイド | 10000 | 0 | 11830 | 1830 |
| 12-22 18:00 | NAR nar-20261222-24-07 | strong_logistic_c010_v2 | S2_core_low_variance | ◎10 ナックスプレンダー 36.6% / ○2 ガーニュ 21.4% / ▲4 リョウライライ 6.2% / △1 バイバイダーリン 5.6% / ★8 ブルロッソ 5.4% | 1着:10番／2着:2番／3着:6番 | 複勝／単勝／ワイド | 10000 | 0 | 11300 | 1300 |
| 12-22 18:00 | NAR nar-20261222-24-07 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎10 ナックスプレンダー 36.6% / ○2 ガーニュ 21.4% / ▲4 リョウライライ 6.2% / △1 バイバイダーリン 5.6% / ★8 ブルロッソ 5.4% | 1着:10番／2着:2番／3着:6番 | 馬連／ワイド | 10000 | 0 | 16290 | 6290 |
| 12-22 18:00 | NAR nar-20261222-24-07 | strong_logistic_c010_v2 | S4_trio_leverage | ◎10 ナックスプレンダー 36.6% / ○2 ガーニュ 21.4% / ▲4 リョウライライ 6.2% / △1 バイバイダーリン 5.6% / ★8 ブルロッソ 5.4% | 1着:10番／2着:2番／3着:6番 | 単勝／複勝／ワイド | 10000 | 0 | 12600 | 2600 |
| 12-22 18:00 | NAR nar-20261222-24-07 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎10 ナックスプレンダー 36.6% / ○2 ガーニュ 21.4% / ▲4 リョウライライ 6.2% / △1 バイバイダーリン 5.6% / ★8 ブルロッソ 5.4% | 1着:10番／2着:2番／3着:6番 | ワイド／馬連 | 10000 | 0 | 16290 | 6290 |
| 12-22 18:00 | NAR nar-20261222-24-07 | strong_logistic_c010_v2 | S6_equalized_win | ◎10 ナックスプレンダー 36.6% / ○2 ガーニュ 21.4% / ▲4 リョウライライ 6.2% / △1 バイバイダーリン 5.6% / ★8 ブルロッソ 5.4% | 1着:10番／2着:2番／3着:6番 | 単勝 | 10000 | 0 | 7140 | -2860 |
| 12-22 17:45 | NAR nar-20261222-18-11 | race_relative_calibrated_v4 | S1_equal_5types | ◎1 セブンソード 21.8% / ○11 イチイチヨンノユメ 20.8% / ▲3 シンキングマハロ 14.0% / △9 ワイルドウルル 11.3% / ★7 ケンラパイド 10.3% | 1着:4番／2着:9番／3着:1番 | 複勝 | 10000 | 0 | 6600 | -3400 |
| 12-22 17:45 | NAR nar-20261222-18-11 | race_relative_calibrated_v4 | S2_core_low_variance | ◎1 セブンソード 21.8% / ○11 イチイチヨンノユメ 20.8% / ▲3 シンキングマハロ 14.0% / △9 ワイルドウルル 11.3% / ★7 ケンラパイド 10.3% | 1着:4番／2着:9番／3着:1番 | 複勝 | 10000 | 0 | 11000 | 1000 |
| 12-22 17:45 | NAR nar-20261222-18-11 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎1 セブンソード 21.8% / ○11 イチイチヨンノユメ 20.8% / ▲3 シンキングマハロ 14.0% / △9 ワイルドウルル 11.3% / ★7 ケンラパイド 10.3% | 1着:4番／2着:9番／3着:1番 | ワイド | 10000 | 0 | 7650 | -2350 |
| 12-22 17:45 | NAR nar-20261222-18-11 | race_relative_calibrated_v4 | S4_trio_leverage | ◎1 セブンソード 21.8% / ○11 イチイチヨンノユメ 20.8% / ▲3 シンキングマハロ 14.0% / △9 ワイルドウルル 11.3% / ★7 ケンラパイド 10.3% | 1着:4番／2着:9番／3着:1番 | 複勝 | 10000 | 0 | 8800 | -1200 |
| 12-22 17:45 | NAR nar-20261222-18-11 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎1 セブンソード 21.8% / ○11 イチイチヨンノユメ 20.8% / ▲3 シンキングマハロ 14.0% / △9 ワイルドウルル 11.3% / ★7 ケンラパイド 10.3% | 1着:4番／2着:9番／3着:1番 | ワイド | 10000 | 0 | 7650 | -2350 |
| 12-22 17:45 | NAR nar-20261222-18-11 | race_relative_calibrated_v4 | S6_equalized_win | ◎1 セブンソード 21.8% / ○11 イチイチヨンノユメ 20.8% / ▲3 シンキングマハロ 14.0% / △9 ワイルドウルル 11.3% / ★7 ケンラパイド 10.3% | 1着:4番／2着:9番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 17:45 | NAR nar-20261222-18-11 | strong_logistic_c010_v2 | S1_equal_5types | ◎11 イチイチヨンノユメ 20.6% / ○1 セブンソード 15.3% / ▲7 ケンラパイド 11.2% / △3 シンキングマハロ 10.8% / ★9 ワイルドウルル 10.6% | 1着:4番／2着:9番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 17:45 | NAR nar-20261222-18-11 | strong_logistic_c010_v2 | S2_core_low_variance | ◎11 イチイチヨンノユメ 20.6% / ○1 セブンソード 15.3% / ▲7 ケンラパイド 11.2% / △3 シンキングマハロ 10.8% / ★9 ワイルドウルル 10.6% | 1着:4番／2着:9番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 17:45 | NAR nar-20261222-18-11 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎11 イチイチヨンノユメ 20.6% / ○1 セブンソード 15.3% / ▲7 ケンラパイド 11.2% / △3 シンキングマハロ 10.8% / ★9 ワイルドウルル 10.6% | 1着:4番／2着:9番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 17:45 | NAR nar-20261222-18-11 | strong_logistic_c010_v2 | S4_trio_leverage | ◎11 イチイチヨンノユメ 20.6% / ○1 セブンソード 15.3% / ▲7 ケンラパイド 11.2% / △3 シンキングマハロ 10.8% / ★9 ワイルドウルル 10.6% | 1着:4番／2着:9番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 17:45 | NAR nar-20261222-18-11 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎11 イチイチヨンノユメ 20.6% / ○1 セブンソード 15.3% / ▲7 ケンラパイド 11.2% / △3 シンキングマハロ 10.8% / ★9 ワイルドウルル 10.6% | 1着:4番／2着:9番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 17:45 | NAR nar-20261222-18-11 | strong_logistic_c010_v2 | S6_equalized_win | ◎11 イチイチヨンノユメ 20.6% / ○1 セブンソード 15.3% / ▲7 ケンラパイド 11.2% / △3 シンキングマハロ 10.8% / ★9 ワイルドウルル 10.6% | 1着:4番／2着:9番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 17:40 | NAR nar-20261222-22-10 | race_relative_calibrated_v4 | S1_equal_5types | ◎9 デルマスソバライ 26.8% / ○8 ソングフォーユー 26.0% / ▲1 ベラジオスパーク 11.7% / △6 シャンパンスター 11.3% / ★5 リリーブライト 6.1% | 1着:6番／2着:10番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 17:40 | NAR nar-20261222-22-10 | race_relative_calibrated_v4 | S2_core_low_variance | ◎9 デルマスソバライ 26.8% / ○8 ソングフォーユー 26.0% / ▲1 ベラジオスパーク 11.7% / △6 シャンパンスター 11.3% / ★5 リリーブライト 6.1% | 1着:6番／2着:10番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 17:40 | NAR nar-20261222-22-10 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎9 デルマスソバライ 26.8% / ○8 ソングフォーユー 26.0% / ▲1 ベラジオスパーク 11.7% / △6 シャンパンスター 11.3% / ★5 リリーブライト 6.1% | 1着:6番／2着:10番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 17:40 | NAR nar-20261222-22-10 | race_relative_calibrated_v4 | S4_trio_leverage | ◎9 デルマスソバライ 26.8% / ○8 ソングフォーユー 26.0% / ▲1 ベラジオスパーク 11.7% / △6 シャンパンスター 11.3% / ★5 リリーブライト 6.1% | 1着:6番／2着:10番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 17:40 | NAR nar-20261222-22-10 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎9 デルマスソバライ 26.8% / ○8 ソングフォーユー 26.0% / ▲1 ベラジオスパーク 11.7% / △6 シャンパンスター 11.3% / ★5 リリーブライト 6.1% | 1着:6番／2着:10番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 17:40 | NAR nar-20261222-22-10 | race_relative_calibrated_v4 | S6_equalized_win | ◎9 デルマスソバライ 26.8% / ○8 ソングフォーユー 26.0% / ▲1 ベラジオスパーク 11.7% / △6 シャンパンスター 11.3% / ★5 リリーブライト 6.1% | 1着:6番／2着:10番／3着:2番 | 単勝 | 10000 | 0 | 7650 | -2350 |
| 12-22 17:40 | NAR nar-20261222-22-10 | strong_logistic_c010_v2 | S1_equal_5types | ◎8 ソングフォーユー 21.3% / ○1 ベラジオスパーク 14.9% / ▲6 シャンパンスター 12.7% / △5 リリーブライト 11.9% / ★9 デルマスソバライ 10.6% | 1着:6番／2着:10番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 17:40 | NAR nar-20261222-22-10 | strong_logistic_c010_v2 | S2_core_low_variance | ◎8 ソングフォーユー 21.3% / ○1 ベラジオスパーク 14.9% / ▲6 シャンパンスター 12.7% / △5 リリーブライト 11.9% / ★9 デルマスソバライ 10.6% | 1着:6番／2着:10番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 17:40 | NAR nar-20261222-22-10 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎8 ソングフォーユー 21.3% / ○1 ベラジオスパーク 14.9% / ▲6 シャンパンスター 12.7% / △5 リリーブライト 11.9% / ★9 デルマスソバライ 10.6% | 1着:6番／2着:10番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 17:40 | NAR nar-20261222-22-10 | strong_logistic_c010_v2 | S4_trio_leverage | ◎8 ソングフォーユー 21.3% / ○1 ベラジオスパーク 14.9% / ▲6 シャンパンスター 12.7% / △5 リリーブライト 11.9% / ★9 デルマスソバライ 10.6% | 1着:6番／2着:10番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 17:40 | NAR nar-20261222-22-10 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎8 ソングフォーユー 21.3% / ○1 ベラジオスパーク 14.9% / ▲6 シャンパンスター 12.7% / △5 リリーブライト 11.9% / ★9 デルマスソバライ 10.6% | 1着:6番／2着:10番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 17:40 | NAR nar-20261222-22-10 | strong_logistic_c010_v2 | S6_equalized_win | ◎8 ソングフォーユー 21.3% / ○1 ベラジオスパーク 14.9% / ▲6 シャンパンスター 12.7% / △5 リリーブライト 11.9% / ★9 デルマスソバライ 10.6% | 1着:6番／2着:10番／3着:2番 | 単勝 | 10000 | 0 | 7650 | -2350 |
| 12-22 17:25 | NAR nar-20261222-24-06 | race_relative_calibrated_v4 | S1_equal_5types | ◎5 アレステソーロ 47.1% / ○8 タガノアイゼン 23.8% / ▲3 ゴッドホーネット 13.0% / △9 エイシンナザレ 5.2% / ★2 カフジジャワ 3.6% | 1着:5番／2着:8番／3着:1番 | 単勝／複勝／馬連／ワイド | 10000 | 0 | 9600 | -400 |
| 12-22 17:25 | NAR nar-20261222-24-06 | race_relative_calibrated_v4 | S2_core_low_variance | ◎5 アレステソーロ 47.1% / ○8 タガノアイゼン 23.8% / ▲3 ゴッドホーネット 13.0% / △9 エイシンナザレ 5.2% / ★2 カフジジャワ 3.6% | 1着:5番／2着:8番／3着:1番 | 複勝／単勝／ワイド | 10000 | 0 | 10750 | 750 |
| 12-22 17:25 | NAR nar-20261222-24-06 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎5 アレステソーロ 47.1% / ○8 タガノアイゼン 23.8% / ▲3 ゴッドホーネット 13.0% / △9 エイシンナザレ 5.2% / ★2 カフジジャワ 3.6% | 1着:5番／2着:8番／3着:1番 | 馬連／ワイド | 10000 | 0 | 7950 | -2050 |
| 12-22 17:25 | NAR nar-20261222-24-06 | race_relative_calibrated_v4 | S4_trio_leverage | ◎5 アレステソーロ 47.1% / ○8 タガノアイゼン 23.8% / ▲3 ゴッドホーネット 13.0% / △9 エイシンナザレ 5.2% / ★2 カフジジャワ 3.6% | 1着:5番／2着:8番／3着:1番 | 単勝／複勝／ワイド | 10000 | 0 | 11900 | 1900 |
| 12-22 17:25 | NAR nar-20261222-24-06 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎5 アレステソーロ 47.1% / ○8 タガノアイゼン 23.8% / ▲3 ゴッドホーネット 13.0% / △9 エイシンナザレ 5.2% / ★2 カフジジャワ 3.6% | 1着:5番／2着:8番／3着:1番 | 単勝／馬連／複勝 | 10000 | 0 | 12250 | 2250 |
| 12-22 17:25 | NAR nar-20261222-24-06 | race_relative_calibrated_v4 | S6_equalized_win | ◎5 アレステソーロ 47.1% / ○8 タガノアイゼン 23.8% / ▲3 ゴッドホーネット 13.0% / △9 エイシンナザレ 5.2% / ★2 カフジジャワ 3.6% | 1着:5番／2着:8番／3着:1番 | 単勝 | 10000 | 0 | 7950 | -2050 |
| 12-22 17:25 | NAR nar-20261222-24-06 | strong_logistic_c010_v2 | S1_equal_5types | ◎8 タガノアイゼン 31.1% / ○5 アレステソーロ 25.0% / ▲2 カフジジャワ 7.9% / △9 エイシンナザレ 7.8% / ★3 ゴッドホーネット 7.2% | 1着:5番／2着:8番／3着:1番 | 複勝／馬連／ワイド | 10000 | 0 | 6900 | -3100 |
| 12-22 17:25 | NAR nar-20261222-24-06 | strong_logistic_c010_v2 | S2_core_low_variance | ◎8 タガノアイゼン 31.1% / ○5 アレステソーロ 25.0% / ▲2 カフジジャワ 7.9% / △9 エイシンナザレ 7.8% / ★3 ゴッドホーネット 7.2% | 1着:5番／2着:8番／3着:1番 | 複勝／ワイド | 10000 | 0 | 8250 | -1750 |
| 12-22 17:25 | NAR nar-20261222-24-06 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎8 タガノアイゼン 31.1% / ○5 アレステソーロ 25.0% / ▲2 カフジジャワ 7.9% / △9 エイシンナザレ 7.8% / ★3 ゴッドホーネット 7.2% | 1着:5番／2着:8番／3着:1番 | 馬連／ワイド | 10000 | 0 | 9000 | -1000 |
| 12-22 17:25 | NAR nar-20261222-24-06 | strong_logistic_c010_v2 | S4_trio_leverage | ◎8 タガノアイゼン 31.1% / ○5 アレステソーロ 25.0% / ▲2 カフジジャワ 7.9% / △9 エイシンナザレ 7.8% / ★3 ゴッドホーネット 7.2% | 1着:5番／2着:8番／3着:1番 | 複勝／ワイド | 10000 | 0 | 9300 | -700 |
| 12-22 17:25 | NAR nar-20261222-24-06 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎8 タガノアイゼン 31.1% / ○5 アレステソーロ 25.0% / ▲2 カフジジャワ 7.9% / △9 エイシンナザレ 7.8% / ★3 ゴッドホーネット 7.2% | 1着:5番／2着:8番／3着:1番 | ワイド／馬連 | 10000 | 0 | 9000 | -1000 |
| 12-22 17:25 | NAR nar-20261222-24-06 | strong_logistic_c010_v2 | S6_equalized_win | ◎8 タガノアイゼン 31.1% / ○5 アレステソーロ 25.0% / ▲2 カフジジャワ 7.9% / △9 エイシンナザレ 7.8% / ★3 ゴッドホーネット 7.2% | 1着:5番／2着:8番／3着:1番 | 単勝 | 10000 | 0 | 7950 | -2050 |
| 12-22 17:10 | NAR nar-20261222-18-10 | race_relative_calibrated_v4 | S1_equal_5types | ◎1 デアシュトゥルム 27.6% / ○12 アイリーズ 13.0% / ▲5 マロンシャンテリー 12.7% / △11 クレールジャック 10.3% / ★3 ティーズセラフ 10.0% | 1着:12番／2着:2番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 17:10 | NAR nar-20261222-18-10 | race_relative_calibrated_v4 | S2_core_low_variance | ◎1 デアシュトゥルム 27.6% / ○12 アイリーズ 13.0% / ▲5 マロンシャンテリー 12.7% / △11 クレールジャック 10.3% / ★3 ティーズセラフ 10.0% | 1着:12番／2着:2番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 17:10 | NAR nar-20261222-18-10 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎1 デアシュトゥルム 27.6% / ○12 アイリーズ 13.0% / ▲5 マロンシャンテリー 12.7% / △11 クレールジャック 10.3% / ★3 ティーズセラフ 10.0% | 1着:12番／2着:2番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 17:10 | NAR nar-20261222-18-10 | race_relative_calibrated_v4 | S4_trio_leverage | ◎1 デアシュトゥルム 27.6% / ○12 アイリーズ 13.0% / ▲5 マロンシャンテリー 12.7% / △11 クレールジャック 10.3% / ★3 ティーズセラフ 10.0% | 1着:12番／2着:2番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 17:10 | NAR nar-20261222-18-10 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎1 デアシュトゥルム 27.6% / ○12 アイリーズ 13.0% / ▲5 マロンシャンテリー 12.7% / △11 クレールジャック 10.3% / ★3 ティーズセラフ 10.0% | 1着:12番／2着:2番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 17:10 | NAR nar-20261222-18-10 | race_relative_calibrated_v4 | S6_equalized_win | ◎1 デアシュトゥルム 27.6% / ○12 アイリーズ 13.0% / ▲5 マロンシャンテリー 12.7% / △11 クレールジャック 10.3% / ★3 ティーズセラフ 10.0% | 1着:12番／2着:2番／3着:4番 | 単勝 | 10000 | 0 | 10200 | 200 |
| 12-22 17:10 | NAR nar-20261222-18-10 | strong_logistic_c010_v2 | S1_equal_5types | ◎12 アイリーズ 17.4% / ○2 ケンキートス 10.4% / ▲8 バウンスライト 9.9% / △10 ヨルノテイオー 9.0% / ★11 クレールジャック 8.6% | 1着:12番／2着:2番／3着:4番 | 単勝／複勝／馬連／ワイド | 10000 | 0 | 14470 | 4470 |
| 12-22 17:10 | NAR nar-20261222-18-10 | strong_logistic_c010_v2 | S2_core_low_variance | ◎12 アイリーズ 17.4% / ○2 ケンキートス 10.4% / ▲8 バウンスライト 9.9% / △10 ヨルノテイオー 9.0% / ★11 クレールジャック 8.6% | 1着:12番／2着:2番／3着:4番 | 複勝／単勝／ワイド | 10000 | 0 | 13300 | 3300 |
| 12-22 17:10 | NAR nar-20261222-18-10 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎12 アイリーズ 17.4% / ○2 ケンキートス 10.4% / ▲8 バウンスライト 9.9% / △10 ヨルノテイオー 9.0% / ★11 クレールジャック 8.6% | 1着:12番／2着:2番／3着:4番 | 馬連／ワイド | 10000 | 0 | 12600 | 2600 |
| 12-22 17:10 | NAR nar-20261222-18-10 | strong_logistic_c010_v2 | S4_trio_leverage | ◎12 アイリーズ 17.4% / ○2 ケンキートス 10.4% / ▲8 バウンスライト 9.9% / △10 ヨルノテイオー 9.0% / ★11 クレールジャック 8.6% | 1着:12番／2着:2番／3着:4番 | 単勝／複勝／ワイド | 10000 | 0 | 16000 | 6000 |
| 12-22 17:10 | NAR nar-20261222-18-10 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎12 アイリーズ 17.4% / ○2 ケンキートス 10.4% / ▲8 バウンスライト 9.9% / △10 ヨルノテイオー 9.0% / ★11 クレールジャック 8.6% | 1着:12番／2着:2番／3着:4番 | ワイド／馬連 | 10000 | 0 | 14230 | 4230 |
| 12-22 17:10 | NAR nar-20261222-18-10 | strong_logistic_c010_v2 | S6_equalized_win | ◎12 アイリーズ 17.4% / ○2 ケンキートス 10.4% / ▲8 バウンスライト 9.9% / △10 ヨルノテイオー 9.0% / ★11 クレールジャック 8.6% | 1着:12番／2着:2番／3着:4番 | 単勝 | 10000 | 0 | 9010 | -990 |
| 12-22 17:05 | NAR nar-20261222-22-09 | race_relative_calibrated_v4 | S1_equal_5types | ◎3 ラブリーネイティブ 39.0% / ○7 ギザキズラヴ 30.9% / ▲5 メイショウバリスタ 13.4% / △1 パラフローラ 8.5% / ★6 マルモズイルバア 3.2% | 1着:7番／2着:1番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 17:05 | NAR nar-20261222-22-09 | race_relative_calibrated_v4 | S2_core_low_variance | ◎3 ラブリーネイティブ 39.0% / ○7 ギザキズラヴ 30.9% / ▲5 メイショウバリスタ 13.4% / △1 パラフローラ 8.5% / ★6 マルモズイルバア 3.2% | 1着:7番／2着:1番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 17:05 | NAR nar-20261222-22-09 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎3 ラブリーネイティブ 39.0% / ○7 ギザキズラヴ 30.9% / ▲5 メイショウバリスタ 13.4% / △1 パラフローラ 8.5% / ★6 マルモズイルバア 3.2% | 1着:7番／2着:1番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 17:05 | NAR nar-20261222-22-09 | race_relative_calibrated_v4 | S4_trio_leverage | ◎3 ラブリーネイティブ 39.0% / ○7 ギザキズラヴ 30.9% / ▲5 メイショウバリスタ 13.4% / △1 パラフローラ 8.5% / ★6 マルモズイルバア 3.2% | 1着:7番／2着:1番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 17:05 | NAR nar-20261222-22-09 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎3 ラブリーネイティブ 39.0% / ○7 ギザキズラヴ 30.9% / ▲5 メイショウバリスタ 13.4% / △1 パラフローラ 8.5% / ★6 マルモズイルバア 3.2% | 1着:7番／2着:1番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 17:05 | NAR nar-20261222-22-09 | race_relative_calibrated_v4 | S6_equalized_win | ◎3 ラブリーネイティブ 39.0% / ○7 ギザキズラヴ 30.9% / ▲5 メイショウバリスタ 13.4% / △1 パラフローラ 8.5% / ★6 マルモズイルバア 3.2% | 1着:7番／2着:1番／3着:5番 | 単勝 | 10000 | 0 | 10400 | 400 |
| 12-22 17:05 | NAR nar-20261222-22-09 | strong_logistic_c010_v2 | S1_equal_5types | ◎7 ギザキズラヴ 24.0% / ○5 メイショウバリスタ 19.5% / ▲3 ラブリーネイティブ 17.9% / △1 パラフローラ 8.8% / ★6 マルモズイルバア 8.7% | 1着:7番／2着:1番／3着:5番 | 単勝／複勝／馬連／ワイド | 10000 | 0 | 9080 | -920 |
| 12-22 17:05 | NAR nar-20261222-22-09 | strong_logistic_c010_v2 | S2_core_low_variance | ◎7 ギザキズラヴ 24.0% / ○5 メイショウバリスタ 19.5% / ▲3 ラブリーネイティブ 17.9% / △1 パラフローラ 8.8% / ★6 マルモズイルバア 8.7% | 1着:7番／2着:1番／3着:5番 | 複勝／単勝／ワイド | 10000 | 0 | 10000 | 0 |
| 12-22 17:05 | NAR nar-20261222-22-09 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎7 ギザキズラヴ 24.0% / ○5 メイショウバリスタ 19.5% / ▲3 ラブリーネイティブ 17.9% / △1 パラフローラ 8.8% / ★6 マルモズイルバア 8.7% | 1着:7番／2着:1番／3着:5番 | 馬連／ワイド | 10000 | 0 | 6580 | -3420 |
| 12-22 17:05 | NAR nar-20261222-22-09 | strong_logistic_c010_v2 | S4_trio_leverage | ◎7 ギザキズラヴ 24.0% / ○5 メイショウバリスタ 19.5% / ▲3 ラブリーネイティブ 17.9% / △1 パラフローラ 8.8% / ★6 マルモズイルバア 8.7% | 1着:7番／2着:1番／3着:5番 | 単勝／複勝／ワイド | 10000 | 0 | 11400 | 1400 |
| 12-22 17:05 | NAR nar-20261222-22-09 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎7 ギザキズラヴ 24.0% / ○5 メイショウバリスタ 19.5% / ▲3 ラブリーネイティブ 17.9% / △1 パラフローラ 8.8% / ★6 マルモズイルバア 8.7% | 1着:7番／2着:1番／3着:5番 | ワイド／馬連 | 10000 | 0 | 7280 | -2720 |
| 12-22 17:05 | NAR nar-20261222-22-09 | strong_logistic_c010_v2 | S6_equalized_win | ◎7 ギザキズラヴ 24.0% / ○5 メイショウバリスタ 19.5% / ▲3 ラブリーネイティブ 17.9% / △1 パラフローラ 8.8% / ★6 マルモズイルバア 8.7% | 1着:7番／2着:1番／3着:5番 | 単勝 | 10000 | 0 | 10400 | 400 |
| 12-22 16:55 | NAR nar-20261222-24-05 | race_relative_calibrated_v4 | S1_equal_5types | ◎4 ウメミライ 77.1% / ○8 ジーティーフクフク 6.1% / ▲2 ルージュシャラポワ 3.4% / △10 ラスブリサス 2.6% / ★9 ハスカップジャム 2.0% | 1着:6番／2着:3番／3着:4番 | 複勝 | 10000 | 0 | 3300 | -6700 |
| 12-22 16:55 | NAR nar-20261222-24-05 | race_relative_calibrated_v4 | S2_core_low_variance | ◎4 ウメミライ 77.1% / ○8 ジーティーフクフク 6.1% / ▲2 ルージュシャラポワ 3.4% / △10 ラスブリサス 2.6% / ★9 ハスカップジャム 2.0% | 1着:6番／2着:3番／3着:4番 | 複勝 | 10000 | 0 | 5500 | -4500 |
| 12-22 16:55 | NAR nar-20261222-24-05 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎4 ウメミライ 77.1% / ○8 ジーティーフクフク 6.1% / ▲2 ルージュシャラポワ 3.4% / △10 ラスブリサス 2.6% / ★9 ハスカップジャム 2.0% | 1着:6番／2着:3番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 16:55 | NAR nar-20261222-24-05 | race_relative_calibrated_v4 | S4_trio_leverage | ◎4 ウメミライ 77.1% / ○8 ジーティーフクフク 6.1% / ▲2 ルージュシャラポワ 3.4% / △10 ラスブリサス 2.6% / ★9 ハスカップジャム 2.0% | 1着:6番／2着:3番／3着:4番 | 複勝 | 10000 | 0 | 4400 | -5600 |
| 12-22 16:55 | NAR nar-20261222-24-05 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎4 ウメミライ 77.1% / ○8 ジーティーフクフク 6.1% / ▲2 ルージュシャラポワ 3.4% / △10 ラスブリサス 2.6% / ★9 ハスカップジャム 2.0% | 1着:6番／2着:3番／3着:4番 | 複勝 | 10000 | 0 | 2200 | -7800 |
| 12-22 16:55 | NAR nar-20261222-24-05 | race_relative_calibrated_v4 | S6_equalized_win | ◎4 ウメミライ 77.1% / ○8 ジーティーフクフク 6.1% / ▲2 ルージュシャラポワ 3.4% / △10 ラスブリサス 2.6% / ★9 ハスカップジャム 2.0% | 1着:6番／2着:3番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 16:55 | NAR nar-20261222-24-05 | strong_logistic_c010_v2 | S1_equal_5types | ◎4 ウメミライ 37.5% / ○8 ジーティーフクフク 13.1% / ▲10 ラスブリサス 11.6% / △9 ハスカップジャム 7.7% / ★11 ソパデアホ 6.2% | 1着:6番／2着:3番／3着:4番 | 複勝 | 10000 | 0 | 3300 | -6700 |
| 12-22 16:55 | NAR nar-20261222-24-05 | strong_logistic_c010_v2 | S2_core_low_variance | ◎4 ウメミライ 37.5% / ○8 ジーティーフクフク 13.1% / ▲10 ラスブリサス 11.6% / △9 ハスカップジャム 7.7% / ★11 ソパデアホ 6.2% | 1着:6番／2着:3番／3着:4番 | 複勝 | 10000 | 0 | 5500 | -4500 |
| 12-22 16:55 | NAR nar-20261222-24-05 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎4 ウメミライ 37.5% / ○8 ジーティーフクフク 13.1% / ▲10 ラスブリサス 11.6% / △9 ハスカップジャム 7.7% / ★11 ソパデアホ 6.2% | 1着:6番／2着:3番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 16:55 | NAR nar-20261222-24-05 | strong_logistic_c010_v2 | S4_trio_leverage | ◎4 ウメミライ 37.5% / ○8 ジーティーフクフク 13.1% / ▲10 ラスブリサス 11.6% / △9 ハスカップジャム 7.7% / ★11 ソパデアホ 6.2% | 1着:6番／2着:3番／3着:4番 | 複勝 | 10000 | 0 | 4400 | -5600 |
| 12-22 16:55 | NAR nar-20261222-24-05 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎4 ウメミライ 37.5% / ○8 ジーティーフクフク 13.1% / ▲10 ラスブリサス 11.6% / △9 ハスカップジャム 7.7% / ★11 ソパデアホ 6.2% | 1着:6番／2着:3番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 16:55 | NAR nar-20261222-24-05 | strong_logistic_c010_v2 | S6_equalized_win | ◎4 ウメミライ 37.5% / ○8 ジーティーフクフク 13.1% / ▲10 ラスブリサス 11.6% / △9 ハスカップジャム 7.7% / ★11 ソパデアホ 6.2% | 1着:6番／2着:3番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 16:45 | NAR nar-20261222-27-12 | race_relative_calibrated_v4 | S1_equal_5types | ◎11 カワキタベレッタ 29.4% / ○2 グレンセロース 22.5% / ▲3 ケイアイブラック 20.3% / △8 モズタイシソウシ 14.2% / ★6 シャークリュウセイ 4.2% | 1着:3番／2着:7番／3着:11番 | 複勝／ワイド | 10000 | 0 | 6750 | -3250 |
| 12-22 16:45 | NAR nar-20261222-27-12 | race_relative_calibrated_v4 | S2_core_low_variance | ◎11 カワキタベレッタ 29.4% / ○2 グレンセロース 22.5% / ▲3 ケイアイブラック 20.3% / △8 モズタイシソウシ 14.2% / ★6 シャークリュウセイ 4.2% | 1着:3番／2着:7番／3着:11番 | 複勝／ワイド | 10000 | 0 | 9150 | -850 |
| 12-22 16:45 | NAR nar-20261222-27-12 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎11 カワキタベレッタ 29.4% / ○2 グレンセロース 22.5% / ▲3 ケイアイブラック 20.3% / △8 モズタイシソウシ 14.2% / ★6 シャークリュウセイ 4.2% | 1着:3番／2着:7番／3着:11番 | ワイド | 10000 | 0 | 4410 | -5590 |
| 12-22 16:45 | NAR nar-20261222-27-12 | race_relative_calibrated_v4 | S4_trio_leverage | ◎11 カワキタベレッタ 29.4% / ○2 グレンセロース 22.5% / ▲3 ケイアイブラック 20.3% / △8 モズタイシソウシ 14.2% / ★6 シャークリュウセイ 4.2% | 1着:3番／2着:7番／3着:11番 | 複勝／ワイド | 10000 | 0 | 6900 | -3100 |
| 12-22 16:45 | NAR nar-20261222-27-12 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎11 カワキタベレッタ 29.4% / ○2 グレンセロース 22.5% / ▲3 ケイアイブラック 20.3% / △8 モズタイシソウシ 14.2% / ★6 シャークリュウセイ 4.2% | 1着:3番／2着:7番／3着:11番 | ワイド | 10000 | 0 | 4410 | -5590 |
| 12-22 16:45 | NAR nar-20261222-27-12 | race_relative_calibrated_v4 | S6_equalized_win | ◎11 カワキタベレッタ 29.4% / ○2 グレンセロース 22.5% / ▲3 ケイアイブラック 20.3% / △8 モズタイシソウシ 14.2% / ★6 シャークリュウセイ 4.2% | 1着:3番／2着:7番／3着:11番 | 単勝 | 10000 | 0 | 7130 | -2870 |
| 12-22 16:45 | NAR nar-20261222-27-12 | strong_logistic_c010_v2 | S1_equal_5types | ◎11 カワキタベレッタ 21.3% / ○2 グレンセロース 20.0% / ▲3 ケイアイブラック 16.8% / △8 モズタイシソウシ 12.5% / ★12 サウンドアンフィニ 6.4% | 1着:3番／2着:7番／3着:11番 | 複勝／ワイド | 10000 | 0 | 6750 | -3250 |
| 12-22 16:45 | NAR nar-20261222-27-12 | strong_logistic_c010_v2 | S2_core_low_variance | ◎11 カワキタベレッタ 21.3% / ○2 グレンセロース 20.0% / ▲3 ケイアイブラック 16.8% / △8 モズタイシソウシ 12.5% / ★12 サウンドアンフィニ 6.4% | 1着:3番／2着:7番／3着:11番 | 複勝／ワイド | 10000 | 0 | 9150 | -850 |
| 12-22 16:45 | NAR nar-20261222-27-12 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎11 カワキタベレッタ 21.3% / ○2 グレンセロース 20.0% / ▲3 ケイアイブラック 16.8% / △8 モズタイシソウシ 12.5% / ★12 サウンドアンフィニ 6.4% | 1着:3番／2着:7番／3着:11番 | ワイド | 10000 | 0 | 4200 | -5800 |
| 12-22 16:45 | NAR nar-20261222-27-12 | strong_logistic_c010_v2 | S4_trio_leverage | ◎11 カワキタベレッタ 21.3% / ○2 グレンセロース 20.0% / ▲3 ケイアイブラック 16.8% / △8 モズタイシソウシ 12.5% / ★12 サウンドアンフィニ 6.4% | 1着:3番／2着:7番／3着:11番 | 複勝／ワイド | 10000 | 0 | 6900 | -3100 |
| 12-22 16:45 | NAR nar-20261222-27-12 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎11 カワキタベレッタ 21.3% / ○2 グレンセロース 20.0% / ▲3 ケイアイブラック 16.8% / △8 モズタイシソウシ 12.5% / ★12 サウンドアンフィニ 6.4% | 1着:3番／2着:7番／3着:11番 | ワイド | 10000 | 0 | 4200 | -5800 |
| 12-22 16:45 | NAR nar-20261222-27-12 | strong_logistic_c010_v2 | S6_equalized_win | ◎11 カワキタベレッタ 21.3% / ○2 グレンセロース 20.0% / ▲3 ケイアイブラック 16.8% / △8 モズタイシソウシ 12.5% / ★12 サウンドアンフィニ 6.4% | 1着:3番／2着:7番／3着:11番 | 単勝 | 10000 | 0 | 7130 | -2870 |
| 12-22 16:35 | NAR nar-20261222-18-09 | race_relative_calibrated_v4 | S1_equal_5types | ◎8 アルピノ 31.9% / ○4 ミーサーク 26.2% / ▲3 ランボー 10.6% / △12 サハラフレイバー 7.4% / ★10 エアシャロウ 5.0% | 1着:4番／2着:3番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 16:35 | NAR nar-20261222-18-09 | race_relative_calibrated_v4 | S2_core_low_variance | ◎8 アルピノ 31.9% / ○4 ミーサーク 26.2% / ▲3 ランボー 10.6% / △12 サハラフレイバー 7.4% / ★10 エアシャロウ 5.0% | 1着:4番／2着:3番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 16:35 | NAR nar-20261222-18-09 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎8 アルピノ 31.9% / ○4 ミーサーク 26.2% / ▲3 ランボー 10.6% / △12 サハラフレイバー 7.4% / ★10 エアシャロウ 5.0% | 1着:4番／2着:3番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 16:35 | NAR nar-20261222-18-09 | race_relative_calibrated_v4 | S4_trio_leverage | ◎8 アルピノ 31.9% / ○4 ミーサーク 26.2% / ▲3 ランボー 10.6% / △12 サハラフレイバー 7.4% / ★10 エアシャロウ 5.0% | 1着:4番／2着:3番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 16:35 | NAR nar-20261222-18-09 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎8 アルピノ 31.9% / ○4 ミーサーク 26.2% / ▲3 ランボー 10.6% / △12 サハラフレイバー 7.4% / ★10 エアシャロウ 5.0% | 1着:4番／2着:3番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 16:35 | NAR nar-20261222-18-09 | race_relative_calibrated_v4 | S6_equalized_win | ◎8 アルピノ 31.9% / ○4 ミーサーク 26.2% / ▲3 ランボー 10.6% / △12 サハラフレイバー 7.4% / ★10 エアシャロウ 5.0% | 1着:4番／2着:3番／3着:7番 | 単勝 | 10000 | 0 | 6150 | -3850 |
| 12-22 16:35 | NAR nar-20261222-18-09 | strong_logistic_c010_v2 | S1_equal_5types | ◎12 サハラフレイバー 20.1% / ○8 アルピノ 14.4% / ▲4 ミーサーク 11.3% / △10 エアシャロウ 10.9% / ★7 ルージュメアート 8.8% | 1着:4番／2着:3番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 16:35 | NAR nar-20261222-18-09 | strong_logistic_c010_v2 | S2_core_low_variance | ◎12 サハラフレイバー 20.1% / ○8 アルピノ 14.4% / ▲4 ミーサーク 11.3% / △10 エアシャロウ 10.9% / ★7 ルージュメアート 8.8% | 1着:4番／2着:3番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 16:35 | NAR nar-20261222-18-09 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎12 サハラフレイバー 20.1% / ○8 アルピノ 14.4% / ▲4 ミーサーク 11.3% / △10 エアシャロウ 10.9% / ★7 ルージュメアート 8.8% | 1着:4番／2着:3番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 16:35 | NAR nar-20261222-18-09 | strong_logistic_c010_v2 | S4_trio_leverage | ◎12 サハラフレイバー 20.1% / ○8 アルピノ 14.4% / ▲4 ミーサーク 11.3% / △10 エアシャロウ 10.9% / ★7 ルージュメアート 8.8% | 1着:4番／2着:3番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 16:35 | NAR nar-20261222-18-09 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎12 サハラフレイバー 20.1% / ○8 アルピノ 14.4% / ▲4 ミーサーク 11.3% / △10 エアシャロウ 10.9% / ★7 ルージュメアート 8.8% | 1着:4番／2着:3番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 16:35 | NAR nar-20261222-18-09 | strong_logistic_c010_v2 | S6_equalized_win | ◎12 サハラフレイバー 20.1% / ○8 アルピノ 14.4% / ▲4 ミーサーク 11.3% / △10 エアシャロウ 10.9% / ★7 ルージュメアート 8.8% | 1着:4番／2着:3番／3着:7番 | 単勝 | 10000 | 0 | 8100 | -1900 |
| 12-22 16:30 | NAR nar-20261222-22-08 | race_relative_calibrated_v4 | S1_equal_5types | ◎5 マイネルオラクル 38.2% / ○8 スカイプレリュード 20.7% / ▲2 ジーティートゥーリ 18.9% / △7 ジョアンズベスト 10.5% / ★3 ロージーキャンドル 3.5% | 1着:10番／2着:7番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 16:30 | NAR nar-20261222-22-08 | race_relative_calibrated_v4 | S2_core_low_variance | ◎5 マイネルオラクル 38.2% / ○8 スカイプレリュード 20.7% / ▲2 ジーティートゥーリ 18.9% / △7 ジョアンズベスト 10.5% / ★3 ロージーキャンドル 3.5% | 1着:10番／2着:7番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 16:30 | NAR nar-20261222-22-08 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎5 マイネルオラクル 38.2% / ○8 スカイプレリュード 20.7% / ▲2 ジーティートゥーリ 18.9% / △7 ジョアンズベスト 10.5% / ★3 ロージーキャンドル 3.5% | 1着:10番／2着:7番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 16:30 | NAR nar-20261222-22-08 | race_relative_calibrated_v4 | S4_trio_leverage | ◎5 マイネルオラクル 38.2% / ○8 スカイプレリュード 20.7% / ▲2 ジーティートゥーリ 18.9% / △7 ジョアンズベスト 10.5% / ★3 ロージーキャンドル 3.5% | 1着:10番／2着:7番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 16:30 | NAR nar-20261222-22-08 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎5 マイネルオラクル 38.2% / ○8 スカイプレリュード 20.7% / ▲2 ジーティートゥーリ 18.9% / △7 ジョアンズベスト 10.5% / ★3 ロージーキャンドル 3.5% | 1着:10番／2着:7番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 16:30 | NAR nar-20261222-22-08 | race_relative_calibrated_v4 | S6_equalized_win | ◎5 マイネルオラクル 38.2% / ○8 スカイプレリュード 20.7% / ▲2 ジーティートゥーリ 18.9% / △7 ジョアンズベスト 10.5% / ★3 ロージーキャンドル 3.5% | 1着:10番／2着:7番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 16:30 | NAR nar-20261222-22-08 | strong_logistic_c010_v2 | S1_equal_5types | ◎5 マイネルオラクル 31.8% / ○8 スカイプレリュード 18.8% / ▲7 ジョアンズベスト 14.4% / △2 ジーティートゥーリ 8.8% / ★1 ソルトチャンス 5.7% | 1着:10番／2着:7番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 16:30 | NAR nar-20261222-22-08 | strong_logistic_c010_v2 | S2_core_low_variance | ◎5 マイネルオラクル 31.8% / ○8 スカイプレリュード 18.8% / ▲7 ジョアンズベスト 14.4% / △2 ジーティートゥーリ 8.8% / ★1 ソルトチャンス 5.7% | 1着:10番／2着:7番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 16:30 | NAR nar-20261222-22-08 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎5 マイネルオラクル 31.8% / ○8 スカイプレリュード 18.8% / ▲7 ジョアンズベスト 14.4% / △2 ジーティートゥーリ 8.8% / ★1 ソルトチャンス 5.7% | 1着:10番／2着:7番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 16:30 | NAR nar-20261222-22-08 | strong_logistic_c010_v2 | S4_trio_leverage | ◎5 マイネルオラクル 31.8% / ○8 スカイプレリュード 18.8% / ▲7 ジョアンズベスト 14.4% / △2 ジーティートゥーリ 8.8% / ★1 ソルトチャンス 5.7% | 1着:10番／2着:7番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 16:30 | NAR nar-20261222-22-08 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎5 マイネルオラクル 31.8% / ○8 スカイプレリュード 18.8% / ▲7 ジョアンズベスト 14.4% / △2 ジーティートゥーリ 8.8% / ★1 ソルトチャンス 5.7% | 1着:10番／2着:7番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 16:30 | NAR nar-20261222-22-08 | strong_logistic_c010_v2 | S6_equalized_win | ◎5 マイネルオラクル 31.8% / ○8 スカイプレリュード 18.8% / ▲7 ジョアンズベスト 14.4% / △2 ジーティートゥーリ 8.8% / ★1 ソルトチャンス 5.7% | 1着:10番／2着:7番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 16:20 | NAR nar-20261222-24-04 | race_relative_calibrated_v4 | S1_equal_5types | ◎4 ワイルドカイザー 31.2% / ○7 ポンテヴェッキオ 24.5% / ▲5 デルマテイネ 11.7% / △1 プロットシッケンズ 11.1% / ★2 マックスハート 9.5% | 1着:2番／2着:7番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 16:20 | NAR nar-20261222-24-04 | race_relative_calibrated_v4 | S2_core_low_variance | ◎4 ワイルドカイザー 31.2% / ○7 ポンテヴェッキオ 24.5% / ▲5 デルマテイネ 11.7% / △1 プロットシッケンズ 11.1% / ★2 マックスハート 9.5% | 1着:2番／2着:7番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 16:20 | NAR nar-20261222-24-04 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎4 ワイルドカイザー 31.2% / ○7 ポンテヴェッキオ 24.5% / ▲5 デルマテイネ 11.7% / △1 プロットシッケンズ 11.1% / ★2 マックスハート 9.5% | 1着:2番／2着:7番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 16:20 | NAR nar-20261222-24-04 | race_relative_calibrated_v4 | S4_trio_leverage | ◎4 ワイルドカイザー 31.2% / ○7 ポンテヴェッキオ 24.5% / ▲5 デルマテイネ 11.7% / △1 プロットシッケンズ 11.1% / ★2 マックスハート 9.5% | 1着:2番／2着:7番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 16:20 | NAR nar-20261222-24-04 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎4 ワイルドカイザー 31.2% / ○7 ポンテヴェッキオ 24.5% / ▲5 デルマテイネ 11.7% / △1 プロットシッケンズ 11.1% / ★2 マックスハート 9.5% | 1着:2番／2着:7番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 16:20 | NAR nar-20261222-24-04 | race_relative_calibrated_v4 | S6_equalized_win | ◎4 ワイルドカイザー 31.2% / ○7 ポンテヴェッキオ 24.5% / ▲5 デルマテイネ 11.7% / △1 プロットシッケンズ 11.1% / ★2 マックスハート 9.5% | 1着:2番／2着:7番／3着:1番 | 単勝 | 10000 | 0 | 4270 | -5730 |
| 12-22 16:20 | NAR nar-20261222-24-04 | strong_logistic_c010_v2 | S1_equal_5types | ◎7 ポンテヴェッキオ 18.9% / ○5 デルマテイネ 12.6% / ▲4 ワイルドカイザー 12.0% / △1 プロットシッケンズ 11.7% / ★6 シシリアンマインド 11.1% | 1着:2番／2着:7番／3着:1番 | 複勝 | 10000 | 0 | 3000 | -7000 |
| 12-22 16:20 | NAR nar-20261222-24-04 | strong_logistic_c010_v2 | S2_core_low_variance | ◎7 ポンテヴェッキオ 18.9% / ○5 デルマテイネ 12.6% / ▲4 ワイルドカイザー 12.0% / △1 プロットシッケンズ 11.7% / ★6 シシリアンマインド 11.1% | 1着:2番／2着:7番／3着:1番 | 複勝 | 10000 | 0 | 5000 | -5000 |
| 12-22 16:20 | NAR nar-20261222-24-04 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎7 ポンテヴェッキオ 18.9% / ○5 デルマテイネ 12.6% / ▲4 ワイルドカイザー 12.0% / △1 プロットシッケンズ 11.7% / ★6 シシリアンマインド 11.1% | 1着:2番／2着:7番／3着:1番 | ワイド | 10000 | 0 | 5320 | -4680 |
| 12-22 16:20 | NAR nar-20261222-24-04 | strong_logistic_c010_v2 | S4_trio_leverage | ◎7 ポンテヴェッキオ 18.9% / ○5 デルマテイネ 12.6% / ▲4 ワイルドカイザー 12.0% / △1 プロットシッケンズ 11.7% / ★6 シシリアンマインド 11.1% | 1着:2番／2着:7番／3着:1番 | 複勝 | 10000 | 0 | 4000 | -6000 |
| 12-22 16:20 | NAR nar-20261222-24-04 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎7 ポンテヴェッキオ 18.9% / ○5 デルマテイネ 12.6% / ▲4 ワイルドカイザー 12.0% / △1 プロットシッケンズ 11.7% / ★6 シシリアンマインド 11.1% | 1着:2番／2着:7番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 16:20 | NAR nar-20261222-24-04 | strong_logistic_c010_v2 | S6_equalized_win | ◎7 ポンテヴェッキオ 18.9% / ○5 デルマテイネ 12.6% / ▲4 ワイルドカイザー 12.0% / △1 プロットシッケンズ 11.7% / ★6 シシリアンマインド 11.1% | 1着:2番／2着:7番／3着:1番 | ― | 10000 | 0 | 0 | -10000 |
| 12-22 16:10 | NAR nar-20261222-27-11 | race_relative_calibrated_v4 | S1_equal_5types | ◎6 ナリタアーマー 50.9% / ○3 リマンシテ 22.7% / ▲4 カムランベイ 7.0% / △1 アントラシート 5.6% / ★7 ドンデンガエシ 5.1% | 1着:3番／2着:6番／3着:4番 | 複勝／馬連／ワイド | 10000 | 0 | 8940 | -1060 |
| 12-22 16:10 | NAR nar-20261222-27-11 | race_relative_calibrated_v4 | S2_core_low_variance | ◎6 ナリタアーマー 50.9% / ○3 リマンシテ 22.7% / ▲4 カムランベイ 7.0% / △1 アントラシート 5.6% / ★7 ドンデンガエシ 5.1% | 1着:3番／2着:6番／3着:4番 | 複勝／ワイド | 10000 | 0 | 10100 | 100 |
| 12-22 16:10 | NAR nar-20261222-27-11 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎6 ナリタアーマー 50.9% / ○3 リマンシテ 22.7% / ▲4 カムランベイ 7.0% / △1 アントラシート 5.6% / ★7 ドンデンガエシ 5.1% | 1着:3番／2着:6番／3着:4番 | 馬連／ワイド | 10000 | 0 | 10380 | 380 |
| 12-22 16:10 | NAR nar-20261222-27-11 | race_relative_calibrated_v4 | S4_trio_leverage | ◎6 ナリタアーマー 50.9% / ○3 リマンシテ 22.7% / ▲4 カムランベイ 7.0% / △1 アントラシート 5.6% / ★7 ドンデンガエシ 5.1% | 1着:3番／2着:6番／3着:4番 | 複勝／ワイド | 10000 | 0 | 9800 | -200 |
| 12-22 16:10 | NAR nar-20261222-27-11 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎6 ナリタアーマー 50.9% / ○3 リマンシテ 22.7% / ▲4 カムランベイ 7.0% / △1 アントラシート 5.6% / ★7 ドンデンガエシ 5.1% | 1着:3番／2着:6番／3着:4番 | 馬連／複勝 | 10000 | 0 | 4400 | -5600 |
| 12-22 16:10 | NAR nar-20261222-27-11 | race_relative_calibrated_v4 | S6_equalized_win | ◎6 ナリタアーマー 50.9% / ○3 リマンシテ 22.7% / ▲4 カムランベイ 7.0% / △1 アントラシート 5.6% / ★7 ドンデンガエシ 5.1% | 1着:3番／2着:6番／3着:4番 | 単勝 | 10000 | 0 | 6890 | -3110 |
| 12-22 16:10 | NAR nar-20261222-27-11 | strong_logistic_c010_v2 | S1_equal_5types | ◎6 ナリタアーマー 22.6% / ○7 ドンデンガエシ 15.9% / ▲3 リマンシテ 12.1% / △1 アントラシート 11.8% / ★4 カムランベイ 8.8% | 1着:3番／2着:6番／3着:4番 | 複勝／馬連／ワイド | 10000 | 0 | 5640 | -4360 |
| 12-22 16:10 | NAR nar-20261222-27-11 | strong_logistic_c010_v2 | S2_core_low_variance | ◎6 ナリタアーマー 22.6% / ○7 ドンデンガエシ 15.9% / ▲3 リマンシテ 12.1% / △1 アントラシート 11.8% / ★4 カムランベイ 8.8% | 1着:3番／2着:6番／3着:4番 | 複勝／ワイド | 10000 | 0 | 6800 | -3200 |
| 12-22 16:10 | NAR nar-20261222-27-11 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎6 ナリタアーマー 22.6% / ○7 ドンデンガエシ 15.9% / ▲3 リマンシテ 12.1% / △1 アントラシート 11.8% / ★4 カムランベイ 8.8% | 1着:3番／2着:6番／3着:4番 | 馬連／ワイド | 10000 | 0 | 3600 | -6400 |
| 12-22 16:10 | NAR nar-20261222-27-11 | strong_logistic_c010_v2 | S4_trio_leverage | ◎6 ナリタアーマー 22.6% / ○7 ドンデンガエシ 15.9% / ▲3 リマンシテ 12.1% / △1 アントラシート 11.8% / ★4 カムランベイ 8.8% | 1着:3番／2着:6番／3着:4番 | 複勝／ワイド | 10000 | 0 | 5200 | -4800 |
| 12-22 16:10 | NAR nar-20261222-27-11 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎6 ナリタアーマー 22.6% / ○7 ドンデンガエシ 15.9% / ▲3 リマンシテ 12.1% / △1 アントラシート 11.8% / ★4 カムランベイ 8.8% | 1着:3番／2着:6番／3着:4番 | ワイド／馬連 | 10000 | 0 | 4920 | -5080 |
| 12-22 16:10 | NAR nar-20261222-27-11 | strong_logistic_c010_v2 | S6_equalized_win | ◎6 ナリタアーマー 22.6% / ○7 ドンデンガエシ 15.9% / ▲3 リマンシテ 12.1% / △1 アントラシート 11.8% / ★4 カムランベイ 8.8% | 1着:3番／2着:6番／3着:4番 | 単勝 | 10000 | 0 | 6890 | -3110 |


## 事後の定量診断研究（Layer A/B）
独立した事後診断。事前封印された昇格用レースを除外し、本番判定や配分を書き換えません。
診断入力コミット: fb5fc8fafe35b53f8bbad7bdbf45f14c37120bd4。候補取得 141 R、封印済み除外 561 R。
定量診断データSHA: 0f9fdbb65b491c5453ab81c9501db0e0b6b9156fedd8c2e7f924714c463d5809
JRA: 適格精算 20 R、採点 0 R / 0 開催日。判定なし（標本不足または未計測）。
NAR: 適格精算 121 R、採点 64 R / 9 開催日。診断あり。
仮説 6 件、PR候補 0 件。


[統合研究モニターへ戻る](UNIFIED_MONITOR.md)
