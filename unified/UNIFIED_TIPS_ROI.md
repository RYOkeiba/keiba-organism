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
NAR: 稼働モデル race_relative_calibrated_v4。適格学習 515件（学習済み）、候補 なし、比較 0件。新候補なし。
前の試験: race_relative_calibrated_v4 対 非公開の研究対照、300件。
昇格後監視: 標本不足（116件）。自動切戻しなし。前版の保存済み証跡と再現結果の照合が必要。

## 当日・今後の予想（JST）
| 発走 | 場コード・レース | 状態 | モデル | 印・馬名・勝率 | S5の仮想配分・理由／S1の対照 |
|---|---|---|---|---|---|
| 12-20 09:40 | JRA 07 / 1R | 窓を逃した | ― | ― | ― |
| 12-20 09:50 | JRA 06 / 1R | 窓を逃した | ― | ― | ― |
| 12-20 10:01 | JRA 09 / 1R | 窓を逃した | ― | ― | ― |
| 12-20 10:10 | JRA 07 / 2R | 窓を逃した | ― | ― | ― |
| 12-20 10:20 | JRA 06 / 2R | 窓を逃した | ― | ― | ― |
| 12-20 10:30 | JRA 09 / 2R | 窓を逃した | ― | ― | ― |
| 12-20 10:35 | NAR 11 / 1R | 精算済 | race_relative_calibrated_v4 / S1_equal_5types | ◎9 ラストフィールド 31.4% / ○5 コイコイ 14.7% / ▲1 ファミリーアイ 13.4% / △4 プロパティクシオン 10.3% / ★2 リュウノアシュラ 9.1% | 単勝 9 ¥2,000 / 複勝 9 ¥3,000 / 馬連 5-9 ¥700 / 馬連 1-9 ¥700 / 馬連 4-9 ¥600 / ワイド 5-9 ¥1,500 / ワイド 1-9 ¥1,500。未投資 ¥0。三連複を外し、単勝2,000円・複勝3,000円・馬連2,000円・ワイド3,000円。 |
| 12-20 10:35 | NAR 11 / 1R | 精算済 | race_relative_calibrated_v4 / S5_adaptive_allocator | ◎9 ラストフィールド 31.4% / ○5 コイコイ 14.7% / ▲1 ファミリーアイ 13.4% / △4 プロパティクシオン 10.3% / ★2 リュウノアシュラ 9.1% | ワイド 5-9 ¥4,200 / ワイド 1-9 ¥3,800 / 馬連 5-9 ¥800 / 馬連 1-9 ¥700 / 馬連 4-9 ¥500。未投資 ¥0。予測が分散しているため、ワイド8,000円・馬連2,000円を仮想配分。 p1=0.314、上位差=0.167、エントロピー=0.901。 |
| 12-20 10:35 | NAR 11 / 1R | 精算済 | strong_logistic_c010_v2 / S1_equal_5types | ◎1 ファミリーアイ 18.6% / ○9 ラストフィールド 15.9% / ▲4 プロパティクシオン 14.5% / △5 コイコイ 14.0% / ★2 リュウノアシュラ 12.1% | 単勝 1 ¥2,000 / 複勝 1 ¥3,000 / 馬連 1-9 ¥700 / 馬連 1-4 ¥700 / 馬連 1-5 ¥600 / ワイド 1-9 ¥1,500 / ワイド 1-4 ¥1,500。未投資 ¥0。三連複を外し、単勝2,000円・複勝3,000円・馬連2,000円・ワイド3,000円。 |
| 12-20 10:35 | NAR 11 / 1R | 精算済 | strong_logistic_c010_v2 / S5_adaptive_allocator | ◎1 ファミリーアイ 18.6% / ○9 ラストフィールド 15.9% / ▲4 プロパティクシオン 14.5% / △5 コイコイ 14.0% / ★2 リュウノアシュラ 12.1% | 複勝 1 ¥6,000 / ワイド 1-9 ¥1,600 / ワイド 1-4 ¥1,400 / 単勝 1 ¥1,000。未投資 ¥0。一様・横並びなので、複勝6,000円・ワイド3,000円・単勝1,000円を仮想配分。 p1=0.186、上位差=0.028、エントロピー=0.957。 |
| 12-20 10:40 | JRA 07 / 3R | 窓を逃した | ― | ― | ― |
| 12-20 10:50 | JRA 06 / 3R | 窓を逃した | ― | ― | ― |
| 12-20 11:00 | JRA 09 / 3R | 窓を逃した | ― | ― | ― |
| 12-20 11:10 | JRA 07 / 4R | 窓を逃した | ― | ― | ― |
| 12-20 11:10 | NAR 11 / 2R | 発走前ロック | race_relative_calibrated_v4 / S1_equal_5types | ◎2 カゾクノアイ 27.5% / ○5 ハイシエラ 17.9% / ▲1 ラブドラゴン 14.5% / △8 コハルキック 8.0% / ★4 ラディアントレイ 7.8% | 単勝 2 ¥2,000 / 複勝 2 ¥3,000 / 馬連 2-5 ¥700 / 馬連 1-2 ¥700 / 馬連 2-8 ¥600 / ワイド 2-5 ¥1,500 / ワイド 1-2 ¥1,500。未投資 ¥0。三連複を外し、単勝2,000円・複勝3,000円・馬連2,000円・ワイド3,000円。 |
| 12-20 11:10 | NAR 11 / 2R | 発走前ロック | race_relative_calibrated_v4 / S5_adaptive_allocator | ◎2 カゾクノアイ 27.5% / ○5 ハイシエラ 17.9% / ▲1 ラブドラゴン 14.5% / △8 コハルキック 8.0% / ★4 ラディアントレイ 7.8% | ワイド 2-5 ¥4,400 / ワイド 1-2 ¥3,600 / 馬連 2-5 ¥900 / 馬連 1-2 ¥700 / 馬連 2-8 ¥400。未投資 ¥0。予測が分散しているため、ワイド8,000円・馬連2,000円を仮想配分。 p1=0.275、上位差=0.096、エントロピー=0.918。 |
| 12-20 11:10 | NAR 11 / 2R | 発走前ロック | strong_logistic_c010_v2 / S1_equal_5types | ◎5 ハイシエラ 19.7% / ○2 カゾクノアイ 18.3% / ▲4 ラディアントレイ 11.0% / △6 ハルカノハル 10.9% / ★9 スイートキャンドル 10.8% | 単勝 5 ¥2,000 / 複勝 5 ¥3,000 / 馬連 2-5 ¥700 / 馬連 4-5 ¥700 / 馬連 5-6 ¥600 / ワイド 2-5 ¥1,500 / ワイド 4-5 ¥1,500。未投資 ¥0。三連複を外し、単勝2,000円・複勝3,000円・馬連2,000円・ワイド3,000円。 |
| 12-20 11:10 | NAR 11 / 2R | 発走前ロック | strong_logistic_c010_v2 / S5_adaptive_allocator | ◎5 ハイシエラ 19.7% / ○2 カゾクノアイ 18.3% / ▲4 ラディアントレイ 11.0% / △6 ハルカノハル 10.9% / ★9 スイートキャンドル 10.8% | 複勝 5 ¥6,000 / ワイド 2-5 ¥1,800 / ワイド 4-5 ¥1,200 / 単勝 5 ¥1,000。未投資 ¥0。一様・横並びなので、複勝6,000円・ワイド3,000円・単勝1,000円を仮想配分。 p1=0.197、上位差=0.014、エントロピー=0.959。 |
| 12-20 11:30 | JRA 09 / 4R | 未ロック | ― | ― | ― |
| 12-20 11:45 | NAR 11 / 3R | 未ロック | ― | ― | ― |
| 12-20 12:00 | JRA 07 / 5R | 未ロック | ― | ― | ― |
| 12-20 12:10 | JRA 06 / 5R | 未ロック | ― | ― | ― |
| 12-20 12:20 | JRA 09 / 5R | 未ロック | ― | ― | ― |
| 12-20 12:25 | NAR 11 / 4R | 未ロック | ― | ― | ― |
| 12-20 12:30 | JRA 07 / 6R | 未ロック | ― | ― | ― |
| 12-20 12:40 | JRA 06 / 6R | 未ロック | ― | ― | ― |
| 12-20 12:50 | JRA 09 / 6R | 未ロック | ― | ― | ― |
| 12-20 13:00 | JRA 07 / 7R | 未ロック | ― | ― | ― |
| 12-20 13:00 | NAR 11 / 5R | 未ロック | ― | ― | ― |
| 12-20 13:10 | JRA 06 / 7R | 未ロック | ― | ― | ― |
| 12-20 13:20 | JRA 09 / 7R | 未ロック | ― | ― | ― |
| 12-20 13:30 | JRA 07 / 8R | 未ロック | ― | ― | ― |
| 12-20 13:35 | NAR 11 / 6R | 未ロック | ― | ― | ― |
| 12-20 13:40 | JRA 06 / 8R | 未ロック | ― | ― | ― |
| 12-20 13:50 | JRA 09 / 8R | 未ロック | ― | ― | ― |
| 12-20 14:00 | JRA 07 / 9R | 未ロック | ― | ― | ― |
| 12-20 14:10 | JRA 06 / 9R | 未ロック | ― | ― | ― |
| 12-20 14:10 | NAR 11 / 7R | 未ロック | ― | ― | ― |
| 12-20 14:20 | JRA 09 / 9R | 未ロック | ― | ― | ― |
| 12-20 14:35 | JRA 07 / 10R | 未ロック | ― | ― | ― |
| 12-20 14:45 | JRA 06 / 10R | 未ロック | ― | ― | ― |
| 12-20 14:50 | NAR 11 / 8R | 未ロック | ― | ― | ― |
| 12-20 15:01 | JRA 09 / 10R | 未ロック | ― | ― | ― |
| 12-20 15:11 | JRA 07 / 11R | 未ロック | ― | ― | ― |
| 12-20 15:15 | NAR 32 / 1R | 未ロック | ― | ― | ― |
| 12-20 15:20 | JRA 06 / 11R | 未ロック | ― | ― | ― |
| 12-20 15:25 | NAR 11 / 9R | 未ロック | ― | ― | ― |
| 12-20 15:30 | NAR 31 / 1R | 未ロック | ― | ― | ― |
| 12-20 15:40 | JRA 09 / 11R | 未ロック | ― | ― | ― |
| 12-20 15:50 | NAR 32 / 2R | 未ロック | ― | ― | ― |
| 12-20 15:55 | NAR 11 / 10R | 未ロック | ― | ― | ― |
| 12-20 16:01 | JRA 07 / 12R | 未ロック | ― | ― | ― |
| 12-20 16:05 | NAR 31 / 2R | 未ロック | ― | ― | ― |
| 12-20 16:15 | JRA 06 / 12R | 未ロック | ― | ― | ― |
| 12-20 16:25 | JRA 09 / 12R | 未ロック | ― | ― | ― |
| 12-20 16:25 | NAR 32 / 3R | 未ロック | ― | ― | ― |
| 12-20 16:30 | NAR 11 / 11R | 未ロック | ― | ― | ― |
| 12-20 16:35 | NAR 31 / 3R | 未ロック | ― | ― | ― |
| 12-20 16:55 | NAR 32 / 4R | 未ロック | ― | ― | ― |
| 12-20 17:00 | NAR 11 / 12R | 未ロック | ― | ― | ― |
| 12-20 17:05 | NAR 31 / 4R | 未ロック | ― | ― | ― |
| 12-20 17:30 | NAR 32 / 5R | 未ロック | ― | ― | ― |
| 12-20 17:40 | NAR 31 / 5R | 未ロック | ― | ― | ― |
| 12-20 18:05 | NAR 32 / 6R | 未ロック | ― | ― | ― |
| 12-20 18:15 | NAR 31 / 6R | 未ロック | ― | ― | ― |
| 12-20 18:40 | NAR 32 / 7R | 未ロック | ― | ― | ― |
| 12-20 18:50 | NAR 31 / 7R | 未ロック | ― | ― | ― |
| 12-20 19:10 | NAR 32 / 8R | 未ロック | ― | ― | ― |
| 12-20 19:20 | NAR 31 / 8R | 未ロック | ― | ― | ― |
| 12-20 19:40 | NAR 32 / 9R | 未ロック | ― | ― | ― |
| 12-20 19:50 | NAR 31 / 9R | 未ロック | ― | ― | ― |
| 12-20 20:10 | NAR 32 / 10R | 未ロック | ― | ― | ― |
| 12-20 20:20 | NAR 31 / 10R | 未ロック | ― | ― | ― |
| 12-20 20:40 | NAR 32 / 11R | 未ロック | ― | ― | ― |
| 12-20 20:50 | NAR 31 / 11R | 未ロック | ― | ― | ― |
| 12-21 10:30 | NAR 11 / 1R | 未ロック | ― | ― | ― |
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
| 12-22 12:20 | NAR 18 / 1R | 未ロック | ― | ― | ― |
| 12-22 12:25 | NAR 22 / 1R | 未ロック | ― | ― | ― |
| 12-22 12:50 | NAR 18 / 2R | 未ロック | ― | ― | ― |
| 12-22 13:00 | NAR 22 / 2R | 未ロック | ― | ― | ― |
| 12-22 13:20 | NAR 18 / 3R | 未ロック | ― | ― | ― |
| 12-22 13:35 | NAR 22 / 3R | 未ロック | ― | ― | ― |
| 12-22 13:50 | NAR 18 / 4R | 未ロック | ― | ― | ― |
| 12-22 14:10 | NAR 22 / 4R | 未ロック | ― | ― | ― |
| 12-22 14:20 | NAR 18 / 5R | 未ロック | ― | ― | ― |
| 12-22 14:35 | NAR 24 / 1R | 未ロック | ― | ― | ― |
| 12-22 14:45 | NAR 22 / 5R | 未ロック | ― | ― | ― |
| 12-22 14:50 | NAR 18 / 6R | 未ロック | ― | ― | ― |
| 12-22 15:10 | NAR 24 / 2R | 未ロック | ― | ― | ― |
| 12-22 15:20 | NAR 22 / 6R | 未ロック | ― | ― | ― |
| 12-22 15:25 | NAR 18 / 7R | 未ロック | ― | ― | ― |
| 12-22 15:45 | NAR 24 / 3R | 未ロック | ― | ― | ― |
| 12-22 15:55 | NAR 22 / 7R | 未ロック | ― | ― | ― |
| 12-22 16:00 | NAR 18 / 8R | 未ロック | ― | ― | ― |
| 12-22 16:20 | NAR 24 / 4R | 未ロック | ― | ― | ― |
| 12-22 16:30 | NAR 22 / 8R | 未ロック | ― | ― | ― |
| 12-22 16:35 | NAR 18 / 9R | 未ロック | ― | ― | ― |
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
| NAR | baseline | S1_equal_5types | 144 | 0.0% | 63.9% | 36.1% | 1440000 | 1200 | 1126630 | -312170 | -21.7%（版混在・区間なし） | 326150 | 110.64 | -0.196 |
| NAR | baseline | S2_core_low_variance | 144 | 0.0% | 63.9% | 29.9% | 1440000 | 0 | 1066850 | -373150 | -25.9%（版混在・区間なし） | 387250 | 72.89 | -0.355 |
| NAR | baseline | S3_quinella_wide_focus | 144 | 0.0% | 58.3% | 29.9% | 1440000 | 4900 | 1202040 | -233060 | -16.2%（版混在・区間なし） | 341980 | 193.87 | -0.084 |
| NAR | baseline | S4_trio_leverage | 144 | 0.0% | 63.9% | 29.9% | 1440000 | 0 | 1088300 | -351700 | -24.4%（版混在・区間なし） | 375300 | 89.04 | -0.274 |
| NAR | baseline | S5_adaptive_allocator | 144 | 0.0% | 56.9% | 31.9% | 1440000 | 2500 | 1133010 | -304490 | -21.2%（版混在・区間なし） | 413590 | 190.73 | -0.111 |
| NAR | shadow | S1_equal_5types | 513 | 0.0% | 58.2% | 35.7% | 5130000 | 115600 | 3551350 | -1463050 | -29.2%（版混在・区間なし） | 1617120 | 136.95 | -0.213 |
| NAR | shadow | S2_core_low_variance | 513 | 0.0% | 58.2% | 29.9% | 5130000 | 113000 | 3721400 | -1295600 | -25.8%（版混在・区間なし） | 1366000 | 106.16 | -0.243 |
| NAR | shadow | S3_quinella_wide_focus | 513 | 0.0% | 48.2% | 28.1% | 5130000 | 122400 | 3598440 | -1409160 | -28.1%（版混在・区間なし） | 1834600 | 232.47 | -0.121 |
| NAR | shadow | S4_trio_leverage | 513 | 0.0% | 58.2% | 29.5% | 5130000 | 112000 | 3864840 | -1153160 | -23.0%（版混在・区間なし） | 1411100 | 140.17 | -0.163 |
| NAR | shadow | S5_adaptive_allocator | 513 | 0.0% | 49.2% | 25.1% | 5130000 | 119800 | 3459140 | -1551060 | -31.0%（版混在・区間なし） | 1638990 | 140.01 | -0.216 |
| TOTAL | baseline | S1_equal_5types | 144 | 0.0% | 63.9% | 36.1% | 1440000 | 1200 | 1126630 | -312170 | -21.7%（版混在・区間なし） | 326150 | 110.64 | -0.196 |
| TOTAL | baseline | S2_core_low_variance | 144 | 0.0% | 63.9% | 29.9% | 1440000 | 0 | 1066850 | -373150 | -25.9%（版混在・区間なし） | 387250 | 72.89 | -0.355 |
| TOTAL | baseline | S3_quinella_wide_focus | 144 | 0.0% | 58.3% | 29.9% | 1440000 | 4900 | 1202040 | -233060 | -16.2%（版混在・区間なし） | 341980 | 193.87 | -0.084 |
| TOTAL | baseline | S4_trio_leverage | 144 | 0.0% | 63.9% | 29.9% | 1440000 | 0 | 1088300 | -351700 | -24.4%（版混在・区間なし） | 375300 | 89.04 | -0.274 |
| TOTAL | baseline | S5_adaptive_allocator | 144 | 0.0% | 56.9% | 31.9% | 1440000 | 2500 | 1133010 | -304490 | -21.2%（版混在・区間なし） | 413590 | 190.73 | -0.111 |
| TOTAL | shadow | S1_equal_5types | 549 | 0.0% | 57.1% | 34.0% | 5490000 | 115600 | 3875080 | -1499320 | -27.9%（版混在・区間なし） | 1674220 | 141.49 | -0.197 |
| TOTAL | shadow | S2_core_low_variance | 549 | 0.0% | 57.1% | 28.4% | 5490000 | 113000 | 4065200 | -1311800 | -24.4%（版混在・区間なし） | 1366000 | 109.47 | -0.222 |
| TOTAL | shadow | S3_quinella_wide_focus | 549 | 0.0% | 47.2% | 26.6% | 5490000 | 122400 | 4113100 | -1254500 | -23.4%（版混在・区間なし） | 1844360 | 248.87 | -0.094 |
| TOTAL | shadow | S4_trio_leverage | 549 | 0.0% | 55.4% | 28.1% | 5490000 | 112000 | 3921040 | -1456960 | -27.1%（版混在・区間なし） | 1515260 | 136.60 | -0.198 |
| TOTAL | shadow | S5_adaptive_allocator | 549 | 0.0% | 48.1% | 23.8% | 5490000 | 119800 | 3855880 | -1514320 | -28.2%（版混在・区間なし） | 1659060 | 152.60 | -0.181 |
| JRA | shadow | S6_equalized_win | 23 | 0.0% | 52.2% | 17.4% | 230000 | 0 | 238650 | 8650 | 3.8%（標本不足） | 70240 | 176.74 | 0.021 |
| NAR | baseline | S6_equalized_win | 128 | 0.0% | 85.2% | 64.1% | 1280000 | 0 | 934260 | -345740 | -27.0%（標本不足） | 350020 | 48.26 | -0.560 |
| NAR | shadow | S6_equalized_win | 444 | 0.0% | 79.0% | 54.9% | 4440000 | 56200 | 3371680 | -1012120 | -23.1%（版混在・区間なし） | 1088800 | 78.41 | -0.295 |
| TOTAL | baseline | S6_equalized_win | 128 | 0.0% | 85.2% | 64.1% | 1280000 | 0 | 934260 | -345740 | -27.0%（標本不足） | 350020 | 48.26 | -0.560 |
| TOTAL | shadow | S6_equalized_win | 467 | 0.0% | 77.7% | 53.0% | 4670000 | 56200 | 3610330 | -1003470 | -21.7%（版混在・区間なし） | 1088800 | 85.83 | -0.254 |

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
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v2 | S2_core_low_variance | 144 | 0.0% | 63.9% | 29.9% | 1440000 | 0 | 1066850 | -373150 | -25.9%（標本不足） | 387250 | 72.89 | -0.355 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v2 | S3_quinella_wide_focus | 144 | 0.0% | 58.3% | 29.9% | 1440000 | 4900 | 1202040 | -233060 | -16.2%（標本不足） | 341980 | 193.87 | -0.084 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v2 | S4_trio_leverage | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v2 | S5_adaptive_allocator | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v3 | S1_equal_5types | 144 | 0.0% | 63.9% | 36.1% | 1440000 | 1200 | 1126630 | -312170 | -21.7%（標本不足） | 326150 | 110.64 | -0.196 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v3 | S2_core_low_variance | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v3 | S3_quinella_wide_focus | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v3 | S4_trio_leverage | 144 | 0.0% | 63.9% | 29.9% | 1440000 | 0 | 1088300 | -351700 | -24.4%（標本不足） | 375300 | 89.04 | -0.274 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v3 | S5_adaptive_allocator | 144 | 0.0% | 56.9% | 31.9% | 1440000 | 2500 | 1133010 | -304490 | -21.2%（標本不足） | 413590 | 190.73 | -0.111 |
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
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v2 | S2_core_low_variance | 144 | 0.0% | 53.5% | 30.6% | 1440000 | 1500 | 1061300 | -377200 | -26.2%（標本不足） | 390800 | 134.03 | -0.194 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v2 | S3_quinella_wide_focus | 144 | 0.0% | 41.0% | 29.2% | 1440000 | 6200 | 1195960 | -237840 | -16.6%（標本不足） | 590450 | 398.33 | -0.040 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v2 | S4_trio_leverage | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v2 | S5_adaptive_allocator | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v3 | S1_equal_5types | 144 | 0.0% | 53.5% | 37.5% | 1440000 | 2800 | 1084810 | -352390 | -24.5%（標本不足） | 488800 | 212.94 | -0.114 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v3 | S2_core_low_variance | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v3 | S3_quinella_wide_focus | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v3 | S4_trio_leverage | 144 | 0.0% | 53.5% | 31.2% | 1440000 | 1000 | 1104000 | -335000 | -23.3%（標本不足） | 393300 | 162.04 | -0.142 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v3 | S5_adaptive_allocator | 144 | 0.0% | 45.1% | 26.4% | 1440000 | 4900 | 1110820 | -324280 | -22.6%（標本不足） | 377560 | 203.01 | -0.099 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v2 | S1_equal_5types | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v2 | S2_core_low_variance | 144 | 0.0% | 63.9% | 29.9% | 1440000 | 0 | 1066850 | -373150 | -25.9%（標本不足） | 387250 | 72.89 | -0.355 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v2 | S3_quinella_wide_focus | 144 | 0.0% | 58.3% | 29.9% | 1440000 | 4900 | 1202040 | -233060 | -16.2%（標本不足） | 341980 | 193.87 | -0.084 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v2 | S4_trio_leverage | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v2 | S5_adaptive_allocator | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v3 | S1_equal_5types | 144 | 0.0% | 63.9% | 36.1% | 1440000 | 1200 | 1126630 | -312170 | -21.7%（標本不足） | 326150 | 110.64 | -0.196 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v3 | S2_core_low_variance | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v3 | S3_quinella_wide_focus | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v3 | S4_trio_leverage | 144 | 0.0% | 63.9% | 29.9% | 1440000 | 0 | 1088300 | -351700 | -24.4%（標本不足） | 375300 | 89.04 | -0.274 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v3 | S5_adaptive_allocator | 144 | 0.0% | 56.9% | 31.9% | 1440000 | 2500 | 1133010 | -304490 | -21.2%（標本不足） | 413590 | 190.73 | -0.111 |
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
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v2 | S2_core_low_variance | 144 | 0.0% | 53.5% | 30.6% | 1440000 | 1500 | 1061300 | -377200 | -26.2%（標本不足） | 390800 | 134.03 | -0.194 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v2 | S3_quinella_wide_focus | 144 | 0.0% | 41.0% | 29.2% | 1440000 | 6200 | 1195960 | -237840 | -16.6%（標本不足） | 590450 | 398.33 | -0.040 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v2 | S4_trio_leverage | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v2 | S5_adaptive_allocator | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v3 | S1_equal_5types | 144 | 0.0% | 53.5% | 37.5% | 1440000 | 2800 | 1084810 | -352390 | -24.5%（標本不足） | 488800 | 212.94 | -0.114 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v3 | S2_core_low_variance | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v3 | S3_quinella_wide_focus | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v3 | S4_trio_leverage | 144 | 0.0% | 53.5% | 31.2% | 1440000 | 1000 | 1104000 | -335000 | -23.3%（標本不足） | 393300 | 162.04 | -0.142 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v3 | S5_adaptive_allocator | 144 | 0.0% | 45.1% | 26.4% | 1440000 | 4900 | 1110820 | -324280 | -22.6%（標本不足） | 377560 | 203.01 | -0.099 |
| JRA | shadow | race_relative_calibrated_v4 | win_odds_equalized_v1 | S6_equalized_win | 23 | 0.0% | 52.2% | 17.4% | 230000 | 0 | 238650 | 8650 | 3.8%（標本不足） | 70240 | 176.74 | 0.021 |
| NAR | baseline | race_relative_calibrated_v4 | win_odds_equalized_v1 | S6_equalized_win | 128 | 0.0% | 85.2% | 64.1% | 1280000 | 0 | 934260 | -345740 | -27.0%（標本不足） | 350020 | 48.26 | -0.560 |
| NAR | shadow | race_relative_calibrated_v4 | win_odds_equalized_v1 | S6_equalized_win | 316 | 0.0% | 82.3% | 59.5% | 3160000 | 55200 | 2478050 | -626750 | -20.2%（-29.4%〜-9.6%） | 722020 | 84.72 | -0.240 |
| NAR | shadow | strong_logistic_c010_v2 | win_odds_equalized_v1 | S6_equalized_win | 128 | 0.0% | 71.1% | 43.8% | 1280000 | 1000 | 893630 | -385370 | -30.1%（標本不足） | 392120 | 60.13 | -0.500 |
| TOTAL | baseline | race_relative_calibrated_v4 | win_odds_equalized_v1 | S6_equalized_win | 128 | 0.0% | 85.2% | 64.1% | 1280000 | 0 | 934260 | -345740 | -27.0%（標本不足） | 350020 | 48.26 | -0.560 |
| TOTAL | shadow | race_relative_calibrated_v4 | win_odds_equalized_v1 | S6_equalized_win | 339 | 0.0% | 80.2% | 56.6% | 3390000 | 55200 | 2716700 | -618100 | -18.5%（-28.0%〜-8.0%） | 722020 | 93.72 | -0.199 |
| TOTAL | shadow | strong_logistic_c010_v2 | win_odds_equalized_v1 | S6_equalized_win | 128 | 0.0% | 71.1% | 43.8% | 1280000 | 1000 | 893630 | -385370 | -30.1%（標本不足） | 392120 | 60.13 | -0.500 |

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
| NAR | baseline | race_relative_calibrated_v4 | 複勝 | 144 | 90 | 62.5% | 14400 | 0 | 10740 | -3660 | -25.4% | 3720 |
| NAR | baseline | race_relative_calibrated_v4 | 馬連 | 144 | 55 | 38.2% | 43200 | 200 | 41180 | -1820 | -4.2% | 8770 |
| NAR | baseline | race_relative_calibrated_v4 | 三連複 | 144 | 37 | 25.7% | 43200 | 300 | 25100 | -17800 | -41.5% | 22890 |
| NAR | baseline | race_relative_calibrated_v4 | ワイド | 144 | 74 | 51.4% | 28800 | 0 | 21430 | -7370 | -25.6% | 7890 |
| NAR | baseline | race_relative_calibrated_v4 | 単勝 | 144 | 48 | 33.3% | 14400 | 0 | 10420 | -3980 | -27.6% | 4550 |
| NAR | shadow | race_relative_calibrated_v4 | 複勝 | 369 | 213 | 59.5% | 36900 | 1100 | 29180 | -6620 | -18.5% | 7560 |
| NAR | shadow | race_relative_calibrated_v4 | 馬連 | 369 | 101 | 28.2% | 110700 | 3500 | 59990 | -47210 | -44.0% | 50860 |
| NAR | shadow | race_relative_calibrated_v4 | 三連複 | 369 | 65 | 18.2% | 110700 | 3800 | 61390 | -45510 | -42.6% | 45510 |
| NAR | shadow | race_relative_calibrated_v4 | ワイド | 369 | 146 | 40.8% | 73800 | 2300 | 52300 | -19200 | -26.9% | 22510 |
| NAR | shadow | race_relative_calibrated_v4 | 単勝 | 369 | 108 | 30.2% | 36900 | 1100 | 20830 | -14970 | -41.8% | 15140 |
| NAR | shadow | strong_logistic_c010_v2 | 複勝 | 144 | 75 | 52.1% | 14400 | 0 | 12710 | -1690 | -11.7% | 2860 |
| NAR | shadow | strong_logistic_c010_v2 | 馬連 | 144 | 26 | 18.1% | 43200 | 200 | 40180 | -2820 | -6.6% | 23080 |
| NAR | shadow | strong_logistic_c010_v2 | 三連複 | 144 | 19 | 13.2% | 43200 | 400 | 30970 | -11830 | -27.6% | 17910 |
| NAR | shadow | strong_logistic_c010_v2 | ワイド | 144 | 47 | 32.6% | 28800 | 100 | 20560 | -8140 | -28.4% | 8140 |
| NAR | shadow | strong_logistic_c010_v2 | 単勝 | 144 | 26 | 18.1% | 14400 | 0 | 5870 | -8530 | -59.2% | 8790 |
| TOTAL | baseline | race_relative_calibrated_v4 | 複勝 | 144 | 90 | 62.5% | 14400 | 0 | 10740 | -3660 | -25.4% | 3720 |
| TOTAL | baseline | race_relative_calibrated_v4 | 馬連 | 144 | 55 | 38.2% | 43200 | 200 | 41180 | -1820 | -4.2% | 8770 |
| TOTAL | baseline | race_relative_calibrated_v4 | 三連複 | 144 | 37 | 25.7% | 43200 | 300 | 25100 | -17800 | -41.5% | 22890 |
| TOTAL | baseline | race_relative_calibrated_v4 | ワイド | 144 | 74 | 51.4% | 28800 | 0 | 21430 | -7370 | -25.6% | 7890 |
| TOTAL | baseline | race_relative_calibrated_v4 | 単勝 | 144 | 48 | 33.3% | 14400 | 0 | 10420 | -3980 | -27.6% | 4550 |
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
| TOTAL | shadow | strong_logistic_c010_v2 | 複勝 | 144 | 75 | 52.1% | 14400 | 0 | 12710 | -1690 | -11.7% | 2860 |
| TOTAL | shadow | strong_logistic_c010_v2 | 馬連 | 144 | 26 | 18.1% | 43200 | 200 | 40180 | -2820 | -6.6% | 23080 |
| TOTAL | shadow | strong_logistic_c010_v2 | 三連複 | 144 | 19 | 13.2% | 43200 | 400 | 30970 | -11830 | -27.6% | 17910 |
| TOTAL | shadow | strong_logistic_c010_v2 | ワイド | 144 | 47 | 32.6% | 28800 | 100 | 20560 | -8140 | -28.4% | 8140 |
| TOTAL | shadow | strong_logistic_c010_v2 | 単勝 | 144 | 26 | 18.1% | 14400 | 0 | 5870 | -8530 | -59.2% | 8790 |

## 直近の精算（20レースまで）

| 発走 | レース | モデル | 戦略 | 印 | 確定上位 | 的中券種 | 投資 | 返還 | 払戻 | 純損益 |
|---|---|---|---|---|---|---|---|---|---|---|
| 12-20 10:35 | NAR nar-20261220-11-01 | race_relative_calibrated_v4 | S1_equal_5types | ◎9 ラストフィールド 31.4% / ○5 コイコイ 14.7% / ▲1 ファミリーアイ 13.4% / △4 プロパティクシオン 10.3% / ★2 リュウノアシュラ 9.1% | 1着:7番／2着:9番／3着:4番 | 複勝 | 10000 | 0 | 3900 | -6100 |
| 12-20 10:35 | NAR nar-20261220-11-01 | race_relative_calibrated_v4 | S2_core_low_variance | ◎9 ラストフィールド 31.4% / ○5 コイコイ 14.7% / ▲1 ファミリーアイ 13.4% / △4 プロパティクシオン 10.3% / ★2 リュウノアシュラ 9.1% | 1着:7番／2着:9番／3着:4番 | 複勝 | 10000 | 0 | 6500 | -3500 |
| 12-20 10:35 | NAR nar-20261220-11-01 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎9 ラストフィールド 31.4% / ○5 コイコイ 14.7% / ▲1 ファミリーアイ 13.4% / △4 プロパティクシオン 10.3% / ★2 リュウノアシュラ 9.1% | 1着:7番／2着:9番／3着:4番 | ワイド | 10000 | 0 | 5920 | -4080 |
| 12-20 10:35 | NAR nar-20261220-11-01 | race_relative_calibrated_v4 | S4_trio_leverage | ◎9 ラストフィールド 31.4% / ○5 コイコイ 14.7% / ▲1 ファミリーアイ 13.4% / △4 プロパティクシオン 10.3% / ★2 リュウノアシュラ 9.1% | 1着:7番／2着:9番／3着:4番 | 複勝 | 10000 | 0 | 5200 | -4800 |
| 12-20 10:35 | NAR nar-20261220-11-01 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎9 ラストフィールド 31.4% / ○5 コイコイ 14.7% / ▲1 ファミリーアイ 13.4% / △4 プロパティクシオン 10.3% / ★2 リュウノアシュラ 9.1% | 1着:7番／2着:9番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 10:35 | NAR nar-20261220-11-01 | strong_logistic_c010_v2 | S1_equal_5types | ◎1 ファミリーアイ 18.6% / ○9 ラストフィールド 15.9% / ▲4 プロパティクシオン 14.5% / △5 コイコイ 14.0% / ★2 リュウノアシュラ 12.1% | 1着:7番／2着:9番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 10:35 | NAR nar-20261220-11-01 | strong_logistic_c010_v2 | S2_core_low_variance | ◎1 ファミリーアイ 18.6% / ○9 ラストフィールド 15.9% / ▲4 プロパティクシオン 14.5% / △5 コイコイ 14.0% / ★2 リュウノアシュラ 12.1% | 1着:7番／2着:9番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 10:35 | NAR nar-20261220-11-01 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎1 ファミリーアイ 18.6% / ○9 ラストフィールド 15.9% / ▲4 プロパティクシオン 14.5% / △5 コイコイ 14.0% / ★2 リュウノアシュラ 12.1% | 1着:7番／2着:9番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 10:35 | NAR nar-20261220-11-01 | strong_logistic_c010_v2 | S4_trio_leverage | ◎1 ファミリーアイ 18.6% / ○9 ラストフィールド 15.9% / ▲4 プロパティクシオン 14.5% / △5 コイコイ 14.0% / ★2 リュウノアシュラ 12.1% | 1着:7番／2着:9番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-20 10:35 | NAR nar-20261220-11-01 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎1 ファミリーアイ 18.6% / ○9 ラストフィールド 15.9% / ▲4 プロパティクシオン 14.5% / △5 コイコイ 14.0% / ★2 リュウノアシュラ 12.1% | 1着:7番／2着:9番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 20:50 | NAR nar-20261219-31-12 | race_relative_calibrated_v4 | S1_equal_5types | ◎10 ユイノナナフシギ 19.8% / ○12 ヤマメナイト 13.7% / ▲5 ダノンオンザビート 11.9% / △1 ペイシャダンシング 10.0% / ★4 ショウナンアンバー 9.2% | 1着:8番／2着:4番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 20:50 | NAR nar-20261219-31-12 | race_relative_calibrated_v4 | S2_core_low_variance | ◎10 ユイノナナフシギ 19.8% / ○12 ヤマメナイト 13.7% / ▲5 ダノンオンザビート 11.9% / △1 ペイシャダンシング 10.0% / ★4 ショウナンアンバー 9.2% | 1着:8番／2着:4番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 20:50 | NAR nar-20261219-31-12 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎10 ユイノナナフシギ 19.8% / ○12 ヤマメナイト 13.7% / ▲5 ダノンオンザビート 11.9% / △1 ペイシャダンシング 10.0% / ★4 ショウナンアンバー 9.2% | 1着:8番／2着:4番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 20:50 | NAR nar-20261219-31-12 | race_relative_calibrated_v4 | S4_trio_leverage | ◎10 ユイノナナフシギ 19.8% / ○12 ヤマメナイト 13.7% / ▲5 ダノンオンザビート 11.9% / △1 ペイシャダンシング 10.0% / ★4 ショウナンアンバー 9.2% | 1着:8番／2着:4番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 20:50 | NAR nar-20261219-31-12 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎10 ユイノナナフシギ 19.8% / ○12 ヤマメナイト 13.7% / ▲5 ダノンオンザビート 11.9% / △1 ペイシャダンシング 10.0% / ★4 ショウナンアンバー 9.2% | 1着:8番／2着:4番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 20:50 | NAR nar-20261219-31-12 | race_relative_calibrated_v4 | S6_equalized_win | ◎10 ユイノナナフシギ 19.8% / ○12 ヤマメナイト 13.7% / ▲5 ダノンオンザビート 11.9% / △1 ペイシャダンシング 10.0% / ★4 ショウナンアンバー 9.2% | 1着:8番／2着:4番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 20:50 | NAR nar-20261219-31-12 | strong_logistic_c010_v2 | S1_equal_5types | ◎10 ユイノナナフシギ 13.3% / ○12 ヤマメナイト 12.3% / ▲1 ペイシャダンシング 11.5% / △11 リュネヴィル 9.0% / ★5 ダノンオンザビート 8.7% | 1着:8番／2着:4番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 20:50 | NAR nar-20261219-31-12 | strong_logistic_c010_v2 | S2_core_low_variance | ◎10 ユイノナナフシギ 13.3% / ○12 ヤマメナイト 12.3% / ▲1 ペイシャダンシング 11.5% / △11 リュネヴィル 9.0% / ★5 ダノンオンザビート 8.7% | 1着:8番／2着:4番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 20:50 | NAR nar-20261219-31-12 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎10 ユイノナナフシギ 13.3% / ○12 ヤマメナイト 12.3% / ▲1 ペイシャダンシング 11.5% / △11 リュネヴィル 9.0% / ★5 ダノンオンザビート 8.7% | 1着:8番／2着:4番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 20:50 | NAR nar-20261219-31-12 | strong_logistic_c010_v2 | S4_trio_leverage | ◎10 ユイノナナフシギ 13.3% / ○12 ヤマメナイト 12.3% / ▲1 ペイシャダンシング 11.5% / △11 リュネヴィル 9.0% / ★5 ダノンオンザビート 8.7% | 1着:8番／2着:4番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 20:50 | NAR nar-20261219-31-12 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎10 ユイノナナフシギ 13.3% / ○12 ヤマメナイト 12.3% / ▲1 ペイシャダンシング 11.5% / △11 リュネヴィル 9.0% / ★5 ダノンオンザビート 8.7% | 1着:8番／2着:4番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 20:50 | NAR nar-20261219-31-12 | strong_logistic_c010_v2 | S6_equalized_win | ◎10 ユイノナナフシギ 13.3% / ○12 ヤマメナイト 12.3% / ▲1 ペイシャダンシング 11.5% / △11 リュネヴィル 9.0% / ★5 ダノンオンザビート 8.7% | 1着:8番／2着:4番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 20:40 | NAR nar-20261219-32-11 | race_relative_calibrated_v4 | S1_equal_5types | ◎11 トラウムビルト 14.9% / ○3 ソルプレーザ 13.2% / ▲6 ルージュパラディ 12.1% / △14 バババブーン 11.8% / ★2 ケイサンノーブル 8.1% | 1着:2番／2着:12番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 20:40 | NAR nar-20261219-32-11 | race_relative_calibrated_v4 | S2_core_low_variance | ◎11 トラウムビルト 14.9% / ○3 ソルプレーザ 13.2% / ▲6 ルージュパラディ 12.1% / △14 バババブーン 11.8% / ★2 ケイサンノーブル 8.1% | 1着:2番／2着:12番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 20:40 | NAR nar-20261219-32-11 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎11 トラウムビルト 14.9% / ○3 ソルプレーザ 13.2% / ▲6 ルージュパラディ 12.1% / △14 バババブーン 11.8% / ★2 ケイサンノーブル 8.1% | 1着:2番／2着:12番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 20:40 | NAR nar-20261219-32-11 | race_relative_calibrated_v4 | S4_trio_leverage | ◎11 トラウムビルト 14.9% / ○3 ソルプレーザ 13.2% / ▲6 ルージュパラディ 12.1% / △14 バババブーン 11.8% / ★2 ケイサンノーブル 8.1% | 1着:2番／2着:12番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 20:40 | NAR nar-20261219-32-11 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎11 トラウムビルト 14.9% / ○3 ソルプレーザ 13.2% / ▲6 ルージュパラディ 12.1% / △14 バババブーン 11.8% / ★2 ケイサンノーブル 8.1% | 1着:2番／2着:12番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 20:40 | NAR nar-20261219-32-11 | race_relative_calibrated_v4 | S6_equalized_win | ◎11 トラウムビルト 14.9% / ○3 ソルプレーザ 13.2% / ▲6 ルージュパラディ 12.1% / △14 バババブーン 11.8% / ★2 ケイサンノーブル 8.1% | 1着:2番／2着:12番／3着:3番 | 単勝 | 10000 | 0 | 10710 | 710 |
| 12-19 20:40 | NAR nar-20261219-32-11 | strong_logistic_c010_v2 | S1_equal_5types | ◎11 トラウムビルト 15.4% / ○3 ソルプレーザ 12.4% / ▲14 バババブーン 10.2% / △6 ルージュパラディ 8.0% / ★2 ケイサンノーブル 7.3% | 1着:2番／2着:12番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 20:40 | NAR nar-20261219-32-11 | strong_logistic_c010_v2 | S2_core_low_variance | ◎11 トラウムビルト 15.4% / ○3 ソルプレーザ 12.4% / ▲14 バババブーン 10.2% / △6 ルージュパラディ 8.0% / ★2 ケイサンノーブル 7.3% | 1着:2番／2着:12番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 20:40 | NAR nar-20261219-32-11 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎11 トラウムビルト 15.4% / ○3 ソルプレーザ 12.4% / ▲14 バババブーン 10.2% / △6 ルージュパラディ 8.0% / ★2 ケイサンノーブル 7.3% | 1着:2番／2着:12番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 20:40 | NAR nar-20261219-32-11 | strong_logistic_c010_v2 | S4_trio_leverage | ◎11 トラウムビルト 15.4% / ○3 ソルプレーザ 12.4% / ▲14 バババブーン 10.2% / △6 ルージュパラディ 8.0% / ★2 ケイサンノーブル 7.3% | 1着:2番／2着:12番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 20:40 | NAR nar-20261219-32-11 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎11 トラウムビルト 15.4% / ○3 ソルプレーザ 12.4% / ▲14 バババブーン 10.2% / △6 ルージュパラディ 8.0% / ★2 ケイサンノーブル 7.3% | 1着:2番／2着:12番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 20:40 | NAR nar-20261219-32-11 | strong_logistic_c010_v2 | S6_equalized_win | ◎11 トラウムビルト 15.4% / ○3 ソルプレーザ 12.4% / ▲14 バババブーン 10.2% / △6 ルージュパラディ 8.0% / ★2 ケイサンノーブル 7.3% | 1着:2番／2着:12番／3着:3番 | 単勝 | 10000 | 0 | 10710 | 710 |
| 12-19 20:20 | NAR nar-20261219-31-11 | race_relative_calibrated_v4 | S1_equal_5types | ◎3 ガラパゴス 72.3% / ○6 カールスバート 7.8% / ▲4 マイネルフォーコン 7.6% / △7 ウォーターレモン 2.8% / ★2 ビックス 2.7% | 1着:4番／2着:3番／3着:5番 | 複勝／馬連／ワイド | 10000 | 0 | 6280 | -3720 |
| 12-19 20:20 | NAR nar-20261219-31-11 | race_relative_calibrated_v4 | S2_core_low_variance | ◎3 ガラパゴス 72.3% / ○6 カールスバート 7.8% / ▲4 マイネルフォーコン 7.6% / △7 ウォーターレモン 2.8% / ★2 ビックス 2.7% | 1着:4番／2着:3番／3着:5番 | 複勝／ワイド | 10000 | 0 | 6950 | -3050 |
| 12-19 20:20 | NAR nar-20261219-31-11 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎3 ガラパゴス 72.3% / ○6 カールスバート 7.8% / ▲4 マイネルフォーコン 7.6% / △7 ウォーターレモン 2.8% / ★2 ビックス 2.7% | 1着:4番／2着:3番／3着:5番 | 馬連／ワイド | 10000 | 0 | 6480 | -3520 |
| 12-19 20:20 | NAR nar-20261219-31-11 | race_relative_calibrated_v4 | S4_trio_leverage | ◎3 ガラパゴス 72.3% / ○6 カールスバート 7.8% / ▲4 マイネルフォーコン 7.6% / △7 ウォーターレモン 2.8% / ★2 ビックス 2.7% | 1着:4番／2着:3番／3着:5番 | 複勝／ワイド | 10000 | 0 | 5300 | -4700 |
| 12-19 20:20 | NAR nar-20261219-31-11 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎3 ガラパゴス 72.3% / ○6 カールスバート 7.8% / ▲4 マイネルフォーコン 7.6% / △7 ウォーターレモン 2.8% / ★2 ビックス 2.7% | 1着:4番／2着:3番／3着:5番 | 馬連／複勝 | 10000 | 0 | 4280 | -5720 |
| 12-19 20:20 | NAR nar-20261219-31-11 | race_relative_calibrated_v4 | S6_equalized_win | ◎3 ガラパゴス 72.3% / ○6 カールスバート 7.8% / ▲4 マイネルフォーコン 7.6% / △7 ウォーターレモン 2.8% / ★2 ビックス 2.7% | 1着:4番／2着:3番／3着:5番 | 単勝 | 10000 | 0 | 4000 | -6000 |
| 12-19 20:20 | NAR nar-20261219-31-11 | strong_logistic_c010_v2 | S1_equal_5types | ◎3 ガラパゴス 56.4% / ○4 マイネルフォーコン 14.5% / ▲6 カールスバート 8.6% / △7 ウォーターレモン 5.4% / ★8 ムサシフウジン 4.5% | 1着:4番／2着:3番／3着:5番 | 複勝／馬連／ワイド | 10000 | 0 | 6280 | -3720 |
| 12-19 20:20 | NAR nar-20261219-31-11 | strong_logistic_c010_v2 | S2_core_low_variance | ◎3 ガラパゴス 56.4% / ○4 マイネルフォーコン 14.5% / ▲6 カールスバート 8.6% / △7 ウォーターレモン 5.4% / ★8 ムサシフウジン 4.5% | 1着:4番／2着:3番／3着:5番 | 複勝／ワイド | 10000 | 0 | 6950 | -3050 |
| 12-19 20:20 | NAR nar-20261219-31-11 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎3 ガラパゴス 56.4% / ○4 マイネルフォーコン 14.5% / ▲6 カールスバート 8.6% / △7 ウォーターレモン 5.4% / ★8 ムサシフウジン 4.5% | 1着:4番／2着:3番／3着:5番 | 馬連／ワイド | 10000 | 0 | 7630 | -2370 |
| 12-19 20:20 | NAR nar-20261219-31-11 | strong_logistic_c010_v2 | S4_trio_leverage | ◎3 ガラパゴス 56.4% / ○4 マイネルフォーコン 14.5% / ▲6 カールスバート 8.6% / △7 ウォーターレモン 5.4% / ★8 ムサシフウジン 4.5% | 1着:4番／2着:3番／3着:5番 | 複勝／ワイド | 10000 | 0 | 7900 | -2100 |
| 12-19 20:20 | NAR nar-20261219-31-11 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎3 ガラパゴス 56.4% / ○4 マイネルフォーコン 14.5% / ▲6 カールスバート 8.6% / △7 ウォーターレモン 5.4% / ★8 ムサシフウジン 4.5% | 1着:4番／2着:3番／3着:5番 | 馬連／複勝 | 10000 | 0 | 4850 | -5150 |
| 12-19 20:20 | NAR nar-20261219-31-11 | strong_logistic_c010_v2 | S6_equalized_win | ◎3 ガラパゴス 56.4% / ○4 マイネルフォーコン 14.5% / ▲6 カールスバート 8.6% / △7 ウォーターレモン 5.4% / ★8 ムサシフウジン 4.5% | 1着:4番／2着:3番／3着:5番 | 単勝 | 10000 | 0 | 4000 | -6000 |
| 12-19 20:10 | NAR nar-20261219-32-10 | race_relative_calibrated_v4 | S1_equal_5types | ◎7 ヴェルトラウム 35.9% / ○1 ナチュラルターン 18.5% / ▲5 アマルフィー 13.4% / △2 デルマタモン 11.1% / ★9 クチャモザクワジャ 7.1% | 1着:5番／2着:2番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 20:10 | NAR nar-20261219-32-10 | race_relative_calibrated_v4 | S2_core_low_variance | ◎7 ヴェルトラウム 35.9% / ○1 ナチュラルターン 18.5% / ▲5 アマルフィー 13.4% / △2 デルマタモン 11.1% / ★9 クチャモザクワジャ 7.1% | 1着:5番／2着:2番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 20:10 | NAR nar-20261219-32-10 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎7 ヴェルトラウム 35.9% / ○1 ナチュラルターン 18.5% / ▲5 アマルフィー 13.4% / △2 デルマタモン 11.1% / ★9 クチャモザクワジャ 7.1% | 1着:5番／2着:2番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 20:10 | NAR nar-20261219-32-10 | race_relative_calibrated_v4 | S4_trio_leverage | ◎7 ヴェルトラウム 35.9% / ○1 ナチュラルターン 18.5% / ▲5 アマルフィー 13.4% / △2 デルマタモン 11.1% / ★9 クチャモザクワジャ 7.1% | 1着:5番／2着:2番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 20:10 | NAR nar-20261219-32-10 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎7 ヴェルトラウム 35.9% / ○1 ナチュラルターン 18.5% / ▲5 アマルフィー 13.4% / △2 デルマタモン 11.1% / ★9 クチャモザクワジャ 7.1% | 1着:5番／2着:2番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 20:10 | NAR nar-20261219-32-10 | race_relative_calibrated_v4 | S6_equalized_win | ◎7 ヴェルトラウム 35.9% / ○1 ナチュラルターン 18.5% / ▲5 アマルフィー 13.4% / △2 デルマタモン 11.1% / ★9 クチャモザクワジャ 7.1% | 1着:5番／2着:2番／3着:4番 | 単勝 | 10000 | 0 | 9880 | -120 |
| 12-19 20:10 | NAR nar-20261219-32-10 | strong_logistic_c010_v2 | S1_equal_5types | ◎5 アマルフィー 18.0% / ○7 ヴェルトラウム 17.7% / ▲1 ナチュラルターン 13.8% / △9 クチャモザクワジャ 13.0% / ★6 マツリダマスラオ 12.7% | 1着:5番／2着:2番／3着:4番 | 単勝／複勝 | 10000 | 0 | 20600 | 10600 |
| 12-19 20:10 | NAR nar-20261219-32-10 | strong_logistic_c010_v2 | S2_core_low_variance | ◎5 アマルフィー 18.0% / ○7 ヴェルトラウム 17.7% / ▲1 ナチュラルターン 13.8% / △9 クチャモザクワジャ 13.0% / ★6 マツリダマスラオ 12.7% | 1着:5番／2着:2番／3着:4番 | 複勝／単勝 | 10000 | 0 | 24200 | 14200 |
| 12-19 20:10 | NAR nar-20261219-32-10 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎5 アマルフィー 18.0% / ○7 ヴェルトラウム 17.7% / ▲1 ナチュラルターン 13.8% / △9 クチャモザクワジャ 13.0% / ★6 マツリダマスラオ 12.7% | 1着:5番／2着:2番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 20:10 | NAR nar-20261219-32-10 | strong_logistic_c010_v2 | S4_trio_leverage | ◎5 アマルフィー 18.0% / ○7 ヴェルトラウム 17.7% / ▲1 ナチュラルターン 13.8% / △9 クチャモザクワジャ 13.0% / ★6 マツリダマスラオ 12.7% | 1着:5番／2着:2番／3着:4番 | 単勝／複勝 | 10000 | 0 | 22400 | 12400 |
| 12-19 20:10 | NAR nar-20261219-32-10 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎5 アマルフィー 18.0% / ○7 ヴェルトラウム 17.7% / ▲1 ナチュラルターン 13.8% / △9 クチャモザクワジャ 13.0% / ★6 マツリダマスラオ 12.7% | 1着:5番／2着:2番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 20:10 | NAR nar-20261219-32-10 | strong_logistic_c010_v2 | S6_equalized_win | ◎5 アマルフィー 18.0% / ○7 ヴェルトラウム 17.7% / ▲1 ナチュラルターン 13.8% / △9 クチャモザクワジャ 13.0% / ★6 マツリダマスラオ 12.7% | 1着:5番／2着:2番／3着:4番 | 単勝 | 10000 | 0 | 13680 | 3680 |
| 12-19 19:45 | NAR nar-20261219-31-10 | race_relative_calibrated_v4 | S1_equal_5types | ◎2 メイショウカズサ 29.7% / ○6 フライヤートゥルー 22.6% / ▲4 アプサラー 14.0% / △9 コリエドール 8.6% / ★1 プレジール 7.7% | 1着:3番／2着:1番／3着:8番 | ― | 10000 | 600 | 0 | -9400 |
| 12-19 19:45 | NAR nar-20261219-31-10 | race_relative_calibrated_v4 | S2_core_low_variance | ◎2 メイショウカズサ 29.7% / ○6 フライヤートゥルー 22.6% / ▲4 アプサラー 14.0% / △9 コリエドール 8.6% / ★1 プレジール 7.7% | 1着:3番／2着:1番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 19:45 | NAR nar-20261219-31-10 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎2 メイショウカズサ 29.7% / ○6 フライヤートゥルー 22.6% / ▲4 アプサラー 14.0% / △9 コリエドール 8.6% / ★1 プレジール 7.7% | 1着:3番／2着:1番／3着:8番 | ― | 10000 | 1900 | 0 | -8100 |
| 12-19 19:45 | NAR nar-20261219-31-10 | race_relative_calibrated_v4 | S4_trio_leverage | ◎2 メイショウカズサ 29.7% / ○6 フライヤートゥルー 22.6% / ▲4 アプサラー 14.0% / △9 コリエドール 8.6% / ★1 プレジール 7.7% | 1着:3番／2着:1番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 19:45 | NAR nar-20261219-31-10 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎2 メイショウカズサ 29.7% / ○6 フライヤートゥルー 22.6% / ▲4 アプサラー 14.0% / △9 コリエドール 8.6% / ★1 プレジール 7.7% | 1着:3番／2着:1番／3着:8番 | ― | 10000 | 1900 | 0 | -8100 |
| 12-19 19:45 | NAR nar-20261219-31-10 | strong_logistic_c010_v2 | S1_equal_5types | ◎4 アプサラー 26.9% / ○6 フライヤートゥルー 20.8% / ▲2 メイショウカズサ 17.8% / △7 ブラッティーキッド 9.4% / ★5 ディベルティール 6.9% | 1着:3番／2着:1番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 19:45 | NAR nar-20261219-31-10 | strong_logistic_c010_v2 | S2_core_low_variance | ◎4 アプサラー 26.9% / ○6 フライヤートゥルー 20.8% / ▲2 メイショウカズサ 17.8% / △7 ブラッティーキッド 9.4% / ★5 ディベルティール 6.9% | 1着:3番／2着:1番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 19:45 | NAR nar-20261219-31-10 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎4 アプサラー 26.9% / ○6 フライヤートゥルー 20.8% / ▲2 メイショウカズサ 17.8% / △7 ブラッティーキッド 9.4% / ★5 ディベルティール 6.9% | 1着:3番／2着:1番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 19:45 | NAR nar-20261219-31-10 | strong_logistic_c010_v2 | S4_trio_leverage | ◎4 アプサラー 26.9% / ○6 フライヤートゥルー 20.8% / ▲2 メイショウカズサ 17.8% / △7 ブラッティーキッド 9.4% / ★5 ディベルティール 6.9% | 1着:3番／2着:1番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 19:45 | NAR nar-20261219-31-10 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎4 アプサラー 26.9% / ○6 フライヤートゥルー 20.8% / ▲2 メイショウカズサ 17.8% / △7 ブラッティーキッド 9.4% / ★5 ディベルティール 6.9% | 1着:3番／2着:1番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 19:35 | NAR nar-20261219-32-09 | race_relative_calibrated_v4 | S1_equal_5types | ◎12 ノブノリオウ 34.5% / ○7 シーザサンライズ 29.4% / ▲6 タートルインメイ 10.1% / △2 レイフロレット 6.3% / ★9 クラウンライジング 5.0% | 1着:2番／2着:6番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 19:35 | NAR nar-20261219-32-09 | race_relative_calibrated_v4 | S2_core_low_variance | ◎12 ノブノリオウ 34.5% / ○7 シーザサンライズ 29.4% / ▲6 タートルインメイ 10.1% / △2 レイフロレット 6.3% / ★9 クラウンライジング 5.0% | 1着:2番／2着:6番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 19:35 | NAR nar-20261219-32-09 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎12 ノブノリオウ 34.5% / ○7 シーザサンライズ 29.4% / ▲6 タートルインメイ 10.1% / △2 レイフロレット 6.3% / ★9 クラウンライジング 5.0% | 1着:2番／2着:6番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 19:35 | NAR nar-20261219-32-09 | race_relative_calibrated_v4 | S4_trio_leverage | ◎12 ノブノリオウ 34.5% / ○7 シーザサンライズ 29.4% / ▲6 タートルインメイ 10.1% / △2 レイフロレット 6.3% / ★9 クラウンライジング 5.0% | 1着:2番／2着:6番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 19:35 | NAR nar-20261219-32-09 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎12 ノブノリオウ 34.5% / ○7 シーザサンライズ 29.4% / ▲6 タートルインメイ 10.1% / △2 レイフロレット 6.3% / ★9 クラウンライジング 5.0% | 1着:2番／2着:6番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 19:35 | NAR nar-20261219-32-09 | race_relative_calibrated_v4 | S6_equalized_win | ◎12 ノブノリオウ 34.5% / ○7 シーザサンライズ 29.4% / ▲6 タートルインメイ 10.1% / △2 レイフロレット 6.3% / ★9 クラウンライジング 5.0% | 1着:2番／2着:6番／3着:7番 | 単勝 | 10000 | 0 | 11560 | 1560 |
| 12-19 19:35 | NAR nar-20261219-32-09 | strong_logistic_c010_v2 | S1_equal_5types | ◎7 シーザサンライズ 24.8% / ○12 ノブノリオウ 21.7% / ▲9 クラウンライジング 14.3% / △6 タートルインメイ 7.4% / ★11 クライミーアリバー 7.1% | 1着:2番／2着:6番／3着:7番 | 複勝 | 10000 | 0 | 5400 | -4600 |
| 12-19 19:35 | NAR nar-20261219-32-09 | strong_logistic_c010_v2 | S2_core_low_variance | ◎7 シーザサンライズ 24.8% / ○12 ノブノリオウ 21.7% / ▲9 クラウンライジング 14.3% / △6 タートルインメイ 7.4% / ★11 クライミーアリバー 7.1% | 1着:2番／2着:6番／3着:7番 | 複勝 | 10000 | 0 | 9000 | -1000 |
| 12-19 19:35 | NAR nar-20261219-32-09 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎7 シーザサンライズ 24.8% / ○12 ノブノリオウ 21.7% / ▲9 クラウンライジング 14.3% / △6 タートルインメイ 7.4% / ★11 クライミーアリバー 7.1% | 1着:2番／2着:6番／3着:7番 | ワイド | 10000 | 0 | 4180 | -5820 |
| 12-19 19:35 | NAR nar-20261219-32-09 | strong_logistic_c010_v2 | S4_trio_leverage | ◎7 シーザサンライズ 24.8% / ○12 ノブノリオウ 21.7% / ▲9 クラウンライジング 14.3% / △6 タートルインメイ 7.4% / ★11 クライミーアリバー 7.1% | 1着:2番／2着:6番／3着:7番 | 複勝 | 10000 | 0 | 7200 | -2800 |
| 12-19 19:35 | NAR nar-20261219-32-09 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎7 シーザサンライズ 24.8% / ○12 ノブノリオウ 21.7% / ▲9 クラウンライジング 14.3% / △6 タートルインメイ 7.4% / ★11 クライミーアリバー 7.1% | 1着:2番／2着:6番／3着:7番 | ワイド | 10000 | 0 | 4180 | -5820 |
| 12-19 19:35 | NAR nar-20261219-32-09 | strong_logistic_c010_v2 | S6_equalized_win | ◎7 シーザサンライズ 24.8% / ○12 ノブノリオウ 21.7% / ▲9 クラウンライジング 14.3% / △6 タートルインメイ 7.4% / ★11 クライミーアリバー 7.1% | 1着:2番／2着:6番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 19:15 | NAR nar-20261219-31-09 | race_relative_calibrated_v4 | S1_equal_5types | ◎8 ペイシャマイデイズ 41.4% / ○10 レヴロード 38.8% / ▲2 ホークレア 4.6% / △9 シシフンジン 3.3% / ★6 ヨシュア 3.1% | 1着:8番／2着:1番／3着:10番 | 単勝／複勝／ワイド | 10000 | 0 | 9150 | -850 |
| 12-19 19:15 | NAR nar-20261219-31-09 | race_relative_calibrated_v4 | S2_core_low_variance | ◎8 ペイシャマイデイズ 41.4% / ○10 レヴロード 38.8% / ▲2 ホークレア 4.6% / △9 シシフンジン 3.3% / ★6 ヨシュア 3.1% | 1着:8番／2着:1番／3着:10番 | 複勝／単勝／ワイド | 10000 | 0 | 11350 | 1350 |
| 12-19 19:15 | NAR nar-20261219-31-09 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎8 ペイシャマイデイズ 41.4% / ○10 レヴロード 38.8% / ▲2 ホークレア 4.6% / △9 シシフンジン 3.3% / ★6 ヨシュア 3.1% | 1着:8番／2着:1番／3着:10番 | ワイド | 10000 | 0 | 4510 | -5490 |
| 12-19 19:15 | NAR nar-20261219-31-09 | race_relative_calibrated_v4 | S4_trio_leverage | ◎8 ペイシャマイデイズ 41.4% / ○10 レヴロード 38.8% / ▲2 ホークレア 4.6% / △9 シシフンジン 3.3% / ★6 ヨシュア 3.1% | 1着:8番／2着:1番／3着:10番 | 単勝／複勝／ワイド | 10000 | 0 | 11900 | 1900 |
| 12-19 19:15 | NAR nar-20261219-31-09 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎8 ペイシャマイデイズ 41.4% / ○10 レヴロード 38.8% / ▲2 ホークレア 4.6% / △9 シシフンジン 3.3% / ★6 ヨシュア 3.1% | 1着:8番／2着:1番／3着:10番 | ワイド | 10000 | 0 | 4510 | -5490 |
| 12-19 19:15 | NAR nar-20261219-31-09 | race_relative_calibrated_v4 | S6_equalized_win | ◎8 ペイシャマイデイズ 41.4% / ○10 レヴロード 38.8% / ▲2 ホークレア 4.6% / △9 シシフンジン 3.3% / ★6 ヨシュア 3.1% | 1着:8番／2着:1番／3着:10番 | 単勝 | 10000 | 0 | 3780 | -6220 |
| 12-19 19:15 | NAR nar-20261219-31-09 | strong_logistic_c010_v2 | S1_equal_5types | ◎8 ペイシャマイデイズ 29.2% / ○10 レヴロード 25.1% / ▲3 シンゼンシャイン 9.1% / △6 ヨシュア 8.3% / ★2 ホークレア 6.2% | 1着:8番／2着:1番／3着:10番 | 単勝／複勝／ワイド | 10000 | 0 | 9150 | -850 |
| 12-19 19:15 | NAR nar-20261219-31-09 | strong_logistic_c010_v2 | S2_core_low_variance | ◎8 ペイシャマイデイズ 29.2% / ○10 レヴロード 25.1% / ▲3 シンゼンシャイン 9.1% / △6 ヨシュア 8.3% / ★2 ホークレア 6.2% | 1着:8番／2着:1番／3着:10番 | 複勝／単勝／ワイド | 10000 | 0 | 11350 | 1350 |
| 12-19 19:15 | NAR nar-20261219-31-09 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎8 ペイシャマイデイズ 29.2% / ○10 レヴロード 25.1% / ▲3 シンゼンシャイン 9.1% / △6 ヨシュア 8.3% / ★2 ホークレア 6.2% | 1着:8番／2着:1番／3着:10番 | ワイド | 10000 | 0 | 3630 | -6370 |
| 12-19 19:15 | NAR nar-20261219-31-09 | strong_logistic_c010_v2 | S4_trio_leverage | ◎8 ペイシャマイデイズ 29.2% / ○10 レヴロード 25.1% / ▲3 シンゼンシャイン 9.1% / △6 ヨシュア 8.3% / ★2 ホークレア 6.2% | 1着:8番／2着:1番／3着:10番 | 単勝／複勝／ワイド | 10000 | 0 | 11900 | 1900 |
| 12-19 19:15 | NAR nar-20261219-31-09 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎8 ペイシャマイデイズ 29.2% / ○10 レヴロード 25.1% / ▲3 シンゼンシャイン 9.1% / △6 ヨシュア 8.3% / ★2 ホークレア 6.2% | 1着:8番／2着:1番／3着:10番 | ワイド | 10000 | 0 | 3630 | -6370 |
| 12-19 19:15 | NAR nar-20261219-31-09 | strong_logistic_c010_v2 | S6_equalized_win | ◎8 ペイシャマイデイズ 29.2% / ○10 レヴロード 25.1% / ▲3 シンゼンシャイン 9.1% / △6 ヨシュア 8.3% / ★2 ホークレア 6.2% | 1着:8番／2着:1番／3着:10番 | 単勝 | 10000 | 0 | 3780 | -6220 |
| 12-19 19:05 | NAR nar-20261219-32-08 | race_relative_calibrated_v4 | S1_equal_5types | ◎8 ホットロッドスター 53.6% / ○3 エイシンヤタガラス 14.6% / ▲7 エイシンクァンタム 10.7% / △6 ドレドレ 5.3% / ★5 スラーヴァ 4.3% | 1着:8番／2着:6番／3着:7番 | 単勝／複勝／馬連／ワイド | 10000 | 0 | 17130 | 7130 |
| 12-19 19:05 | NAR nar-20261219-32-08 | race_relative_calibrated_v4 | S2_core_low_variance | ◎8 ホットロッドスター 53.6% / ○3 エイシンヤタガラス 14.6% / ▲7 エイシンクァンタム 10.7% / △6 ドレドレ 5.3% / ★5 スラーヴァ 4.3% | 1着:8番／2着:6番／3着:7番 | 複勝／単勝／ワイド | 10000 | 0 | 13250 | 3250 |
| 12-19 19:05 | NAR nar-20261219-32-08 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎8 ホットロッドスター 53.6% / ○3 エイシンヤタガラス 14.6% / ▲7 エイシンクァンタム 10.7% / △6 ドレドレ 5.3% / ★5 スラーヴァ 4.3% | 1着:8番／2着:6番／3着:7番 | 馬連／ワイド | 10000 | 0 | 15210 | 5210 |
| 12-19 19:05 | NAR nar-20261219-32-08 | race_relative_calibrated_v4 | S4_trio_leverage | ◎8 ホットロッドスター 53.6% / ○3 エイシンヤタガラス 14.6% / ▲7 エイシンクァンタム 10.7% / △6 ドレドレ 5.3% / ★5 スラーヴァ 4.3% | 1着:8番／2着:6番／3着:7番 | 単勝／複勝／ワイド | 10000 | 0 | 10900 | 900 |
| 12-19 19:05 | NAR nar-20261219-32-08 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎8 ホットロッドスター 53.6% / ○3 エイシンヤタガラス 14.6% / ▲7 エイシンクァンタム 10.7% / △6 ドレドレ 5.3% / ★5 スラーヴァ 4.3% | 1着:8番／2着:6番／3着:7番 | 単勝／馬連／複勝 | 10000 | 0 | 17000 | 7000 |
| 12-19 19:05 | NAR nar-20261219-32-08 | race_relative_calibrated_v4 | S6_equalized_win | ◎8 ホットロッドスター 53.6% / ○3 エイシンヤタガラス 14.6% / ▲7 エイシンクァンタム 10.7% / △6 ドレドレ 5.3% / ★5 スラーヴァ 4.3% | 1着:8番／2着:6番／3着:7番 | 単勝 | 10000 | 0 | 5220 | -4780 |
| 12-19 19:05 | NAR nar-20261219-32-08 | strong_logistic_c010_v2 | S1_equal_5types | ◎8 ホットロッドスター 40.5% / ○7 エイシンクァンタム 14.7% / ▲3 エイシンヤタガラス 10.7% / △6 ドレドレ 8.2% / ★4 ミスレモン 6.5% | 1着:8番／2着:6番／3着:7番 | 単勝／複勝／馬連／ワイド | 10000 | 0 | 17130 | 7130 |
| 12-19 19:05 | NAR nar-20261219-32-08 | strong_logistic_c010_v2 | S2_core_low_variance | ◎8 ホットロッドスター 40.5% / ○7 エイシンクァンタム 14.7% / ▲3 エイシンヤタガラス 10.7% / △6 ドレドレ 8.2% / ★4 ミスレモン 6.5% | 1着:8番／2着:6番／3着:7番 | 複勝／単勝／ワイド | 10000 | 0 | 13250 | 3250 |
| 12-19 19:05 | NAR nar-20261219-32-08 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎8 ホットロッドスター 40.5% / ○7 エイシンクァンタム 14.7% / ▲3 エイシンヤタガラス 10.7% / △6 ドレドレ 8.2% / ★4 ミスレモン 6.5% | 1着:8番／2着:6番／3着:7番 | 馬連／ワイド | 10000 | 0 | 19230 | 9230 |
| 12-19 19:05 | NAR nar-20261219-32-08 | strong_logistic_c010_v2 | S4_trio_leverage | ◎8 ホットロッドスター 40.5% / ○7 エイシンクァンタム 14.7% / ▲3 エイシンヤタガラス 10.7% / △6 ドレドレ 8.2% / ★4 ミスレモン 6.5% | 1着:8番／2着:6番／3着:7番 | 単勝／複勝／ワイド | 10000 | 0 | 15100 | 5100 |
| 12-19 19:05 | NAR nar-20261219-32-08 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎8 ホットロッドスター 40.5% / ○7 エイシンクァンタム 14.7% / ▲3 エイシンヤタガラス 10.7% / △6 ドレドレ 8.2% / ★4 ミスレモン 6.5% | 1着:8番／2着:6番／3着:7番 | ワイド／馬連 | 10000 | 0 | 19230 | 9230 |
| 12-19 19:05 | NAR nar-20261219-32-08 | strong_logistic_c010_v2 | S6_equalized_win | ◎8 ホットロッドスター 40.5% / ○7 エイシンクァンタム 14.7% / ▲3 エイシンヤタガラス 10.7% / △6 ドレドレ 8.2% / ★4 ミスレモン 6.5% | 1着:8番／2着:6番／3着:7番 | 単勝 | 10000 | 0 | 7560 | -2440 |
| 12-19 18:45 | NAR nar-20261219-31-08 | race_relative_calibrated_v4 | S1_equal_5types | ◎6 アイビースピネル 29.7% / ○5 トシッキーセカンド 23.7% / ▲7 スプレーフォール 9.9% / △8 パーセルペーパー 9.7% / ★4 ロードベルファスト 9.7% | 1着:1番／2着:3番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 18:45 | NAR nar-20261219-31-08 | race_relative_calibrated_v4 | S2_core_low_variance | ◎6 アイビースピネル 29.7% / ○5 トシッキーセカンド 23.7% / ▲7 スプレーフォール 9.9% / △8 パーセルペーパー 9.7% / ★4 ロードベルファスト 9.7% | 1着:1番／2着:3番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 18:45 | NAR nar-20261219-31-08 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎6 アイビースピネル 29.7% / ○5 トシッキーセカンド 23.7% / ▲7 スプレーフォール 9.9% / △8 パーセルペーパー 9.7% / ★4 ロードベルファスト 9.7% | 1着:1番／2着:3番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 18:45 | NAR nar-20261219-31-08 | race_relative_calibrated_v4 | S4_trio_leverage | ◎6 アイビースピネル 29.7% / ○5 トシッキーセカンド 23.7% / ▲7 スプレーフォール 9.9% / △8 パーセルペーパー 9.7% / ★4 ロードベルファスト 9.7% | 1着:1番／2着:3番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 18:45 | NAR nar-20261219-31-08 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎6 アイビースピネル 29.7% / ○5 トシッキーセカンド 23.7% / ▲7 スプレーフォール 9.9% / △8 パーセルペーパー 9.7% / ★4 ロードベルファスト 9.7% | 1着:1番／2着:3番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 18:45 | NAR nar-20261219-31-08 | race_relative_calibrated_v4 | S6_equalized_win | ◎6 アイビースピネル 29.7% / ○5 トシッキーセカンド 23.7% / ▲7 スプレーフォール 9.9% / △8 パーセルペーパー 9.7% / ★4 ロードベルファスト 9.7% | 1着:1番／2着:3番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 18:45 | NAR nar-20261219-31-08 | strong_logistic_c010_v2 | S1_equal_5types | ◎5 トシッキーセカンド 18.1% / ○11 グラズヘイム 16.7% / ▲8 パーセルペーパー 15.7% / △4 ロードベルファスト 11.4% / ★6 アイビースピネル 11.1% | 1着:1番／2着:3番／3着:5番 | 複勝 | 10000 | 0 | 4200 | -5800 |
| 12-19 18:45 | NAR nar-20261219-31-08 | strong_logistic_c010_v2 | S2_core_low_variance | ◎5 トシッキーセカンド 18.1% / ○11 グラズヘイム 16.7% / ▲8 パーセルペーパー 15.7% / △4 ロードベルファスト 11.4% / ★6 アイビースピネル 11.1% | 1着:1番／2着:3番／3着:5番 | 複勝 | 10000 | 0 | 7000 | -3000 |
| 12-19 18:45 | NAR nar-20261219-31-08 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎5 トシッキーセカンド 18.1% / ○11 グラズヘイム 16.7% / ▲8 パーセルペーパー 15.7% / △4 ロードベルファスト 11.4% / ★6 アイビースピネル 11.1% | 1着:1番／2着:3番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 18:45 | NAR nar-20261219-31-08 | strong_logistic_c010_v2 | S4_trio_leverage | ◎5 トシッキーセカンド 18.1% / ○11 グラズヘイム 16.7% / ▲8 パーセルペーパー 15.7% / △4 ロードベルファスト 11.4% / ★6 アイビースピネル 11.1% | 1着:1番／2着:3番／3着:5番 | 複勝 | 10000 | 0 | 5600 | -4400 |
| 12-19 18:45 | NAR nar-20261219-31-08 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎5 トシッキーセカンド 18.1% / ○11 グラズヘイム 16.7% / ▲8 パーセルペーパー 15.7% / △4 ロードベルファスト 11.4% / ★6 アイビースピネル 11.1% | 1着:1番／2着:3番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 18:45 | NAR nar-20261219-31-08 | strong_logistic_c010_v2 | S6_equalized_win | ◎5 トシッキーセカンド 18.1% / ○11 グラズヘイム 16.7% / ▲8 パーセルペーパー 15.7% / △4 ロードベルファスト 11.4% / ★6 アイビースピネル 11.1% | 1着:1番／2着:3番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 18:35 | NAR nar-20261219-32-07 | race_relative_calibrated_v4 | S1_equal_5types | ◎10 ジュンヴァッテッド 30.6% / ○5 ラルス 24.5% / ▲3 ベッラモレーン 15.1% / △7 フミマーズ 7.7% / ★2 イケノエナガチャン 4.6% | 1着:3番／2着:10番／3着:5番 | 複勝／馬連／ワイド | 10000 | 0 | 14290 | 4290 |
| 12-19 18:35 | NAR nar-20261219-32-07 | race_relative_calibrated_v4 | S2_core_low_variance | ◎10 ジュンヴァッテッド 30.6% / ○5 ラルス 24.5% / ▲3 ベッラモレーン 15.1% / △7 フミマーズ 7.7% / ★2 イケノエナガチャン 4.6% | 1着:3番／2着:10番／3着:5番 | 複勝／ワイド | 10000 | 0 | 13050 | 3050 |
| 12-19 18:35 | NAR nar-20261219-32-07 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎10 ジュンヴァッテッド 30.6% / ○5 ラルス 24.5% / ▲3 ベッラモレーン 15.1% / △7 フミマーズ 7.7% / ★2 イケノエナガチャン 4.6% | 1着:3番／2着:10番／3着:5番 | 馬連／ワイド | 10000 | 0 | 18680 | 8680 |
| 12-19 18:35 | NAR nar-20261219-32-07 | race_relative_calibrated_v4 | S4_trio_leverage | ◎10 ジュンヴァッテッド 30.6% / ○5 ラルス 24.5% / ▲3 ベッラモレーン 15.1% / △7 フミマーズ 7.7% / ★2 イケノエナガチャン 4.6% | 1着:3番／2着:10番／3着:5番 | 複勝／ワイド | 10000 | 0 | 15100 | 5100 |
| 12-19 18:35 | NAR nar-20261219-32-07 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎10 ジュンヴァッテッド 30.6% / ○5 ラルス 24.5% / ▲3 ベッラモレーン 15.1% / △7 フミマーズ 7.7% / ★2 イケノエナガチャン 4.6% | 1着:3番／2着:10番／3着:5番 | ワイド／馬連 | 10000 | 0 | 18680 | 8680 |
| 12-19 18:35 | NAR nar-20261219-32-07 | race_relative_calibrated_v4 | S6_equalized_win | ◎10 ジュンヴァッテッド 30.6% / ○5 ラルス 24.5% / ▲3 ベッラモレーン 15.1% / △7 フミマーズ 7.7% / ★2 イケノエナガチャン 4.6% | 1着:3番／2着:10番／3着:5番 | 単勝 | 10000 | 0 | 6840 | -3160 |
| 12-19 18:35 | NAR nar-20261219-32-07 | strong_logistic_c010_v2 | S1_equal_5types | ◎5 ラルス 19.1% / ○3 ベッラモレーン 17.8% / ▲10 ジュンヴァッテッド 17.0% / △9 チャンピオンホース 10.3% / ★7 フミマーズ 7.0% | 1着:3番／2着:10番／3着:5番 | 複勝／ワイド | 10000 | 0 | 10950 | 950 |
| 12-19 18:35 | NAR nar-20261219-32-07 | strong_logistic_c010_v2 | S2_core_low_variance | ◎5 ラルス 19.1% / ○3 ベッラモレーン 17.8% / ▲10 ジュンヴァッテッド 17.0% / △9 チャンピオンホース 10.3% / ★7 フミマーズ 7.0% | 1着:3番／2着:10番／3着:5番 | 複勝／ワイド | 10000 | 0 | 13350 | 3350 |
| 12-19 18:35 | NAR nar-20261219-32-07 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎5 ラルス 19.1% / ○3 ベッラモレーン 17.8% / ▲10 ジュンヴァッテッド 17.0% / △9 チャンピオンホース 10.3% / ★7 フミマーズ 7.0% | 1着:3番／2着:10番／3着:5番 | ワイド | 10000 | 0 | 11270 | 1270 |
| 12-19 18:35 | NAR nar-20261219-32-07 | strong_logistic_c010_v2 | S4_trio_leverage | ◎5 ラルス 19.1% / ○3 ベッラモレーン 17.8% / ▲10 ジュンヴァッテッド 17.0% / △9 チャンピオンホース 10.3% / ★7 フミマーズ 7.0% | 1着:3番／2着:10番／3着:5番 | 複勝／ワイド | 10000 | 0 | 13900 | 3900 |
| 12-19 18:35 | NAR nar-20261219-32-07 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎5 ラルス 19.1% / ○3 ベッラモレーン 17.8% / ▲10 ジュンヴァッテッド 17.0% / △9 チャンピオンホース 10.3% / ★7 フミマーズ 7.0% | 1着:3番／2着:10番／3着:5番 | ワイド | 10000 | 0 | 19530 | 9530 |
| 12-19 18:35 | NAR nar-20261219-32-07 | strong_logistic_c010_v2 | S6_equalized_win | ◎5 ラルス 19.1% / ○3 ベッラモレーン 17.8% / ▲10 ジュンヴァッテッド 17.0% / △9 チャンピオンホース 10.3% / ★7 フミマーズ 7.0% | 1着:3番／2着:10番／3着:5番 | 単勝 | 10000 | 0 | 6840 | -3160 |
| 12-19 18:15 | NAR nar-20261219-31-07 | race_relative_calibrated_v4 | S1_equal_5types | ◎8 マオノムサシ 55.4% / ○7 プラニスフェリオ 17.8% / ▲12 リアルパラダイス 6.9% / △9 ランツェンライター 6.6% / ★2 ホーリーバローズ 2.8% | 1着:12番／2着:9番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 18:15 | NAR nar-20261219-31-07 | race_relative_calibrated_v4 | S2_core_low_variance | ◎8 マオノムサシ 55.4% / ○7 プラニスフェリオ 17.8% / ▲12 リアルパラダイス 6.9% / △9 ランツェンライター 6.6% / ★2 ホーリーバローズ 2.8% | 1着:12番／2着:9番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 18:15 | NAR nar-20261219-31-07 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎8 マオノムサシ 55.4% / ○7 プラニスフェリオ 17.8% / ▲12 リアルパラダイス 6.9% / △9 ランツェンライター 6.6% / ★2 ホーリーバローズ 2.8% | 1着:12番／2着:9番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 18:15 | NAR nar-20261219-31-07 | race_relative_calibrated_v4 | S4_trio_leverage | ◎8 マオノムサシ 55.4% / ○7 プラニスフェリオ 17.8% / ▲12 リアルパラダイス 6.9% / △9 ランツェンライター 6.6% / ★2 ホーリーバローズ 2.8% | 1着:12番／2着:9番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 18:15 | NAR nar-20261219-31-07 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎8 マオノムサシ 55.4% / ○7 プラニスフェリオ 17.8% / ▲12 リアルパラダイス 6.9% / △9 ランツェンライター 6.6% / ★2 ホーリーバローズ 2.8% | 1着:12番／2着:9番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 18:15 | NAR nar-20261219-31-07 | strong_logistic_c010_v2 | S1_equal_5types | ◎8 マオノムサシ 19.2% / ○12 リアルパラダイス 16.9% / ▲9 ランツェンライター 14.1% / △7 プラニスフェリオ 14.0% / ★10 オーシンミリオン 7.6% | 1着:12番／2着:9番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 18:15 | NAR nar-20261219-31-07 | strong_logistic_c010_v2 | S2_core_low_variance | ◎8 マオノムサシ 19.2% / ○12 リアルパラダイス 16.9% / ▲9 ランツェンライター 14.1% / △7 プラニスフェリオ 14.0% / ★10 オーシンミリオン 7.6% | 1着:12番／2着:9番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 18:15 | NAR nar-20261219-31-07 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎8 マオノムサシ 19.2% / ○12 リアルパラダイス 16.9% / ▲9 ランツェンライター 14.1% / △7 プラニスフェリオ 14.0% / ★10 オーシンミリオン 7.6% | 1着:12番／2着:9番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 18:15 | NAR nar-20261219-31-07 | strong_logistic_c010_v2 | S4_trio_leverage | ◎8 マオノムサシ 19.2% / ○12 リアルパラダイス 16.9% / ▲9 ランツェンライター 14.1% / △7 プラニスフェリオ 14.0% / ★10 オーシンミリオン 7.6% | 1着:12番／2着:9番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 18:15 | NAR nar-20261219-31-07 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎8 マオノムサシ 19.2% / ○12 リアルパラダイス 16.9% / ▲9 ランツェンライター 14.1% / △7 プラニスフェリオ 14.0% / ★10 オーシンミリオン 7.6% | 1着:12番／2着:9番／3着:7番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 18:05 | NAR nar-20261219-32-06 | race_relative_calibrated_v4 | S1_equal_5types | ◎3 モーニングダリア 55.0% / ○5 スパークルレイ 13.8% / ▲7 ドリームゴーズオン 6.7% / △10 アエノホープ 4.8% / ★4 チェラブ 4.4% | 1着:3番／2着:5番／3着:2番 | 単勝／複勝／馬連／ワイド | 10000 | 0 | 9030 | -970 |
| 12-19 18:05 | NAR nar-20261219-32-06 | race_relative_calibrated_v4 | S2_core_low_variance | ◎3 モーニングダリア 55.0% / ○5 スパークルレイ 13.8% / ▲7 ドリームゴーズオン 6.7% / △10 アエノホープ 4.8% / ★4 チェラブ 4.4% | 1着:3番／2着:5番／3着:2番 | 複勝／単勝／ワイド | 10000 | 0 | 9700 | -300 |
| 12-19 18:05 | NAR nar-20261219-32-06 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎3 モーニングダリア 55.0% / ○5 スパークルレイ 13.8% / ▲7 ドリームゴーズオン 6.7% / △10 アエノホープ 4.8% / ★4 チェラブ 4.4% | 1着:3番／2着:5番／3着:2番 | 馬連／ワイド | 10000 | 0 | 8520 | -1480 |
| 12-19 18:05 | NAR nar-20261219-32-06 | race_relative_calibrated_v4 | S4_trio_leverage | ◎3 モーニングダリア 55.0% / ○5 スパークルレイ 13.8% / ▲7 ドリームゴーズオン 6.7% / △10 アエノホープ 4.8% / ★4 チェラブ 4.4% | 1着:3番／2着:5番／3着:2番 | 単勝／複勝／ワイド | 10000 | 0 | 10800 | 800 |
| 12-19 18:05 | NAR nar-20261219-32-06 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎3 モーニングダリア 55.0% / ○5 スパークルレイ 13.8% / ▲7 ドリームゴーズオン 6.7% / △10 アエノホープ 4.8% / ★4 チェラブ 4.4% | 1着:3番／2着:5番／3着:2番 | 単勝／馬連／複勝 | 10000 | 0 | 11730 | 1730 |
| 12-19 18:05 | NAR nar-20261219-32-06 | race_relative_calibrated_v4 | S6_equalized_win | ◎3 モーニングダリア 55.0% / ○5 スパークルレイ 13.8% / ▲7 ドリームゴーズオン 6.7% / △10 アエノホープ 4.8% / ★4 チェラブ 4.4% | 1着:3番／2着:5番／3着:2番 | 単勝 | 10000 | 0 | 10140 | 140 |
| 12-19 18:05 | NAR nar-20261219-32-06 | strong_logistic_c010_v2 | S1_equal_5types | ◎3 モーニングダリア 21.3% / ○5 スパークルレイ 12.0% / ▲6 ピコリーナ 10.7% / △10 アエノホープ 10.2% / ★8 テイエムリチャード 10.0% | 1着:3番／2着:5番／3着:2番 | 単勝／複勝／馬連／ワイド | 10000 | 0 | 9030 | -970 |
| 12-19 18:05 | NAR nar-20261219-32-06 | strong_logistic_c010_v2 | S2_core_low_variance | ◎3 モーニングダリア 21.3% / ○5 スパークルレイ 12.0% / ▲6 ピコリーナ 10.7% / △10 アエノホープ 10.2% / ★8 テイエムリチャード 10.0% | 1着:3番／2着:5番／3着:2番 | 複勝／単勝／ワイド | 10000 | 0 | 9700 | -300 |
| 12-19 18:05 | NAR nar-20261219-32-06 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎3 モーニングダリア 21.3% / ○5 スパークルレイ 12.0% / ▲6 ピコリーナ 10.7% / △10 アエノホープ 10.2% / ★8 テイエムリチャード 10.0% | 1着:3番／2着:5番／3着:2番 | 馬連／ワイド | 10000 | 0 | 5930 | -4070 |
| 12-19 18:05 | NAR nar-20261219-32-06 | strong_logistic_c010_v2 | S4_trio_leverage | ◎3 モーニングダリア 21.3% / ○5 スパークルレイ 12.0% / ▲6 ピコリーナ 10.7% / △10 アエノホープ 10.2% / ★8 テイエムリチャード 10.0% | 1着:3番／2着:5番／3着:2番 | 単勝／複勝／ワイド | 10000 | 0 | 10800 | 800 |
| 12-19 18:05 | NAR nar-20261219-32-06 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎3 モーニングダリア 21.3% / ○5 スパークルレイ 12.0% / ▲6 ピコリーナ 10.7% / △10 アエノホープ 10.2% / ★8 テイエムリチャード 10.0% | 1着:3番／2着:5番／3着:2番 | ワイド／馬連 | 10000 | 0 | 7210 | -2790 |
| 12-19 18:05 | NAR nar-20261219-32-06 | strong_logistic_c010_v2 | S6_equalized_win | ◎3 モーニングダリア 21.3% / ○5 スパークルレイ 12.0% / ▲6 ピコリーナ 10.7% / △10 アエノホープ 10.2% / ★8 テイエムリチャード 10.0% | 1着:3番／2着:5番／3着:2番 | 単勝 | 10000 | 0 | 9880 | -120 |
| 12-19 17:45 | NAR nar-20261219-31-06 | race_relative_calibrated_v4 | S1_equal_5types | ◎7 スターアスコット 40.7% / ○5 ベアエクスプレス 15.8% / ▲11 デアアテナ 15.4% / △1 スリーキズナヒメ 9.8% / ★6 ワンダーミューズ 7.3% | 1着:7番／2着:2番／3着:5番 | 単勝／複勝／ワイド | 10000 | 0 | 9000 | -1000 |
| 12-19 17:45 | NAR nar-20261219-31-06 | race_relative_calibrated_v4 | S2_core_low_variance | ◎7 スターアスコット 40.7% / ○5 ベアエクスプレス 15.8% / ▲11 デアアテナ 15.4% / △1 スリーキズナヒメ 9.8% / ★6 ワンダーミューズ 7.3% | 1着:7番／2着:2番／3着:5番 | 複勝／単勝／ワイド | 10000 | 0 | 11000 | 1000 |
| 12-19 17:45 | NAR nar-20261219-31-06 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎7 スターアスコット 40.7% / ○5 ベアエクスプレス 15.8% / ▲11 デアアテナ 15.4% / △1 スリーキズナヒメ 9.8% / ★6 ワンダーミューズ 7.3% | 1着:7番／2着:2番／3着:5番 | ワイド | 10000 | 0 | 3680 | -6320 |
| 12-19 17:45 | NAR nar-20261219-31-06 | race_relative_calibrated_v4 | S4_trio_leverage | ◎7 スターアスコット 40.7% / ○5 ベアエクスプレス 15.8% / ▲11 デアアテナ 15.4% / △1 スリーキズナヒメ 9.8% / ★6 ワンダーミューズ 7.3% | 1着:7番／2着:2番／3着:5番 | 単勝／複勝／ワイド | 10000 | 0 | 12400 | 2400 |
| 12-19 17:45 | NAR nar-20261219-31-06 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎7 スターアスコット 40.7% / ○5 ベアエクスプレス 15.8% / ▲11 デアアテナ 15.4% / △1 スリーキズナヒメ 9.8% / ★6 ワンダーミューズ 7.3% | 1着:7番／2着:2番／3着:5番 | 単勝／複勝 | 10000 | 0 | 11000 | 1000 |
| 12-19 17:45 | NAR nar-20261219-31-06 | race_relative_calibrated_v4 | S6_equalized_win | ◎7 スターアスコット 40.7% / ○5 ベアエクスプレス 15.8% / ▲11 デアアテナ 15.4% / △1 スリーキズナヒメ 9.8% / ★6 ワンダーミューズ 7.3% | 1着:7番／2着:2番／3着:5番 | 単勝 | 10000 | 0 | 4140 | -5860 |
| 12-19 17:45 | NAR nar-20261219-31-06 | strong_logistic_c010_v2 | S1_equal_5types | ◎7 スターアスコット 28.5% / ○5 ベアエクスプレス 11.6% / ▲11 デアアテナ 11.3% / △10 アキロック 8.6% / ★2 シデンイッセン 7.8% | 1着:7番／2着:2番／3着:5番 | 単勝／複勝／ワイド | 10000 | 0 | 9000 | -1000 |
| 12-19 17:45 | NAR nar-20261219-31-06 | strong_logistic_c010_v2 | S2_core_low_variance | ◎7 スターアスコット 28.5% / ○5 ベアエクスプレス 11.6% / ▲11 デアアテナ 11.3% / △10 アキロック 8.6% / ★2 シデンイッセン 7.8% | 1着:7番／2着:2番／3着:5番 | 複勝／単勝／ワイド | 10000 | 0 | 11000 | 1000 |
| 12-19 17:45 | NAR nar-20261219-31-06 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎7 スターアスコット 28.5% / ○5 ベアエクスプレス 11.6% / ▲11 デアアテナ 11.3% / △10 アキロック 8.6% / ★2 シデンイッセン 7.8% | 1着:7番／2着:2番／3着:5番 | ワイド | 10000 | 0 | 3520 | -6480 |
| 12-19 17:45 | NAR nar-20261219-31-06 | strong_logistic_c010_v2 | S4_trio_leverage | ◎7 スターアスコット 28.5% / ○5 ベアエクスプレス 11.6% / ▲11 デアアテナ 11.3% / △10 アキロック 8.6% / ★2 シデンイッセン 7.8% | 1着:7番／2着:2番／3着:5番 | 単勝／複勝／ワイド | 10000 | 0 | 12400 | 2400 |
| 12-19 17:45 | NAR nar-20261219-31-06 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎7 スターアスコット 28.5% / ○5 ベアエクスプレス 11.6% / ▲11 デアアテナ 11.3% / △10 アキロック 8.6% / ★2 シデンイッセン 7.8% | 1着:7番／2着:2番／3着:5番 | ワイド | 10000 | 0 | 6400 | -3600 |
| 12-19 17:45 | NAR nar-20261219-31-06 | strong_logistic_c010_v2 | S6_equalized_win | ◎7 スターアスコット 28.5% / ○5 ベアエクスプレス 11.6% / ▲11 デアアテナ 11.3% / △10 アキロック 8.6% / ★2 シデンイッセン 7.8% | 1着:7番／2着:2番／3着:5番 | 単勝 | 10000 | 0 | 6300 | -3700 |
| 12-19 17:35 | NAR nar-20261219-32-05 | race_relative_calibrated_v4 | S1_equal_5types | ◎10 マイネルジーニアス 31.9% / ○5 ラヴィングチャンプ 27.1% / ▲8 ウィンストラテジー 13.8% / △9 リーフアクアリウム 9.5% / ★2 ベイリーテソーロ 6.4% | 1着:2番／2着:5番／3着:10番 | 複勝／ワイド | 10000 | 0 | 8850 | -1150 |
| 12-19 17:35 | NAR nar-20261219-32-05 | race_relative_calibrated_v4 | S2_core_low_variance | ◎10 マイネルジーニアス 31.9% / ○5 ラヴィングチャンプ 27.1% / ▲8 ウィンストラテジー 13.8% / △9 リーフアクアリウム 9.5% / ★2 ベイリーテソーロ 6.4% | 1着:2番／2着:5番／3着:10番 | 複勝／ワイド | 10000 | 0 | 11450 | 1450 |
| 12-19 17:35 | NAR nar-20261219-32-05 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎10 マイネルジーニアス 31.9% / ○5 ラヴィングチャンプ 27.1% / ▲8 ウィンストラテジー 13.8% / △9 リーフアクアリウム 9.5% / ★2 ベイリーテソーロ 6.4% | 1着:2番／2着:5番／3着:10番 | ワイド | 10000 | 0 | 9570 | -430 |
| 12-19 17:35 | NAR nar-20261219-32-05 | race_relative_calibrated_v4 | S4_trio_leverage | ◎10 マイネルジーニアス 31.9% / ○5 ラヴィングチャンプ 27.1% / ▲8 ウィンストラテジー 13.8% / △9 リーフアクアリウム 9.5% / ★2 ベイリーテソーロ 6.4% | 1着:2番／2着:5番／3着:10番 | 複勝／ワイド | 10000 | 0 | 15100 | 5100 |
| 12-19 17:35 | NAR nar-20261219-32-05 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎10 マイネルジーニアス 31.9% / ○5 ラヴィングチャンプ 27.1% / ▲8 ウィンストラテジー 13.8% / △9 リーフアクアリウム 9.5% / ★2 ベイリーテソーロ 6.4% | 1着:2番／2着:5番／3着:10番 | ワイド | 10000 | 0 | 9570 | -430 |
| 12-19 17:35 | NAR nar-20261219-32-05 | race_relative_calibrated_v4 | S6_equalized_win | ◎10 マイネルジーニアス 31.9% / ○5 ラヴィングチャンプ 27.1% / ▲8 ウィンストラテジー 13.8% / △9 リーフアクアリウム 9.5% / ★2 ベイリーテソーロ 6.4% | 1着:2番／2着:5番／3着:10番 | 単勝 | 10000 | 0 | 6820 | -3180 |
| 12-19 17:35 | NAR nar-20261219-32-05 | strong_logistic_c010_v2 | S1_equal_5types | ◎10 マイネルジーニアス 20.3% / ○9 リーフアクアリウム 18.5% / ▲5 ラヴィングチャンプ 15.6% / △8 ウィンストラテジー 14.2% / ★2 ベイリーテソーロ 12.5% | 1着:2番／2着:5番／3着:10番 | 複勝／ワイド | 10000 | 0 | 8850 | -1150 |
| 12-19 17:35 | NAR nar-20261219-32-05 | strong_logistic_c010_v2 | S2_core_low_variance | ◎10 マイネルジーニアス 20.3% / ○9 リーフアクアリウム 18.5% / ▲5 ラヴィングチャンプ 15.6% / △8 ウィンストラテジー 14.2% / ★2 ベイリーテソーロ 12.5% | 1着:2番／2着:5番／3着:10番 | 複勝／ワイド | 10000 | 0 | 11450 | 1450 |
| 12-19 17:35 | NAR nar-20261219-32-05 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎10 マイネルジーニアス 20.3% / ○9 リーフアクアリウム 18.5% / ▲5 ラヴィングチャンプ 15.6% / △8 ウィンストラテジー 14.2% / ★2 ベイリーテソーロ 12.5% | 1着:2番／2着:5番／3着:10番 | ワイド | 10000 | 0 | 6270 | -3730 |
| 12-19 17:35 | NAR nar-20261219-32-05 | strong_logistic_c010_v2 | S4_trio_leverage | ◎10 マイネルジーニアス 20.3% / ○9 リーフアクアリウム 18.5% / ▲5 ラヴィングチャンプ 15.6% / △8 ウィンストラテジー 14.2% / ★2 ベイリーテソーロ 12.5% | 1着:2番／2着:5番／3着:10番 | 複勝／ワイド | 10000 | 0 | 8500 | -1500 |
| 12-19 17:35 | NAR nar-20261219-32-05 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎10 マイネルジーニアス 20.3% / ○9 リーフアクアリウム 18.5% / ▲5 ラヴィングチャンプ 15.6% / △8 ウィンストラテジー 14.2% / ★2 ベイリーテソーロ 12.5% | 1着:2番／2着:5番／3着:10番 | ワイド | 10000 | 0 | 6270 | -3730 |
| 12-19 17:35 | NAR nar-20261219-32-05 | strong_logistic_c010_v2 | S6_equalized_win | ◎10 マイネルジーニアス 20.3% / ○9 リーフアクアリウム 18.5% / ▲5 ラヴィングチャンプ 15.6% / △8 ウィンストラテジー 14.2% / ★2 ベイリーテソーロ 12.5% | 1着:2番／2着:5番／3着:10番 | 単勝 | 10000 | 0 | 6820 | -3180 |
| 12-19 17:10 | NAR nar-20261219-31-05 | race_relative_calibrated_v4 | S1_equal_5types | ◎9 ドンアチェカ 29.8% / ○7 クリノドラゴン 24.2% / ▲10 ゲンパチレオニダス 12.4% / △2 バシリス 11.8% / ★3 ハルノサムソン 7.6% | 1着:9番／2着:2番／3着:8番 | 単勝／複勝／馬連 | 10000 | 0 | 8000 | -2000 |
| 12-19 17:10 | NAR nar-20261219-31-05 | race_relative_calibrated_v4 | S2_core_low_variance | ◎9 ドンアチェカ 29.8% / ○7 クリノドラゴン 24.2% / ▲10 ゲンパチレオニダス 12.4% / △2 バシリス 11.8% / ★3 ハルノサムソン 7.6% | 1着:9番／2着:2番／3着:8番 | 複勝／単勝 | 10000 | 0 | 8100 | -1900 |
| 12-19 17:10 | NAR nar-20261219-31-05 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎9 ドンアチェカ 29.8% / ○7 クリノドラゴン 24.2% / ▲10 ゲンパチレオニダス 12.4% / △2 バシリス 11.8% / ★3 ハルノサムソン 7.6% | 1着:9番／2着:2番／3着:8番 | 馬連／ワイド | 10000 | 0 | 5870 | -4130 |
| 12-19 17:10 | NAR nar-20261219-31-05 | race_relative_calibrated_v4 | S4_trio_leverage | ◎9 ドンアチェカ 29.8% / ○7 クリノドラゴン 24.2% / ▲10 ゲンパチレオニダス 12.4% / △2 バシリス 11.8% / ★3 ハルノサムソン 7.6% | 1着:9番／2着:2番／3着:8番 | 単勝／複勝 | 10000 | 0 | 7000 | -3000 |
| 12-19 17:10 | NAR nar-20261219-31-05 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎9 ドンアチェカ 29.8% / ○7 クリノドラゴン 24.2% / ▲10 ゲンパチレオニダス 12.4% / △2 バシリス 11.8% / ★3 ハルノサムソン 7.6% | 1着:9番／2着:2番／3着:8番 | ワイド／馬連 | 10000 | 0 | 5870 | -4130 |
| 12-19 17:10 | NAR nar-20261219-31-05 | race_relative_calibrated_v4 | S6_equalized_win | ◎9 ドンアチェカ 29.8% / ○7 クリノドラゴン 24.2% / ▲10 ゲンパチレオニダス 12.4% / △2 バシリス 11.8% / ★3 ハルノサムソン 7.6% | 1着:9番／2着:2番／3着:8番 | 単勝 | 10000 | 0 | 9100 | -900 |
| 12-19 17:10 | NAR nar-20261219-31-05 | strong_logistic_c010_v2 | S1_equal_5types | ◎10 ゲンパチレオニダス 22.6% / ○7 クリノドラゴン 16.2% / ▲9 ドンアチェカ 14.8% / △3 ハルノサムソン 13.2% / ★2 バシリス 11.0% | 1着:9番／2着:2番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 17:10 | NAR nar-20261219-31-05 | strong_logistic_c010_v2 | S2_core_low_variance | ◎10 ゲンパチレオニダス 22.6% / ○7 クリノドラゴン 16.2% / ▲9 ドンアチェカ 14.8% / △3 ハルノサムソン 13.2% / ★2 バシリス 11.0% | 1着:9番／2着:2番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 17:10 | NAR nar-20261219-31-05 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎10 ゲンパチレオニダス 22.6% / ○7 クリノドラゴン 16.2% / ▲9 ドンアチェカ 14.8% / △3 ハルノサムソン 13.2% / ★2 バシリス 11.0% | 1着:9番／2着:2番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 17:10 | NAR nar-20261219-31-05 | strong_logistic_c010_v2 | S4_trio_leverage | ◎10 ゲンパチレオニダス 22.6% / ○7 クリノドラゴン 16.2% / ▲9 ドンアチェカ 14.8% / △3 ハルノサムソン 13.2% / ★2 バシリス 11.0% | 1着:9番／2着:2番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 17:10 | NAR nar-20261219-31-05 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎10 ゲンパチレオニダス 22.6% / ○7 クリノドラゴン 16.2% / ▲9 ドンアチェカ 14.8% / △3 ハルノサムソン 13.2% / ★2 バシリス 11.0% | 1着:9番／2着:2番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 17:10 | NAR nar-20261219-31-05 | strong_logistic_c010_v2 | S6_equalized_win | ◎10 ゲンパチレオニダス 22.6% / ○7 クリノドラゴン 16.2% / ▲9 ドンアチェカ 14.8% / △3 ハルノサムソン 13.2% / ★2 バシリス 11.0% | 1着:9番／2着:2番／3着:8番 | 単勝 | 10000 | 0 | 9100 | -900 |
| 12-19 17:00 | NAR nar-20261219-32-04 | race_relative_calibrated_v4 | S1_equal_5types | ◎7 ブルーストレイル 36.0% / ○9 ライジングハース 23.5% / ▲2 ブラーブデシジョン 15.9% / △8 テイエムタワードン 10.7% / ★6 サーリアル 5.0% | 1着:7番／2着:9番／3着:2番 | 単勝／複勝／馬連／ワイド | 10000 | 0 | 20940 | 10940 |
| 12-19 17:00 | NAR nar-20261219-32-04 | race_relative_calibrated_v4 | S2_core_low_variance | ◎7 ブルーストレイル 36.0% / ○9 ライジングハース 23.5% / ▲2 ブラーブデシジョン 15.9% / △8 テイエムタワードン 10.7% / ★6 サーリアル 5.0% | 1着:7番／2着:9番／3着:2番 | 複勝／単勝／ワイド | 10000 | 0 | 21300 | 11300 |
| 12-19 17:00 | NAR nar-20261219-32-04 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎7 ブルーストレイル 36.0% / ○9 ライジングハース 23.5% / ▲2 ブラーブデシジョン 15.9% / △8 テイエムタワードン 10.7% / ★6 サーリアル 5.0% | 1着:7番／2着:9番／3着:2番 | 馬連／ワイド | 10000 | 0 | 14180 | 4180 |
| 12-19 17:00 | NAR nar-20261219-32-04 | race_relative_calibrated_v4 | S4_trio_leverage | ◎7 ブルーストレイル 36.0% / ○9 ライジングハース 23.5% / ▲2 ブラーブデシジョン 15.9% / △8 テイエムタワードン 10.7% / ★6 サーリアル 5.0% | 1着:7番／2着:9番／3着:2番 | 単勝／複勝／ワイド | 10000 | 0 | 21200 | 11200 |
| 12-19 17:00 | NAR nar-20261219-32-04 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎7 ブルーストレイル 36.0% / ○9 ライジングハース 23.5% / ▲2 ブラーブデシジョン 15.9% / △8 テイエムタワードン 10.7% / ★6 サーリアル 5.0% | 1着:7番／2着:9番／3着:2番 | ワイド／馬連 | 10000 | 0 | 14180 | 4180 |
| 12-19 17:00 | NAR nar-20261219-32-04 | race_relative_calibrated_v4 | S6_equalized_win | ◎7 ブルーストレイル 36.0% / ○9 ライジングハース 23.5% / ▲2 ブラーブデシジョン 15.9% / △8 テイエムタワードン 10.7% / ★6 サーリアル 5.0% | 1着:7番／2着:9番／3着:2番 | 単勝 | 10000 | 0 | 4700 | -5300 |
| 12-19 17:00 | NAR nar-20261219-32-04 | strong_logistic_c010_v2 | S1_equal_5types | ◎9 ライジングハース 27.7% / ○7 ブルーストレイル 18.8% / ▲2 ブラーブデシジョン 18.7% / △8 テイエムタワードン 10.3% / ★10 カシノアミュレット 7.7% | 1着:7番／2着:9番／3着:2番 | 複勝／馬連／ワイド | 10000 | 0 | 9740 | -260 |
| 12-19 17:00 | NAR nar-20261219-32-04 | strong_logistic_c010_v2 | S2_core_low_variance | ◎9 ライジングハース 27.7% / ○7 ブルーストレイル 18.8% / ▲2 ブラーブデシジョン 18.7% / △8 テイエムタワードン 10.3% / ★10 カシノアミュレット 7.7% | 1着:7番／2着:9番／3着:2番 | 複勝／ワイド | 10000 | 0 | 9500 | -500 |
| 12-19 17:00 | NAR nar-20261219-32-04 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎9 ライジングハース 27.7% / ○7 ブルーストレイル 18.8% / ▲2 ブラーブデシジョン 18.7% / △8 テイエムタワードン 10.3% / ★10 カシノアミュレット 7.7% | 1着:7番／2着:9番／3着:2番 | 馬連／ワイド | 10000 | 0 | 12020 | 2020 |
| 12-19 17:00 | NAR nar-20261219-32-04 | strong_logistic_c010_v2 | S4_trio_leverage | ◎9 ライジングハース 27.7% / ○7 ブルーストレイル 18.8% / ▲2 ブラーブデシジョン 18.7% / △8 テイエムタワードン 10.3% / ★10 カシノアミュレット 7.7% | 1着:7番／2着:9番／3着:2番 | 複勝／ワイド | 10000 | 0 | 10000 | 0 |
| 12-19 17:00 | NAR nar-20261219-32-04 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎9 ライジングハース 27.7% / ○7 ブルーストレイル 18.8% / ▲2 ブラーブデシジョン 18.7% / △8 テイエムタワードン 10.3% / ★10 カシノアミュレット 7.7% | 1着:7番／2着:9番／3着:2番 | ワイド／馬連 | 10000 | 0 | 12020 | 2020 |
| 12-19 17:00 | NAR nar-20261219-32-04 | strong_logistic_c010_v2 | S6_equalized_win | ◎9 ライジングハース 27.7% / ○7 ブルーストレイル 18.8% / ▲2 ブラーブデシジョン 18.7% / △8 テイエムタワードン 10.3% / ★10 カシノアミュレット 7.7% | 1着:7番／2着:9番／3着:2番 | 単勝 | 10000 | 0 | 3760 | -6240 |
| 12-19 16:35 | NAR nar-20261219-31-04 | race_relative_calibrated_v4 | S1_equal_5types | ◎5 メイショウハマギク 43.5% / ○4 アリアルブラック 19.2% / ▲11 ディープギルドン 5.9% / △2 ノーブルラン 5.7% / ★1 ドテライヤツ 5.6% | 1着:3番／2着:1番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 16:35 | NAR nar-20261219-31-04 | race_relative_calibrated_v4 | S2_core_low_variance | ◎5 メイショウハマギク 43.5% / ○4 アリアルブラック 19.2% / ▲11 ディープギルドン 5.9% / △2 ノーブルラン 5.7% / ★1 ドテライヤツ 5.6% | 1着:3番／2着:1番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 16:35 | NAR nar-20261219-31-04 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎5 メイショウハマギク 43.5% / ○4 アリアルブラック 19.2% / ▲11 ディープギルドン 5.9% / △2 ノーブルラン 5.7% / ★1 ドテライヤツ 5.6% | 1着:3番／2着:1番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 16:35 | NAR nar-20261219-31-04 | race_relative_calibrated_v4 | S4_trio_leverage | ◎5 メイショウハマギク 43.5% / ○4 アリアルブラック 19.2% / ▲11 ディープギルドン 5.9% / △2 ノーブルラン 5.7% / ★1 ドテライヤツ 5.6% | 1着:3番／2着:1番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 16:35 | NAR nar-20261219-31-04 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎5 メイショウハマギク 43.5% / ○4 アリアルブラック 19.2% / ▲11 ディープギルドン 5.9% / △2 ノーブルラン 5.7% / ★1 ドテライヤツ 5.6% | 1着:3番／2着:1番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 16:35 | NAR nar-20261219-31-04 | race_relative_calibrated_v4 | S6_equalized_win | ◎5 メイショウハマギク 43.5% / ○4 アリアルブラック 19.2% / ▲11 ディープギルドン 5.9% / △2 ノーブルラン 5.7% / ★1 ドテライヤツ 5.6% | 1着:3番／2着:1番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 16:35 | NAR nar-20261219-31-04 | strong_logistic_c010_v2 | S1_equal_5types | ◎5 メイショウハマギク 22.6% / ○4 アリアルブラック 13.6% / ▲10 ヴィアダクト 13.3% / △11 ディープギルドン 12.9% / ★2 ノーブルラン 8.3% | 1着:3番／2着:1番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 16:35 | NAR nar-20261219-31-04 | strong_logistic_c010_v2 | S2_core_low_variance | ◎5 メイショウハマギク 22.6% / ○4 アリアルブラック 13.6% / ▲10 ヴィアダクト 13.3% / △11 ディープギルドン 12.9% / ★2 ノーブルラン 8.3% | 1着:3番／2着:1番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 16:35 | NAR nar-20261219-31-04 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎5 メイショウハマギク 22.6% / ○4 アリアルブラック 13.6% / ▲10 ヴィアダクト 13.3% / △11 ディープギルドン 12.9% / ★2 ノーブルラン 8.3% | 1着:3番／2着:1番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 16:35 | NAR nar-20261219-31-04 | strong_logistic_c010_v2 | S4_trio_leverage | ◎5 メイショウハマギク 22.6% / ○4 アリアルブラック 13.6% / ▲10 ヴィアダクト 13.3% / △11 ディープギルドン 12.9% / ★2 ノーブルラン 8.3% | 1着:3番／2着:1番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 16:35 | NAR nar-20261219-31-04 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎5 メイショウハマギク 22.6% / ○4 アリアルブラック 13.6% / ▲10 ヴィアダクト 13.3% / △11 ディープギルドン 12.9% / ★2 ノーブルラン 8.3% | 1着:3番／2着:1番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 16:35 | NAR nar-20261219-31-04 | strong_logistic_c010_v2 | S6_equalized_win | ◎5 メイショウハマギク 22.6% / ○4 アリアルブラック 13.6% / ▲10 ヴィアダクト 13.3% / △11 ディープギルドン 12.9% / ★2 ノーブルラン 8.3% | 1着:3番／2着:1番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 16:05 | NAR nar-20261219-31-03 | race_relative_calibrated_v4 | S1_equal_5types | ◎9 デルマタカチホ 30.4% / ○5 ティアップシャイン 25.5% / ▲10 ブラストビート 17.3% / △4 メイショウユウゲン 9.0% / ★2 ツイスティドシルク 5.5% | 1着:9番／2着:10番／3着:3番 | 単勝／複勝／馬連／ワイド | 10000 | 0 | 9750 | -250 |
| 12-19 16:05 | NAR nar-20261219-31-03 | race_relative_calibrated_v4 | S2_core_low_variance | ◎9 デルマタカチホ 30.4% / ○5 ティアップシャイン 25.5% / ▲10 ブラストビート 17.3% / △4 メイショウユウゲン 9.0% / ★2 ツイスティドシルク 5.5% | 1着:9番／2着:10番／3着:3番 | 複勝／単勝／ワイド | 10000 | 0 | 9650 | -350 |
| 12-19 16:05 | NAR nar-20261219-31-03 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎9 デルマタカチホ 30.4% / ○5 ティアップシャイン 25.5% / ▲10 ブラストビート 17.3% / △4 メイショウユウゲン 9.0% / ★2 ツイスティドシルク 5.5% | 1着:9番／2着:10番／3着:3番 | 馬連／ワイド | 10000 | 0 | 7050 | -2950 |
| 12-19 16:05 | NAR nar-20261219-31-03 | race_relative_calibrated_v4 | S4_trio_leverage | ◎9 デルマタカチホ 30.4% / ○5 ティアップシャイン 25.5% / ▲10 ブラストビート 17.3% / △4 メイショウユウゲン 9.0% / ★2 ツイスティドシルク 5.5% | 1着:9番／2着:10番／3着:3番 | 単勝／複勝／ワイド | 10000 | 0 | 7900 | -2100 |
| 12-19 16:05 | NAR nar-20261219-31-03 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎9 デルマタカチホ 30.4% / ○5 ティアップシャイン 25.5% / ▲10 ブラストビート 17.3% / △4 メイショウユウゲン 9.0% / ★2 ツイスティドシルク 5.5% | 1着:9番／2着:10番／3着:3番 | ワイド／馬連 | 10000 | 0 | 7050 | -2950 |
| 12-19 16:05 | NAR nar-20261219-31-03 | race_relative_calibrated_v4 | S6_equalized_win | ◎9 デルマタカチホ 30.4% / ○5 ティアップシャイン 25.5% / ▲10 ブラストビート 17.3% / △4 メイショウユウゲン 9.0% / ★2 ツイスティドシルク 5.5% | 1着:9番／2着:10番／3着:3番 | 単勝 | 10000 | 0 | 8880 | -1120 |
| 12-19 16:05 | NAR nar-20261219-31-03 | strong_logistic_c010_v2 | S1_equal_5types | ◎5 ティアップシャイン 27.4% / ○10 ブラストビート 15.9% / ▲9 デルマタカチホ 13.4% / △2 ツイスティドシルク 9.4% / ★7 スマイル 7.0% | 1着:9番／2着:10番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 16:05 | NAR nar-20261219-31-03 | strong_logistic_c010_v2 | S2_core_low_variance | ◎5 ティアップシャイン 27.4% / ○10 ブラストビート 15.9% / ▲9 デルマタカチホ 13.4% / △2 ツイスティドシルク 9.4% / ★7 スマイル 7.0% | 1着:9番／2着:10番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 16:05 | NAR nar-20261219-31-03 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎5 ティアップシャイン 27.4% / ○10 ブラストビート 15.9% / ▲9 デルマタカチホ 13.4% / △2 ツイスティドシルク 9.4% / ★7 スマイル 7.0% | 1着:9番／2着:10番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 16:05 | NAR nar-20261219-31-03 | strong_logistic_c010_v2 | S4_trio_leverage | ◎5 ティアップシャイン 27.4% / ○10 ブラストビート 15.9% / ▲9 デルマタカチホ 13.4% / △2 ツイスティドシルク 9.4% / ★7 スマイル 7.0% | 1着:9番／2着:10番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 16:05 | NAR nar-20261219-31-03 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎5 ティアップシャイン 27.4% / ○10 ブラストビート 15.9% / ▲9 デルマタカチホ 13.4% / △2 ツイスティドシルク 9.4% / ★7 スマイル 7.0% | 1着:9番／2着:10番／3着:3番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 16:05 | NAR nar-20261219-31-03 | strong_logistic_c010_v2 | S6_equalized_win | ◎5 ティアップシャイン 27.4% / ○10 ブラストビート 15.9% / ▲9 デルマタカチホ 13.4% / △2 ツイスティドシルク 9.4% / ★7 スマイル 7.0% | 1着:9番／2着:10番／3着:3番 | 単勝 | 10000 | 0 | 9000 | -1000 |
| 12-19 15:55 | NAR nar-20261219-32-02 | race_relative_calibrated_v4 | S1_equal_5types | ◎6 イケメンモンスター 34.5% / ○3 ダイメイサンシ 29.0% / ▲4 ケイキカーネ 10.9% / △8 ハクアイレーヴ 9.2% / ★9 プレアボス 6.4% | 1着:6番／2着:4番／3着:2番 | 単勝／複勝／馬連／ワイド | 10000 | 0 | 8860 | -1140 |
| 12-19 15:55 | NAR nar-20261219-32-02 | race_relative_calibrated_v4 | S2_core_low_variance | ◎6 イケメンモンスター 34.5% / ○3 ダイメイサンシ 29.0% / ▲4 ケイキカーネ 10.9% / △8 ハクアイレーヴ 9.2% / ★9 プレアボス 6.4% | 1着:6番／2着:4番／3着:2番 | 複勝／単勝／ワイド | 10000 | 0 | 9250 | -750 |
| 12-19 15:55 | NAR nar-20261219-32-02 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎6 イケメンモンスター 34.5% / ○3 ダイメイサンシ 29.0% / ▲4 ケイキカーネ 10.9% / △8 ハクアイレーヴ 9.2% / ★9 プレアボス 6.4% | 1着:6番／2着:4番／3着:2番 | 馬連／ワイド | 10000 | 0 | 4240 | -5760 |
| 12-19 15:55 | NAR nar-20261219-32-02 | race_relative_calibrated_v4 | S4_trio_leverage | ◎6 イケメンモンスター 34.5% / ○3 ダイメイサンシ 29.0% / ▲4 ケイキカーネ 10.9% / △8 ハクアイレーヴ 9.2% / ★9 プレアボス 6.4% | 1着:6番／2着:4番／3着:2番 | 単勝／複勝／ワイド | 10000 | 0 | 7500 | -2500 |
| 12-19 15:55 | NAR nar-20261219-32-02 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎6 イケメンモンスター 34.5% / ○3 ダイメイサンシ 29.0% / ▲4 ケイキカーネ 10.9% / △8 ハクアイレーヴ 9.2% / ★9 プレアボス 6.4% | 1着:6番／2着:4番／3着:2番 | ワイド／馬連 | 10000 | 0 | 4240 | -5760 |
| 12-19 15:55 | NAR nar-20261219-32-02 | race_relative_calibrated_v4 | S6_equalized_win | ◎6 イケメンモンスター 34.5% / ○3 ダイメイサンシ 29.0% / ▲4 ケイキカーネ 10.9% / △8 ハクアイレーヴ 9.2% / ★9 プレアボス 6.4% | 1着:6番／2着:4番／3着:2番 | 単勝 | 10000 | 0 | 8600 | -1400 |
| 12-19 15:55 | NAR nar-20261219-32-02 | strong_logistic_c010_v2 | S1_equal_5types | ◎3 ダイメイサンシ 38.5% / ○9 プレアボス 23.8% / ▲6 イケメンモンスター 12.8% / △8 ハクアイレーヴ 6.7% / ★7 タイムオブリバー 4.9% | 1着:6番／2着:4番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 15:55 | NAR nar-20261219-32-02 | strong_logistic_c010_v2 | S2_core_low_variance | ◎3 ダイメイサンシ 38.5% / ○9 プレアボス 23.8% / ▲6 イケメンモンスター 12.8% / △8 ハクアイレーヴ 6.7% / ★7 タイムオブリバー 4.9% | 1着:6番／2着:4番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 15:55 | NAR nar-20261219-32-02 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎3 ダイメイサンシ 38.5% / ○9 プレアボス 23.8% / ▲6 イケメンモンスター 12.8% / △8 ハクアイレーヴ 6.7% / ★7 タイムオブリバー 4.9% | 1着:6番／2着:4番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 15:55 | NAR nar-20261219-32-02 | strong_logistic_c010_v2 | S4_trio_leverage | ◎3 ダイメイサンシ 38.5% / ○9 プレアボス 23.8% / ▲6 イケメンモンスター 12.8% / △8 ハクアイレーヴ 6.7% / ★7 タイムオブリバー 4.9% | 1着:6番／2着:4番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 15:55 | NAR nar-20261219-32-02 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎3 ダイメイサンシ 38.5% / ○9 プレアボス 23.8% / ▲6 イケメンモンスター 12.8% / △8 ハクアイレーヴ 6.7% / ★7 タイムオブリバー 4.9% | 1着:6番／2着:4番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-19 15:55 | NAR nar-20261219-32-02 | strong_logistic_c010_v2 | S6_equalized_win | ◎3 ダイメイサンシ 38.5% / ○9 プレアボス 23.8% / ▲6 イケメンモンスター 12.8% / △8 ハクアイレーヴ 6.7% / ★7 タイムオブリバー 4.9% | 1着:6番／2着:4番／3着:2番 | 単勝 | 10000 | 0 | 8600 | -1400 |


## 事後の定量診断研究（Layer A/B）
独立した事後診断。事前封印された昇格用レースを除外し、本番判定や配分を書き換えません。
診断入力コミット: fe57a82c63a15f3fe9bc9437f23c4cf315519997。候補取得 117 R、封印済み除外 458 R。
定量診断データSHA: 7362b11a89344bb943912cc3f198ad83246d331701bf8d8e5700f2ce6506a5f2
JRA: 適格精算 20 R、採点 0 R / 0 開催日。判定なし（標本不足または未計測）。
NAR: 適格精算 97 R、採点 40 R / 6 開催日。判定なし（標本不足または未計測）。
仮説 6 件、PR候補 0 件。


[統合研究モニターへ戻る](UNIFIED_MONITOR.md)
