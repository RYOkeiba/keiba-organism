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
NAR: 稼働モデル race_relative_calibrated_v4。適格学習 492件（学習済み）、候補 なし、比較 0件。新候補なし。
前の試験: race_relative_calibrated_v4 対 非公開の研究対照、300件。
昇格後監視: 標本不足（98件）。自動切戻しなし。前版の保存済み証跡と再現結果の照合が必要。

## 当日・今後の予想（JST）
| 発走 | 場コード・レース | 状態 | モデル | 印・馬名・勝率 | S5の仮想配分・理由／S1の対照 |
|---|---|---|---|---|---|
| 12-19 09:45 | JRA 07 / 1R | 窓を逃した | ― | ― | ― |
| 12-19 09:55 | JRA 09 / 1R | 窓を逃した | ― | ― | ― |
| 12-19 10:05 | JRA 06 / 1R | 窓を逃した | ― | ― | ― |
| 12-19 10:15 | JRA 07 / 2R | 窓を逃した | ― | ― | ― |
| 12-19 10:25 | JRA 09 / 2R | 窓を逃した | ― | ― | ― |
| 12-19 10:35 | JRA 06 / 2R | 窓を逃した | ― | ― | ― |
| 12-19 10:45 | JRA 07 / 3R | 窓を逃した | ― | ― | ― |
| 12-19 10:55 | JRA 09 / 3R | 窓を逃した | ― | ― | ― |
| 12-19 11:05 | JRA 06 / 3R | 窓を逃した | ― | ― | ― |
| 12-19 11:15 | JRA 07 / 4R | 窓を逃した | ― | ― | ― |
| 12-19 11:35 | JRA 06 / 4R | 窓を逃した | ― | ― | ― |
| 12-19 12:05 | JRA 07 / 5R | 窓を逃した | ― | ― | ― |
| 12-19 12:15 | JRA 09 / 5R | 窓を逃した | ― | ― | ― |
| 12-19 12:25 | JRA 06 / 5R | 窓を逃した | ― | ― | ― |
| 12-19 12:35 | JRA 07 / 6R | 窓を逃した | ― | ― | ― |
| 12-19 12:45 | JRA 09 / 6R | 窓を逃した | ― | ― | ― |
| 12-19 12:55 | JRA 06 / 6R | 窓を逃した | ― | ― | ― |
| 12-19 13:05 | JRA 07 / 7R | 窓を逃した | ― | ― | ― |
| 12-19 13:15 | JRA 09 / 7R | 窓を逃した | ― | ― | ― |
| 12-19 13:25 | JRA 06 / 7R | 窓を逃した | ― | ― | ― |
| 12-19 13:35 | JRA 07 / 8R | 窓を逃した | ― | ― | ― |
| 12-19 13:45 | JRA 09 / 8R | 窓を逃した | ― | ― | ― |
| 12-19 13:55 | JRA 06 / 8R | 窓を逃した | ― | ― | ― |
| 12-19 14:10 | JRA 07 / 9R | 窓を逃した | ― | ― | ― |
| 12-19 14:20 | JRA 09 / 9R | 窓を逃した | ― | ― | ― |
| 12-19 14:31 | JRA 06 / 9R | 窓を逃した | ― | ― | ― |
| 12-19 14:45 | JRA 07 / 10R | 窓を逃した | ― | ― | ― |
| 12-19 14:55 | JRA 09 / 10R | 窓を逃した | ― | ― | ― |
| 12-19 15:00 | NAR 31 / 1R | 発走前ロック | race_relative_calibrated_v4 / S1_equal_5types | ◎9 ラクホマレ 48.6% / ○11 カラバッシュ 8.6% / ▲7 ゼンノスタニング 8.4% / △12 エーデルクラフト 7.9% / ★8 リベラティオ 7.1% | 単勝 9 ¥2,000 / 複勝 9 ¥3,000 / 馬連 9-11 ¥700 / 馬連 7-9 ¥700 / 馬連 9-12 ¥600 / ワイド 9-11 ¥1,500 / ワイド 7-9 ¥1,500。未投資 ¥0。三連複を外し、単勝2,000円・複勝3,000円・馬連2,000円・ワイド3,000円。 |
| 12-19 15:00 | NAR 31 / 1R | 発走前ロック | race_relative_calibrated_v4 / S5_adaptive_allocator | ◎9 ラクホマレ 48.6% / ○11 カラバッシュ 8.6% / ▲7 ゼンノスタニング 8.4% / △12 エーデルクラフト 7.9% / ★8 リベラティオ 7.1% | 単勝 9 ¥5,000 / 馬連 9-11 ¥1,000 / 馬連 7-9 ¥1,000 / 馬連 9-12 ¥1,000 / 複勝 9 ¥2,000。未投資 ¥0。首位優勢なので、単勝5,000円・馬連3,000円・◎複勝2,000円。 p1=0.486、上位差=0.400、エントロピー=0.731。 |
| 12-19 15:00 | NAR 31 / 1R | 発走前ロック | strong_logistic_c010_v2 / S1_equal_5types | ◎9 ラクホマレ 28.3% / ○11 カラバッシュ 10.9% / ▲12 エーデルクラフト 10.6% / △7 ゼンノスタニング 9.8% / ★6 サンシャインビーチ 8.7% | 単勝 9 ¥2,000 / 複勝 9 ¥3,000 / 馬連 9-11 ¥700 / 馬連 9-12 ¥700 / 馬連 7-9 ¥600 / ワイド 9-11 ¥1,500 / ワイド 9-12 ¥1,500。未投資 ¥0。三連複を外し、単勝2,000円・複勝3,000円・馬連2,000円・ワイド3,000円。 |
| 12-19 15:00 | NAR 31 / 1R | 発走前ロック | strong_logistic_c010_v2 / S5_adaptive_allocator | ◎9 ラクホマレ 28.3% / ○11 カラバッシュ 10.9% / ▲12 エーデルクラフト 10.6% / △7 ゼンノスタニング 9.8% / ★6 サンシャインビーチ 8.7% | ワイド 9-11 ¥2,100 / ワイド 9-12 ¥2,000 / ワイド 7-9 ¥1,900 / 馬連 9-11 ¥1,400 / 馬連 9-12 ¥1,400 / 馬連 7-9 ¥1,200。未投資 ¥0。上位が競るためワイド・馬連へ配分。 p1=0.283、上位差=0.173、エントロピー=0.888。 |
| 12-19 15:05 | JRA 06 / 10R | 窓を逃した | ― | ― | ― |
| 12-19 15:20 | JRA 07 / 11R | 未ロック | ― | ― | ― |
| 12-19 15:20 | NAR 32 / 1R | 発走前ロック | race_relative_calibrated_v4 / S1_equal_5types | ◎7 ワッザイカ 39.9% / ○8 クラーケン 18.7% / ▲3 テムアメリカン 16.5% / △9 エカヒリオ 14.6% / ★1 クリアマインド 3.9% | 単勝 7 ¥2,000 / 複勝 7 ¥3,000 / 馬連 7-8 ¥700 / 馬連 3-7 ¥700 / 馬連 7-9 ¥600 / ワイド 7-8 ¥1,500 / ワイド 3-7 ¥1,500。未投資 ¥0。三連複を外し、単勝2,000円・複勝3,000円・馬連2,000円・ワイド3,000円。 |
| 12-19 15:20 | NAR 32 / 1R | 発走前ロック | race_relative_calibrated_v4 / S5_adaptive_allocator | ◎7 ワッザイカ 39.9% / ○8 クラーケン 18.7% / ▲3 テムアメリカン 16.5% / △9 エカヒリオ 14.6% / ★1 クリアマインド 3.9% | 単勝 7 ¥5,000 / 馬連 7-8 ¥1,100 / 馬連 3-7 ¥1,000 / 馬連 7-9 ¥900 / 複勝 7 ¥2,000。未投資 ¥0。首位優勢なので、単勝5,000円・馬連3,000円・◎複勝2,000円。 p1=0.399、上位差=0.212、エントロピー=0.750。 |
| 12-19 15:20 | NAR 32 / 1R | 発走前ロック | strong_logistic_c010_v2 / S1_equal_5types | ◎7 ワッザイカ 24.6% / ○8 クラーケン 24.2% / ▲3 テムアメリカン 21.8% / △9 エカヒリオ 7.8% / ★5 ダバイスピーディ 6.2% | 単勝 7 ¥2,000 / 複勝 7 ¥3,000 / 馬連 7-8 ¥700 / 馬連 3-7 ¥700 / 馬連 7-9 ¥600 / ワイド 7-8 ¥1,500 / ワイド 3-7 ¥1,500。未投資 ¥0。三連複を外し、単勝2,000円・複勝3,000円・馬連2,000円・ワイド3,000円。 |
| 12-19 15:20 | NAR 32 / 1R | 発走前ロック | strong_logistic_c010_v2 / S5_adaptive_allocator | ◎7 ワッザイカ 24.6% / ○8 クラーケン 24.2% / ▲3 テムアメリカン 21.8% / △9 エカヒリオ 7.8% / ★5 ダバイスピーディ 6.2% | ワイド 7-8 ¥2,600 / ワイド 3-7 ¥2,400 / ワイド 7-9 ¥1,000 / 馬連 7-8 ¥1,800 / 馬連 3-7 ¥1,600 / 馬連 7-9 ¥600。未投資 ¥0。上位が競るためワイド・馬連へ配分。 p1=0.246、上位差=0.004、エントロピー=0.857。 |
| 12-19 15:30 | JRA 09 / 11R | 未ロック | ― | ― | ― |
| 12-19 15:35 | NAR 31 / 2R | 発走前ロック | race_relative_calibrated_v4 / S1_equal_5types | ◎11 ナイトスナイパー 30.2% / ○3 ダノンアンドレ 20.5% / ▲5 ファイアプレイス 15.9% / △4 ソヴァージュ 6.4% / ★9 ナムラコハル 4.7% | 単勝 11 ¥2,000 / 複勝 11 ¥3,000 / 馬連 3-11 ¥700 / 馬連 5-11 ¥700 / 馬連 4-11 ¥600 / ワイド 3-11 ¥1,500 / ワイド 5-11 ¥1,500。未投資 ¥0。三連複を外し、単勝2,000円・複勝3,000円・馬連2,000円・ワイド3,000円。 |
| 12-19 15:35 | NAR 31 / 2R | 発走前ロック | race_relative_calibrated_v4 / S5_adaptive_allocator | ◎11 ナイトスナイパー 30.2% / ○3 ダノンアンドレ 20.5% / ▲5 ファイアプレイス 15.9% / △4 ソヴァージュ 6.4% / ★9 ナムラコハル 4.7% | ワイド 3-11 ¥2,700 / ワイド 5-11 ¥2,300 / ワイド 4-11 ¥1,000 / 馬連 3-11 ¥1,900 / 馬連 5-11 ¥1,500 / 馬連 4-11 ¥600。未投資 ¥0。上位が競るためワイド・馬連へ配分。 p1=0.302、上位差=0.097、エントロピー=0.844。 |
| 12-19 15:35 | NAR 31 / 2R | 発走前ロック | strong_logistic_c010_v2 / S1_equal_5types | ◎11 ナイトスナイパー 15.8% / ○8 ジョーヴェスタ 12.0% / ▲4 ソヴァージュ 11.2% / △3 ダノンアンドレ 9.2% / ★5 ファイアプレイス 9.2% | 単勝 11 ¥2,000 / 複勝 11 ¥3,000 / 馬連 8-11 ¥700 / 馬連 4-11 ¥700 / 馬連 3-11 ¥600 / ワイド 8-11 ¥1,500 / ワイド 4-11 ¥1,500。未投資 ¥0。三連複を外し、単勝2,000円・複勝3,000円・馬連2,000円・ワイド3,000円。 |
| 12-19 15:35 | NAR 31 / 2R | 発走前ロック | strong_logistic_c010_v2 / S5_adaptive_allocator | ◎11 ナイトスナイパー 15.8% / ○8 ジョーヴェスタ 12.0% / ▲4 ソヴァージュ 11.2% / △3 ダノンアンドレ 9.2% / ★5 ファイアプレイス 9.2% | 複勝 11 ¥6,000 / ワイド 8-11 ¥1,600 / ワイド 4-11 ¥1,400 / 単勝 11 ¥1,000。未投資 ¥0。一様・横並びなので、複勝6,000円・ワイド3,000円・単勝1,000円を仮想配分。 p1=0.158、上位差=0.038、エントロピー=0.981。 |
| 12-19 15:45 | JRA 06 / 11R | 未ロック | ― | ― | ― |
| 12-19 15:55 | NAR 32 / 2R | 未ロック | ― | ― | ― |
| 12-19 16:01 | JRA 07 / 12R | 未ロック | ― | ― | ― |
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
| 12-20 10:35 | NAR 11 / 1R | 未ロック | ― | ― | ― |
| 12-20 10:40 | JRA 07 / 3R | 未ロック | ― | ― | ― |
| 12-20 10:50 | JRA 06 / 3R | 未ロック | ― | ― | ― |
| 12-20 11:00 | JRA 09 / 3R | 未ロック | ― | ― | ― |
| 12-20 11:10 | JRA 07 / 4R | 未ロック | ― | ― | ― |
| 12-20 11:10 | NAR 11 / 2R | 未ロック | ― | ― | ― |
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
| 12-20 15:00 | JRA 09 / 10R | 未ロック | ― | ― | ― |
| 12-20 15:10 | JRA 07 / 11R | 未ロック | ― | ― | ― |
| 12-20 15:15 | NAR 32 / 1R | 未ロック | ― | ― | ― |
| 12-20 15:20 | JRA 06 / 11R | 未ロック | ― | ― | ― |
| 12-20 15:25 | NAR 11 / 9R | 未ロック | ― | ― | ― |
| 12-20 15:30 | NAR 31 / 1R | 未ロック | ― | ― | ― |
| 12-20 15:40 | JRA 09 / 11R | 未ロック | ― | ― | ― |
| 12-20 15:50 | NAR 32 / 2R | 未ロック | ― | ― | ― |
| 12-20 15:55 | NAR 11 / 10R | 未ロック | ― | ― | ― |
| 12-20 16:00 | JRA 07 / 12R | 未ロック | ― | ― | ― |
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
| 12-21 14:50 | NAR 18 / 6R | 未ロック | ― | ― | ― |
| 12-21 15:00 | NAR 24 / 2R | 未ロック | ― | ― | ― |
| 12-21 15:10 | NAR 11 / 9R | 未ロック | ― | ― | ― |
| 12-21 15:25 | NAR 18 / 7R | 未ロック | ― | ― | ― |
| 12-21 15:35 | NAR 24 / 3R | 未ロック | ― | ― | ― |
| 12-21 15:45 | NAR 11 / 10R | 未ロック | ― | ― | ― |
| 12-21 16:00 | NAR 18 / 8R | 未ロック | ― | ― | ― |
| 12-21 16:10 | NAR 24 / 4R | 未ロック | ― | ― | ― |
| 12-21 16:20 | NAR 11 / 11R | 未ロック | ― | ― | ― |
| 12-21 16:35 | NAR 18 / 9R | 未ロック | ― | ― | ― |
| 12-21 16:45 | NAR 24 / 5R | 未ロック | ― | ― | ― |
| 12-21 16:55 | NAR 11 / 12R | 未ロック | ― | ― | ― |
| 12-21 17:10 | NAR 18 / 10R | 未ロック | ― | ― | ― |
| 12-21 17:20 | NAR 24 / 6R | 未ロック | ― | ― | ― |
| 12-21 17:45 | NAR 18 / 11R | 未ロック | ― | ― | ― |
| 12-21 17:55 | NAR 24 / 7R | 未ロック | ― | ― | ― |
| 12-21 18:20 | NAR 18 / 12R | 未ロック | ― | ― | ― |
| 12-21 18:30 | NAR 24 / 8R | 未ロック | ― | ― | ― |
| 12-21 19:00 | NAR 24 / 9R | 未ロック | ― | ― | ― |
| 12-21 19:30 | NAR 24 / 10R | 未ロック | ― | ― | ― |
| 12-21 20:05 | NAR 24 / 11R | 未ロック | ― | ― | ― |
| 12-21 20:40 | NAR 24 / 12R | 未ロック | ― | ― | ― |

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
| NAR | baseline | S1_equal_5types | 121 | 0.0% | 65.3% | 34.7% | 1210000 | 600 | 996250 | -213150 | -17.6%（版混在・区間なし） | 323120 | 117.39 | -0.150 |
| NAR | baseline | S2_core_low_variance | 121 | 0.0% | 65.3% | 29.8% | 1210000 | 0 | 928100 | -281900 | -23.3%（版混在・区間なし） | 327150 | 74.84 | -0.311 |
| NAR | baseline | S3_quinella_wide_focus | 121 | 0.0% | 59.5% | 28.1% | 1210000 | 3000 | 1098130 | -108870 | -9.0%（版混在・区間なし） | 341980 | 209.47 | -0.043 |
| NAR | baseline | S4_trio_leverage | 121 | 0.0% | 65.3% | 30.6% | 1210000 | 0 | 951800 | -258200 | -21.3%（版混在・区間なし） | 344300 | 93.00 | -0.229 |
| NAR | baseline | S5_adaptive_allocator | 121 | 0.0% | 57.9% | 32.2% | 1210000 | 600 | 1017400 | -192000 | -15.9%（版混在・区間なし） | 413590 | 206.14 | -0.077 |
| NAR | shadow | S1_equal_5types | 490 | 0.0% | 58.5% | 35.5% | 4900000 | 115600 | 3435820 | -1348580 | -28.2%（版混在・区間なし） | 1617120 | 139.54 | -0.202 |
| NAR | shadow | S2_core_low_variance | 490 | 0.0% | 58.5% | 30.1% | 4900000 | 113000 | 3587450 | -1199550 | -25.1%（版混在・区間なし） | 1366000 | 107.70 | -0.232 |
| NAR | shadow | S3_quinella_wide_focus | 490 | 0.0% | 48.6% | 28.2% | 4900000 | 122400 | 3524760 | -1252840 | -26.2%（版混在・区間なし） | 1834600 | 237.57 | -0.110 |
| NAR | shadow | S4_trio_leverage | 490 | 0.0% | 58.5% | 29.9% | 4900000 | 112000 | 3732940 | -1055060 | -22.0%（版混在・区間なし） | 1411100 | 142.75 | -0.154 |
| NAR | shadow | S5_adaptive_allocator | 490 | 0.0% | 49.7% | 25.1% | 4900000 | 119800 | 3375820 | -1404380 | -29.4%（版混在・区間なし） | 1638990 | 142.57 | -0.201 |
| TOTAL | baseline | S1_equal_5types | 121 | 0.0% | 65.3% | 34.7% | 1210000 | 600 | 996250 | -213150 | -17.6%（版混在・区間なし） | 323120 | 117.39 | -0.150 |
| TOTAL | baseline | S2_core_low_variance | 121 | 0.0% | 65.3% | 29.8% | 1210000 | 0 | 928100 | -281900 | -23.3%（版混在・区間なし） | 327150 | 74.84 | -0.311 |
| TOTAL | baseline | S3_quinella_wide_focus | 121 | 0.0% | 59.5% | 28.1% | 1210000 | 3000 | 1098130 | -108870 | -9.0%（版混在・区間なし） | 341980 | 209.47 | -0.043 |
| TOTAL | baseline | S4_trio_leverage | 121 | 0.0% | 65.3% | 30.6% | 1210000 | 0 | 951800 | -258200 | -21.3%（版混在・区間なし） | 344300 | 93.00 | -0.229 |
| TOTAL | baseline | S5_adaptive_allocator | 121 | 0.0% | 57.9% | 32.2% | 1210000 | 600 | 1017400 | -192000 | -15.9%（版混在・区間なし） | 413590 | 206.14 | -0.077 |
| TOTAL | shadow | S1_equal_5types | 526 | 0.0% | 57.3% | 33.8% | 5260000 | 115600 | 3759550 | -1384850 | -26.9%（版混在・区間なし） | 1674220 | 144.01 | -0.187 |
| TOTAL | shadow | S2_core_low_variance | 526 | 0.0% | 57.3% | 28.5% | 5260000 | 113000 | 3931250 | -1215750 | -23.6%（版混在・区間なし） | 1366000 | 110.99 | -0.212 |
| TOTAL | shadow | S3_quinella_wide_focus | 526 | 0.0% | 47.6% | 26.6% | 5260000 | 122400 | 4039420 | -1098180 | -21.4%（版混在・区間なし） | 1844360 | 253.97 | -0.084 |
| TOTAL | shadow | S4_trio_leverage | 526 | 0.0% | 55.5% | 28.3% | 5260000 | 112000 | 3789140 | -1358860 | -26.4%（版混在・区間なし） | 1515260 | 138.93 | -0.190 |
| TOTAL | shadow | S5_adaptive_allocator | 526 | 0.0% | 48.5% | 23.7% | 5260000 | 119800 | 3772560 | -1367640 | -26.6%（版混在・区間なし） | 1659060 | 155.30 | -0.167 |
| JRA | shadow | S6_equalized_win | 23 | 0.0% | 52.2% | 17.4% | 230000 | 0 | 238650 | 8650 | 3.8%（標本不足） | 70240 | 176.74 | 0.021 |
| NAR | baseline | S6_equalized_win | 109 | 0.0% | 85.3% | 64.2% | 1090000 | 0 | 802610 | -287390 | -26.4%（標本不足） | 291670 | 48.91 | -0.539 |
| NAR | shadow | S6_equalized_win | 425 | 0.0% | 79.0% | 54.5% | 4250000 | 55800 | 3244970 | -949230 | -22.6%（版混在・区間なし） | 1034440 | 79.48 | -0.286 |
| TOTAL | baseline | S6_equalized_win | 109 | 0.0% | 85.3% | 64.2% | 1090000 | 0 | 802610 | -287390 | -26.4%（標本不足） | 291670 | 48.91 | -0.539 |
| TOTAL | shadow | S6_equalized_win | 448 | 0.0% | 77.7% | 52.6% | 4480000 | 55800 | 3483620 | -940580 | -21.3%（版混在・区間なし） | 1034440 | 87.05 | -0.245 |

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
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v2 | S2_core_low_variance | 121 | 0.0% | 65.3% | 29.8% | 1210000 | 0 | 928100 | -281900 | -23.3%（標本不足） | 327150 | 74.84 | -0.311 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v2 | S3_quinella_wide_focus | 121 | 0.0% | 59.5% | 28.1% | 1210000 | 3000 | 1098130 | -108870 | -9.0%（標本不足） | 341980 | 209.47 | -0.043 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v2 | S4_trio_leverage | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v2 | S5_adaptive_allocator | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v3 | S1_equal_5types | 121 | 0.0% | 65.3% | 34.7% | 1210000 | 600 | 996250 | -213150 | -17.6%（標本不足） | 323120 | 117.39 | -0.150 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v3 | S2_core_low_variance | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v3 | S3_quinella_wide_focus | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v3 | S4_trio_leverage | 121 | 0.0% | 65.3% | 30.6% | 1210000 | 0 | 951800 | -258200 | -21.3%（標本不足） | 344300 | 93.00 | -0.229 |
| NAR | baseline | race_relative_calibrated_v4 | full_budget_v3 | S5_adaptive_allocator | 121 | 0.0% | 57.9% | 32.2% | 1210000 | 600 | 1017400 | -192000 | -15.9%（標本不足） | 413590 | 206.14 | -0.077 |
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
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v2 | S2_core_low_variance | 121 | 0.0% | 53.7% | 31.4% | 1210000 | 1500 | 927350 | -281150 | -23.3%（標本不足） | 390800 | 143.37 | -0.160 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v2 | S3_quinella_wide_focus | 121 | 0.0% | 41.3% | 29.8% | 1210000 | 6200 | 1122280 | -81520 | -6.8%（標本不足） | 590450 | 433.56 | -0.014 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v2 | S4_trio_leverage | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v2 | S5_adaptive_allocator | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v3 | S1_equal_5types | 121 | 0.0% | 53.7% | 37.2% | 1210000 | 2800 | 969280 | -237920 | -19.7%（標本不足） | 488800 | 230.71 | -0.084 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v3 | S2_core_low_variance | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v3 | S3_quinella_wide_focus | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v3 | S4_trio_leverage | 121 | 0.0% | 53.7% | 33.1% | 1210000 | 1000 | 972100 | -236900 | -19.6%（標本不足） | 393300 | 174.42 | -0.110 |
| NAR | shadow | strong_logistic_c010_v2 | full_budget_v3 | S5_adaptive_allocator | 121 | 0.0% | 46.3% | 26.4% | 1210000 | 4900 | 1027500 | -177600 | -14.7%（標本不足） | 377560 | 219.14 | -0.054 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v2 | S1_equal_5types | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v2 | S2_core_low_variance | 121 | 0.0% | 65.3% | 29.8% | 1210000 | 0 | 928100 | -281900 | -23.3%（標本不足） | 327150 | 74.84 | -0.311 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v2 | S3_quinella_wide_focus | 121 | 0.0% | 59.5% | 28.1% | 1210000 | 3000 | 1098130 | -108870 | -9.0%（標本不足） | 341980 | 209.47 | -0.043 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v2 | S4_trio_leverage | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v2 | S5_adaptive_allocator | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v3 | S1_equal_5types | 121 | 0.0% | 65.3% | 34.7% | 1210000 | 600 | 996250 | -213150 | -17.6%（標本不足） | 323120 | 117.39 | -0.150 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v3 | S2_core_low_variance | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v3 | S3_quinella_wide_focus | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v3 | S4_trio_leverage | 121 | 0.0% | 65.3% | 30.6% | 1210000 | 0 | 951800 | -258200 | -21.3%（標本不足） | 344300 | 93.00 | -0.229 |
| TOTAL | baseline | race_relative_calibrated_v4 | full_budget_v3 | S5_adaptive_allocator | 121 | 0.0% | 57.9% | 32.2% | 1210000 | 600 | 1017400 | -192000 | -15.9%（標本不足） | 413590 | 206.14 | -0.077 |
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
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v2 | S2_core_low_variance | 121 | 0.0% | 53.7% | 31.4% | 1210000 | 1500 | 927350 | -281150 | -23.3%（標本不足） | 390800 | 143.37 | -0.160 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v2 | S3_quinella_wide_focus | 121 | 0.0% | 41.3% | 29.8% | 1210000 | 6200 | 1122280 | -81520 | -6.8%（標本不足） | 590450 | 433.56 | -0.014 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v2 | S4_trio_leverage | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v2 | S5_adaptive_allocator | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v3 | S1_equal_5types | 121 | 0.0% | 53.7% | 37.2% | 1210000 | 2800 | 969280 | -237920 | -19.7%（標本不足） | 488800 | 230.71 | -0.084 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v3 | S2_core_low_variance | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v3 | S3_quinella_wide_focus | 0 | 未計測 | 未計測 | 未計測 | 0 | 0 | 0 | 0 | 未計測（標本不足） | 0 | 未計測 | 未計測 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v3 | S4_trio_leverage | 121 | 0.0% | 53.7% | 33.1% | 1210000 | 1000 | 972100 | -236900 | -19.6%（標本不足） | 393300 | 174.42 | -0.110 |
| TOTAL | shadow | strong_logistic_c010_v2 | full_budget_v3 | S5_adaptive_allocator | 121 | 0.0% | 46.3% | 26.4% | 1210000 | 4900 | 1027500 | -177600 | -14.7%（標本不足） | 377560 | 219.14 | -0.054 |
| JRA | shadow | race_relative_calibrated_v4 | win_odds_equalized_v1 | S6_equalized_win | 23 | 0.0% | 52.2% | 17.4% | 230000 | 0 | 238650 | 8650 | 3.8%（標本不足） | 70240 | 176.74 | 0.021 |
| NAR | baseline | race_relative_calibrated_v4 | win_odds_equalized_v1 | S6_equalized_win | 109 | 0.0% | 85.3% | 64.2% | 1090000 | 0 | 802610 | -287390 | -26.4%（標本不足） | 291670 | 48.91 | -0.539 |
| NAR | shadow | race_relative_calibrated_v4 | win_odds_equalized_v1 | S6_equalized_win | 316 | 0.0% | 82.3% | 59.5% | 3160000 | 55200 | 2478050 | -626750 | -20.2%（-29.4%〜-9.6%） | 722020 | 84.72 | -0.240 |
| NAR | shadow | strong_logistic_c010_v2 | win_odds_equalized_v1 | S6_equalized_win | 109 | 0.0% | 69.7% | 40.4% | 1090000 | 600 | 766920 | -322480 | -29.6%（標本不足） | 337760 | 61.96 | -0.477 |
| TOTAL | baseline | race_relative_calibrated_v4 | win_odds_equalized_v1 | S6_equalized_win | 109 | 0.0% | 85.3% | 64.2% | 1090000 | 0 | 802610 | -287390 | -26.4%（標本不足） | 291670 | 48.91 | -0.539 |
| TOTAL | shadow | race_relative_calibrated_v4 | win_odds_equalized_v1 | S6_equalized_win | 339 | 0.0% | 80.2% | 56.6% | 3390000 | 55200 | 2716700 | -618100 | -18.5%（-28.0%〜-8.0%） | 722020 | 93.72 | -0.199 |
| TOTAL | shadow | strong_logistic_c010_v2 | win_odds_equalized_v1 | S6_equalized_win | 109 | 0.0% | 69.7% | 40.4% | 1090000 | 600 | 766920 | -322480 | -29.6%（標本不足） | 337760 | 61.96 | -0.477 |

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
| NAR | baseline | race_relative_calibrated_v4 | 複勝 | 121 | 77 | 63.6% | 12100 | 0 | 9280 | -2820 | -23.3% | 2850 |
| NAR | baseline | race_relative_calibrated_v4 | 馬連 | 121 | 47 | 38.8% | 36300 | 100 | 38000 | 1800 | 5.0% | 8770 |
| NAR | baseline | race_relative_calibrated_v4 | 三連複 | 121 | 34 | 28.1% | 36300 | 200 | 23190 | -12910 | -35.8% | 19020 |
| NAR | baseline | race_relative_calibrated_v4 | ワイド | 121 | 64 | 52.9% | 24200 | 0 | 19220 | -4980 | -20.6% | 7310 |
| NAR | baseline | race_relative_calibrated_v4 | 単勝 | 121 | 39 | 32.2% | 12100 | 0 | 8790 | -3310 | -27.4% | 4550 |
| NAR | shadow | race_relative_calibrated_v4 | 複勝 | 369 | 213 | 59.5% | 36900 | 1100 | 29180 | -6620 | -18.5% | 7560 |
| NAR | shadow | race_relative_calibrated_v4 | 馬連 | 369 | 101 | 28.2% | 110700 | 3500 | 59990 | -47210 | -44.0% | 50860 |
| NAR | shadow | race_relative_calibrated_v4 | 三連複 | 369 | 65 | 18.2% | 110700 | 3800 | 61390 | -45510 | -42.6% | 45510 |
| NAR | shadow | race_relative_calibrated_v4 | ワイド | 369 | 146 | 40.8% | 73800 | 2300 | 52300 | -19200 | -26.9% | 22510 |
| NAR | shadow | race_relative_calibrated_v4 | 単勝 | 369 | 108 | 30.2% | 36900 | 1100 | 20830 | -14970 | -41.8% | 15140 |
| NAR | shadow | strong_logistic_c010_v2 | 複勝 | 121 | 63 | 52.1% | 12100 | 0 | 11220 | -880 | -7.3% | 2860 |
| NAR | shadow | strong_logistic_c010_v2 | 馬連 | 121 | 22 | 18.2% | 36300 | 200 | 38400 | 2300 | 6.4% | 23080 |
| NAR | shadow | strong_logistic_c010_v2 | 三連複 | 121 | 15 | 12.4% | 36300 | 300 | 27090 | -8910 | -24.8% | 17910 |
| NAR | shadow | strong_logistic_c010_v2 | ワイド | 121 | 39 | 32.2% | 24200 | 100 | 18690 | -5410 | -22.4% | 7830 |
| NAR | shadow | strong_logistic_c010_v2 | 単勝 | 121 | 20 | 16.5% | 12100 | 0 | 4300 | -7800 | -64.5% | 7820 |
| TOTAL | baseline | race_relative_calibrated_v4 | 複勝 | 121 | 77 | 63.6% | 12100 | 0 | 9280 | -2820 | -23.3% | 2850 |
| TOTAL | baseline | race_relative_calibrated_v4 | 馬連 | 121 | 47 | 38.8% | 36300 | 100 | 38000 | 1800 | 5.0% | 8770 |
| TOTAL | baseline | race_relative_calibrated_v4 | 三連複 | 121 | 34 | 28.1% | 36300 | 200 | 23190 | -12910 | -35.8% | 19020 |
| TOTAL | baseline | race_relative_calibrated_v4 | ワイド | 121 | 64 | 52.9% | 24200 | 0 | 19220 | -4980 | -20.6% | 7310 |
| TOTAL | baseline | race_relative_calibrated_v4 | 単勝 | 121 | 39 | 32.2% | 12100 | 0 | 8790 | -3310 | -27.4% | 4550 |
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
| TOTAL | shadow | strong_logistic_c010_v2 | 複勝 | 121 | 63 | 52.1% | 12100 | 0 | 11220 | -880 | -7.3% | 2860 |
| TOTAL | shadow | strong_logistic_c010_v2 | 馬連 | 121 | 22 | 18.2% | 36300 | 200 | 38400 | 2300 | 6.4% | 23080 |
| TOTAL | shadow | strong_logistic_c010_v2 | 三連複 | 121 | 15 | 12.4% | 36300 | 300 | 27090 | -8910 | -24.8% | 17910 |
| TOTAL | shadow | strong_logistic_c010_v2 | ワイド | 121 | 39 | 32.2% | 24200 | 100 | 18690 | -5410 | -22.4% | 7830 |
| TOTAL | shadow | strong_logistic_c010_v2 | 単勝 | 121 | 20 | 16.5% | 12100 | 0 | 4300 | -7800 | -64.5% | 7820 |

## 直近の精算（20レースまで）

| 発走 | レース | モデル | 戦略 | 印 | 確定上位 | 的中券種 | 投資 | 返還 | 払戻 | 純損益 |
|---|---|---|---|---|---|---|---|---|---|---|
| 12-18 20:50 | NAR nar-20261218-21-12 | race_relative_calibrated_v4 | S1_equal_5types | ◎8 フルミネビアンコ 49.5% / ○7 リコータロス 18.0% / ▲2 スノーエルヴァ 7.1% / △4 マイネルイージス 7.0% / ★6 ノベンバーステップ 6.8% | 1着:8番／2着:7番／3着:4番 | 単勝／複勝／馬連／ワイド | 10000 | 0 | 9480 | -520 |
| 12-18 20:50 | NAR nar-20261218-21-12 | race_relative_calibrated_v4 | S2_core_low_variance | ◎8 フルミネビアンコ 49.5% / ○7 リコータロス 18.0% / ▲2 スノーエルヴァ 7.1% / △4 マイネルイージス 7.0% / ★6 ノベンバーステップ 6.8% | 1着:8番／2着:7番／3着:4番 | 複勝／単勝／ワイド | 10000 | 0 | 9800 | -200 |
| 12-18 20:50 | NAR nar-20261218-21-12 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎8 フルミネビアンコ 49.5% / ○7 リコータロス 18.0% / ▲2 スノーエルヴァ 7.1% / △4 マイネルイージス 7.0% / ★6 ノベンバーステップ 6.8% | 1着:8番／2着:7番／3着:4番 | 馬連／ワイド | 10000 | 0 | 13700 | 3700 |
| 12-18 20:50 | NAR nar-20261218-21-12 | race_relative_calibrated_v4 | S4_trio_leverage | ◎8 フルミネビアンコ 49.5% / ○7 リコータロス 18.0% / ▲2 スノーエルヴァ 7.1% / △4 マイネルイージス 7.0% / ★6 ノベンバーステップ 6.8% | 1着:8番／2着:7番／3着:4番 | 単勝／複勝／ワイド | 10000 | 0 | 11200 | 1200 |
| 12-18 20:50 | NAR nar-20261218-21-12 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎8 フルミネビアンコ 49.5% / ○7 リコータロス 18.0% / ▲2 スノーエルヴァ 7.1% / △4 マイネルイージス 7.0% / ★6 ノベンバーステップ 6.8% | 1着:8番／2着:7番／3着:4番 | 単勝／馬連／複勝 | 10000 | 0 | 12080 | 2080 |
| 12-18 20:50 | NAR nar-20261218-21-12 | race_relative_calibrated_v4 | S6_equalized_win | ◎8 フルミネビアンコ 49.5% / ○7 リコータロス 18.0% / ▲2 スノーエルヴァ 7.1% / △4 マイネルイージス 7.0% / ★6 ノベンバーステップ 6.8% | 1着:8番／2着:7番／3着:4番 | 単勝 | 10000 | 0 | 7200 | -2800 |
| 12-18 20:50 | NAR nar-20261218-21-12 | strong_logistic_c010_v2 | S1_equal_5types | ◎8 フルミネビアンコ 17.7% / ○7 リコータロス 13.8% / ▲6 ノベンバーステップ 12.4% / △2 スノーエルヴァ 12.0% / ★4 マイネルイージス 11.7% | 1着:8番／2着:7番／3着:4番 | 単勝／複勝／馬連／ワイド | 10000 | 0 | 9480 | -520 |
| 12-18 20:50 | NAR nar-20261218-21-12 | strong_logistic_c010_v2 | S2_core_low_variance | ◎8 フルミネビアンコ 17.7% / ○7 リコータロス 13.8% / ▲6 ノベンバーステップ 12.4% / △2 スノーエルヴァ 12.0% / ★4 マイネルイージス 11.7% | 1着:8番／2着:7番／3着:4番 | 複勝／単勝／ワイド | 10000 | 0 | 9800 | -200 |
| 12-18 20:50 | NAR nar-20261218-21-12 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎8 フルミネビアンコ 17.7% / ○7 リコータロス 13.8% / ▲6 ノベンバーステップ 12.4% / △2 スノーエルヴァ 12.0% / ★4 マイネルイージス 11.7% | 1着:8番／2着:7番／3着:4番 | 馬連／ワイド | 10000 | 0 | 7120 | -2880 |
| 12-18 20:50 | NAR nar-20261218-21-12 | strong_logistic_c010_v2 | S4_trio_leverage | ◎8 フルミネビアンコ 17.7% / ○7 リコータロス 13.8% / ▲6 ノベンバーステップ 12.4% / △2 スノーエルヴァ 12.0% / ★4 マイネルイージス 11.7% | 1着:8番／2着:7番／3着:4番 | 単勝／複勝／ワイド | 10000 | 0 | 11200 | 1200 |
| 12-18 20:50 | NAR nar-20261218-21-12 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎8 フルミネビアンコ 17.7% / ○7 リコータロス 13.8% / ▲6 ノベンバーステップ 12.4% / △2 スノーエルヴァ 12.0% / ★4 マイネルイージス 11.7% | 1着:8番／2着:7番／3着:4番 | 複勝／ワイド／単勝 | 10000 | 0 | 9760 | -240 |
| 12-18 20:50 | NAR nar-20261218-21-12 | strong_logistic_c010_v2 | S6_equalized_win | ◎8 フルミネビアンコ 17.7% / ○7 リコータロス 13.8% / ▲6 ノベンバーステップ 12.4% / △2 スノーエルヴァ 12.0% / ★4 マイネルイージス 11.7% | 1着:8番／2着:7番／3着:4番 | 単勝 | 10000 | 0 | 7200 | -2800 |
| 12-18 20:10 | NAR nar-20261218-21-11 | race_relative_calibrated_v4 | S1_equal_5types | ◎2 ホッコーソムニウム 25.3% / ○7 ピーターライズ 22.7% / ▲9 ドウザンワン 7.8% / △4 ミスマルゴー 7.8% / ★8 フェスタリア 6.2% | 1着:5番／2着:7番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 20:10 | NAR nar-20261218-21-11 | race_relative_calibrated_v4 | S2_core_low_variance | ◎2 ホッコーソムニウム 25.3% / ○7 ピーターライズ 22.7% / ▲9 ドウザンワン 7.8% / △4 ミスマルゴー 7.8% / ★8 フェスタリア 6.2% | 1着:5番／2着:7番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 20:10 | NAR nar-20261218-21-11 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎2 ホッコーソムニウム 25.3% / ○7 ピーターライズ 22.7% / ▲9 ドウザンワン 7.8% / △4 ミスマルゴー 7.8% / ★8 フェスタリア 6.2% | 1着:5番／2着:7番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 20:10 | NAR nar-20261218-21-11 | race_relative_calibrated_v4 | S4_trio_leverage | ◎2 ホッコーソムニウム 25.3% / ○7 ピーターライズ 22.7% / ▲9 ドウザンワン 7.8% / △4 ミスマルゴー 7.8% / ★8 フェスタリア 6.2% | 1着:5番／2着:7番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 20:10 | NAR nar-20261218-21-11 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎2 ホッコーソムニウム 25.3% / ○7 ピーターライズ 22.7% / ▲9 ドウザンワン 7.8% / △4 ミスマルゴー 7.8% / ★8 フェスタリア 6.2% | 1着:5番／2着:7番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 20:10 | NAR nar-20261218-21-11 | race_relative_calibrated_v4 | S6_equalized_win | ◎2 ホッコーソムニウム 25.3% / ○7 ピーターライズ 22.7% / ▲9 ドウザンワン 7.8% / △4 ミスマルゴー 7.8% / ★8 フェスタリア 6.2% | 1着:5番／2着:7番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 20:10 | NAR nar-20261218-21-11 | strong_logistic_c010_v2 | S1_equal_5types | ◎8 フェスタリア 10.7% / ○5 ヤギリアイビス 9.2% / ▲4 ミスマルゴー 8.1% / △6 メンタイマヨ 7.7% / ★13 レグノ 7.5% | 1着:5番／2着:7番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 20:10 | NAR nar-20261218-21-11 | strong_logistic_c010_v2 | S2_core_low_variance | ◎8 フェスタリア 10.7% / ○5 ヤギリアイビス 9.2% / ▲4 ミスマルゴー 8.1% / △6 メンタイマヨ 7.7% / ★13 レグノ 7.5% | 1着:5番／2着:7番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 20:10 | NAR nar-20261218-21-11 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎8 フェスタリア 10.7% / ○5 ヤギリアイビス 9.2% / ▲4 ミスマルゴー 8.1% / △6 メンタイマヨ 7.7% / ★13 レグノ 7.5% | 1着:5番／2着:7番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 20:10 | NAR nar-20261218-21-11 | strong_logistic_c010_v2 | S4_trio_leverage | ◎8 フェスタリア 10.7% / ○5 ヤギリアイビス 9.2% / ▲4 ミスマルゴー 8.1% / △6 メンタイマヨ 7.7% / ★13 レグノ 7.5% | 1着:5番／2着:7番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 20:10 | NAR nar-20261218-21-11 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎8 フェスタリア 10.7% / ○5 ヤギリアイビス 9.2% / ▲4 ミスマルゴー 8.1% / △6 メンタイマヨ 7.7% / ★13 レグノ 7.5% | 1着:5番／2着:7番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 20:10 | NAR nar-20261218-21-11 | strong_logistic_c010_v2 | S6_equalized_win | ◎8 フェスタリア 10.7% / ○5 ヤギリアイビス 9.2% / ▲4 ミスマルゴー 8.1% / △6 メンタイマヨ 7.7% / ★13 レグノ 7.5% | 1着:5番／2着:7番／3着:12番 | 単勝 | 10000 | 0 | 13750 | 3750 |
| 12-18 19:30 | NAR nar-20261218-21-10 | race_relative_calibrated_v4 | S1_equal_5types | ◎5 ポッドデューク 43.0% / ○9 ディセプティコン 32.0% / ▲10 ムーランアルザン 4.7% / △8 ロッカバイベイビー 4.5% / ★1 タイセイフランク 4.0% | 1着:8番／2着:9番／3着:5番 | 複勝／ワイド | 10000 | 0 | 5850 | -4150 |
| 12-18 19:30 | NAR nar-20261218-21-10 | race_relative_calibrated_v4 | S2_core_low_variance | ◎5 ポッドデューク 43.0% / ○9 ディセプティコン 32.0% / ▲10 ムーランアルザン 4.7% / △8 ロッカバイベイビー 4.5% / ★1 タイセイフランク 4.0% | 1着:8番／2着:9番／3着:5番 | 複勝／ワイド | 10000 | 0 | 8050 | -1950 |
| 12-18 19:30 | NAR nar-20261218-21-10 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎5 ポッドデューク 43.0% / ○9 ディセプティコン 32.0% / ▲10 ムーランアルザン 4.7% / △8 ロッカバイベイビー 4.5% / ★1 タイセイフランク 4.0% | 1着:8番／2着:9番／3着:5番 | ワイド | 10000 | 0 | 11300 | 1300 |
| 12-18 19:30 | NAR nar-20261218-21-10 | race_relative_calibrated_v4 | S4_trio_leverage | ◎5 ポッドデューク 43.0% / ○9 ディセプティコン 32.0% / ▲10 ムーランアルザン 4.7% / △8 ロッカバイベイビー 4.5% / ★1 タイセイフランク 4.0% | 1着:8番／2着:9番／3着:5番 | 複勝／ワイド | 10000 | 0 | 9500 | -500 |
| 12-18 19:30 | NAR nar-20261218-21-10 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎5 ポッドデューク 43.0% / ○9 ディセプティコン 32.0% / ▲10 ムーランアルザン 4.7% / △8 ロッカバイベイビー 4.5% / ★1 タイセイフランク 4.0% | 1着:8番／2着:9番／3着:5番 | ワイド | 10000 | 0 | 11300 | 1300 |
| 12-18 19:30 | NAR nar-20261218-21-10 | race_relative_calibrated_v4 | S6_equalized_win | ◎5 ポッドデューク 43.0% / ○9 ディセプティコン 32.0% / ▲10 ムーランアルザン 4.7% / △8 ロッカバイベイビー 4.5% / ★1 タイセイフランク 4.0% | 1着:8番／2着:9番／3着:5番 | 単勝 | 10000 | 0 | 11200 | 1200 |
| 12-18 19:30 | NAR nar-20261218-21-10 | strong_logistic_c010_v2 | S1_equal_5types | ◎5 ポッドデューク 23.1% / ○8 ロッカバイベイビー 14.5% / ▲9 ディセプティコン 12.2% / △1 タイセイフランク 11.5% / ★10 ムーランアルザン 9.4% | 1着:8番／2着:9番／3着:5番 | 複勝／ワイド | 10000 | 0 | 12600 | 2600 |
| 12-18 19:30 | NAR nar-20261218-21-10 | strong_logistic_c010_v2 | S2_core_low_variance | ◎5 ポッドデューク 23.1% / ○8 ロッカバイベイビー 14.5% / ▲9 ディセプティコン 12.2% / △1 タイセイフランク 11.5% / ★10 ムーランアルザン 9.4% | 1着:8番／2着:9番／3着:5番 | 複勝／ワイド | 10000 | 0 | 14800 | 4800 |
| 12-18 19:30 | NAR nar-20261218-21-10 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎5 ポッドデューク 23.1% / ○8 ロッカバイベイビー 14.5% / ▲9 ディセプティコン 12.2% / △1 タイセイフランク 11.5% / ★10 ムーランアルザン 9.4% | 1着:8番／2着:9番／3着:5番 | ワイド | 10000 | 0 | 13580 | 3580 |
| 12-18 19:30 | NAR nar-20261218-21-10 | strong_logistic_c010_v2 | S4_trio_leverage | ◎5 ポッドデューク 23.1% / ○8 ロッカバイベイビー 14.5% / ▲9 ディセプティコン 12.2% / △1 タイセイフランク 11.5% / ★10 ムーランアルザン 9.4% | 1着:8番／2着:9番／3着:5番 | 複勝／ワイド | 10000 | 0 | 19600 | 9600 |
| 12-18 19:30 | NAR nar-20261218-21-10 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎5 ポッドデューク 23.1% / ○8 ロッカバイベイビー 14.5% / ▲9 ディセプティコン 12.2% / △1 タイセイフランク 11.5% / ★10 ムーランアルザン 9.4% | 1着:8番／2着:9番／3着:5番 | ワイド | 10000 | 0 | 25640 | 15640 |
| 12-18 19:30 | NAR nar-20261218-21-10 | strong_logistic_c010_v2 | S6_equalized_win | ◎5 ポッドデューク 23.1% / ○8 ロッカバイベイビー 14.5% / ▲9 ディセプティコン 12.2% / △1 タイセイフランク 11.5% / ★10 ムーランアルザン 9.4% | 1着:8番／2着:9番／3着:5番 | 単勝 | 10000 | 0 | 11200 | 1200 |
| 12-18 18:55 | NAR nar-20261218-21-09 | race_relative_calibrated_v4 | S1_equal_5types | ◎10 トライアンドエラー 21.6% / ○5 ナリノボガート 15.5% / ▲8 ベアトゥース 14.6% / △9 ロジキセキ 10.4% / ★6 キタノホウセキ 6.6% | 1着:7番／2着:5番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 18:55 | NAR nar-20261218-21-09 | race_relative_calibrated_v4 | S2_core_low_variance | ◎10 トライアンドエラー 21.6% / ○5 ナリノボガート 15.5% / ▲8 ベアトゥース 14.6% / △9 ロジキセキ 10.4% / ★6 キタノホウセキ 6.6% | 1着:7番／2着:5番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 18:55 | NAR nar-20261218-21-09 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎10 トライアンドエラー 21.6% / ○5 ナリノボガート 15.5% / ▲8 ベアトゥース 14.6% / △9 ロジキセキ 10.4% / ★6 キタノホウセキ 6.6% | 1着:7番／2着:5番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 18:55 | NAR nar-20261218-21-09 | race_relative_calibrated_v4 | S4_trio_leverage | ◎10 トライアンドエラー 21.6% / ○5 ナリノボガート 15.5% / ▲8 ベアトゥース 14.6% / △9 ロジキセキ 10.4% / ★6 キタノホウセキ 6.6% | 1着:7番／2着:5番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 18:55 | NAR nar-20261218-21-09 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎10 トライアンドエラー 21.6% / ○5 ナリノボガート 15.5% / ▲8 ベアトゥース 14.6% / △9 ロジキセキ 10.4% / ★6 キタノホウセキ 6.6% | 1着:7番／2着:5番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 18:55 | NAR nar-20261218-21-09 | race_relative_calibrated_v4 | S6_equalized_win | ◎10 トライアンドエラー 21.6% / ○5 ナリノボガート 15.5% / ▲8 ベアトゥース 14.6% / △9 ロジキセキ 10.4% / ★6 キタノホウセキ 6.6% | 1着:7番／2着:5番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 18:55 | NAR nar-20261218-21-09 | strong_logistic_c010_v2 | S1_equal_5types | ◎4 イモルテル 12.9% / ○9 ロジキセキ 12.1% / ▲11 サムバローズ 10.2% / △10 トライアンドエラー 9.9% / ★7 ユウユウスプレマン 7.8% | 1着:7番／2着:5番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 18:55 | NAR nar-20261218-21-09 | strong_logistic_c010_v2 | S2_core_low_variance | ◎4 イモルテル 12.9% / ○9 ロジキセキ 12.1% / ▲11 サムバローズ 10.2% / △10 トライアンドエラー 9.9% / ★7 ユウユウスプレマン 7.8% | 1着:7番／2着:5番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 18:55 | NAR nar-20261218-21-09 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎4 イモルテル 12.9% / ○9 ロジキセキ 12.1% / ▲11 サムバローズ 10.2% / △10 トライアンドエラー 9.9% / ★7 ユウユウスプレマン 7.8% | 1着:7番／2着:5番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 18:55 | NAR nar-20261218-21-09 | strong_logistic_c010_v2 | S4_trio_leverage | ◎4 イモルテル 12.9% / ○9 ロジキセキ 12.1% / ▲11 サムバローズ 10.2% / △10 トライアンドエラー 9.9% / ★7 ユウユウスプレマン 7.8% | 1着:7番／2着:5番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 18:55 | NAR nar-20261218-21-09 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎4 イモルテル 12.9% / ○9 ロジキセキ 12.1% / ▲11 サムバローズ 10.2% / △10 トライアンドエラー 9.9% / ★7 ユウユウスプレマン 7.8% | 1着:7番／2着:5番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 18:55 | NAR nar-20261218-21-09 | strong_logistic_c010_v2 | S6_equalized_win | ◎4 イモルテル 12.9% / ○9 ロジキセキ 12.1% / ▲11 サムバローズ 10.2% / △10 トライアンドエラー 9.9% / ★7 ユウユウスプレマン 7.8% | 1着:7番／2着:5番／3着:8番 | 単勝 | 10000 | 0 | 16380 | 6380 |
| 12-18 18:20 | NAR nar-20261218-21-08 | race_relative_calibrated_v4 | S1_equal_5types | ◎5 モリインビクタス 28.2% / ○11 マイブリッジ 25.4% / ▲9 ニシノゲッパク 18.3% / △6 マロンフエルテ 9.5% / ★12 クロスダイヤ 4.0% | 1着:5番／2着:6番／3着:11番 | 単勝／複勝／馬連／ワイド | 10000 | 0 | 29980 | 19980 |
| 12-18 18:20 | NAR nar-20261218-21-08 | race_relative_calibrated_v4 | S2_core_low_variance | ◎5 モリインビクタス 28.2% / ○11 マイブリッジ 25.4% / ▲9 ニシノゲッパク 18.3% / △6 マロンフエルテ 9.5% / ★12 クロスダイヤ 4.0% | 1着:5番／2着:6番／3着:11番 | 複勝／単勝／ワイド | 10000 | 0 | 14500 | 4500 |
| 12-18 18:20 | NAR nar-20261218-21-08 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎5 モリインビクタス 28.2% / ○11 マイブリッジ 25.4% / ▲9 ニシノゲッパク 18.3% / △6 マロンフエルテ 9.5% / ★12 クロスダイヤ 4.0% | 1着:5番／2着:6番／3着:11番 | 馬連／ワイド | 10000 | 0 | 33400 | 23400 |
| 12-18 18:20 | NAR nar-20261218-21-08 | race_relative_calibrated_v4 | S4_trio_leverage | ◎5 モリインビクタス 28.2% / ○11 マイブリッジ 25.4% / ▲9 ニシノゲッパク 18.3% / △6 マロンフエルテ 9.5% / ★12 クロスダイヤ 4.0% | 1着:5番／2着:6番／3着:11番 | 単勝／複勝／ワイド | 10000 | 0 | 16000 | 6000 |
| 12-18 18:20 | NAR nar-20261218-21-08 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎5 モリインビクタス 28.2% / ○11 マイブリッジ 25.4% / ▲9 ニシノゲッパク 18.3% / △6 マロンフエルテ 9.5% / ★12 クロスダイヤ 4.0% | 1着:5番／2着:6番／3着:11番 | ワイド／馬連 | 10000 | 0 | 33400 | 23400 |
| 12-18 18:20 | NAR nar-20261218-21-08 | race_relative_calibrated_v4 | S6_equalized_win | ◎5 モリインビクタス 28.2% / ○11 マイブリッジ 25.4% / ▲9 ニシノゲッパク 18.3% / △6 マロンフエルテ 9.5% / ★12 クロスダイヤ 4.0% | 1着:5番／2着:6番／3着:11番 | 単勝 | 10000 | 0 | 4350 | -5650 |
| 12-18 18:20 | NAR nar-20261218-21-08 | strong_logistic_c010_v2 | S1_equal_5types | ◎11 マイブリッジ 14.4% / ○9 ニシノゲッパク 13.8% / ▲8 キッドストン 12.5% / △5 モリインビクタス 12.1% / ★10 ブライトメロディー 8.7% | 1着:5番／2着:6番／3着:11番 | 複勝 | 10000 | 0 | 3300 | -6700 |
| 12-18 18:20 | NAR nar-20261218-21-08 | strong_logistic_c010_v2 | S2_core_low_variance | ◎11 マイブリッジ 14.4% / ○9 ニシノゲッパク 13.8% / ▲8 キッドストン 12.5% / △5 モリインビクタス 12.1% / ★10 ブライトメロディー 8.7% | 1着:5番／2着:6番／3着:11番 | 複勝 | 10000 | 0 | 5500 | -4500 |
| 12-18 18:20 | NAR nar-20261218-21-08 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎11 マイブリッジ 14.4% / ○9 ニシノゲッパク 13.8% / ▲8 キッドストン 12.5% / △5 モリインビクタス 12.1% / ★10 ブライトメロディー 8.7% | 1着:5番／2着:6番／3着:11番 | ワイド | 10000 | 0 | 3420 | -6580 |
| 12-18 18:20 | NAR nar-20261218-21-08 | strong_logistic_c010_v2 | S4_trio_leverage | ◎11 マイブリッジ 14.4% / ○9 ニシノゲッパク 13.8% / ▲8 キッドストン 12.5% / △5 モリインビクタス 12.1% / ★10 ブライトメロディー 8.7% | 1着:5番／2着:6番／3着:11番 | 複勝 | 10000 | 0 | 4400 | -5600 |
| 12-18 18:20 | NAR nar-20261218-21-08 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎11 マイブリッジ 14.4% / ○9 ニシノゲッパク 13.8% / ▲8 キッドストン 12.5% / △5 モリインビクタス 12.1% / ★10 ブライトメロディー 8.7% | 1着:5番／2着:6番／3着:11番 | 複勝 | 10000 | 0 | 6600 | -3400 |
| 12-18 18:20 | NAR nar-20261218-21-08 | strong_logistic_c010_v2 | S6_equalized_win | ◎11 マイブリッジ 14.4% / ○9 ニシノゲッパク 13.8% / ▲8 キッドストン 12.5% / △5 モリインビクタス 12.1% / ★10 ブライトメロディー 8.7% | 1着:5番／2着:6番／3着:11番 | 単勝 | 10000 | 0 | 4060 | -5940 |
| 12-18 17:45 | NAR nar-20261218-21-07 | race_relative_calibrated_v4 | S1_equal_5types | ◎11 ヤマニントレモロ 42.3% / ○10 ルナティックブルー 17.4% / ▲12 マニーシーン 11.4% / △9 スマイルフェリス 7.5% / ★6 トラストテンホー 4.6% | 1着:11番／2着:4番／3着:12番 | 単勝／複勝／ワイド | 10000 | 0 | 13550 | 3550 |
| 12-18 17:45 | NAR nar-20261218-21-07 | race_relative_calibrated_v4 | S2_core_low_variance | ◎11 ヤマニントレモロ 42.3% / ○10 ルナティックブルー 17.4% / ▲12 マニーシーン 11.4% / △9 スマイルフェリス 7.5% / ★6 トラストテンホー 4.6% | 1着:11番／2着:4番／3着:12番 | 複勝／単勝／ワイド | 10000 | 0 | 16150 | 6150 |
| 12-18 17:45 | NAR nar-20261218-21-07 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎11 ヤマニントレモロ 42.3% / ○10 ルナティックブルー 17.4% / ▲12 マニーシーン 11.4% / △9 スマイルフェリス 7.5% / ★6 トラストテンホー 4.6% | 1着:11番／2着:4番／3着:12番 | ワイド | 10000 | 0 | 5400 | -4600 |
| 12-18 17:45 | NAR nar-20261218-21-07 | race_relative_calibrated_v4 | S4_trio_leverage | ◎11 ヤマニントレモロ 42.3% / ○10 ルナティックブルー 17.4% / ▲12 マニーシーン 11.4% / △9 スマイルフェリス 7.5% / ★6 トラストテンホー 4.6% | 1着:11番／2着:4番／3着:12番 | 単勝／複勝／ワイド | 10000 | 0 | 13500 | 3500 |
| 12-18 17:45 | NAR nar-20261218-21-07 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎11 ヤマニントレモロ 42.3% / ○10 ルナティックブルー 17.4% / ▲12 マニーシーン 11.4% / △9 スマイルフェリス 7.5% / ★6 トラストテンホー 4.6% | 1着:11番／2着:4番／3着:12番 | 単勝／複勝 | 10000 | 0 | 16600 | 6600 |
| 12-18 17:45 | NAR nar-20261218-21-07 | race_relative_calibrated_v4 | S6_equalized_win | ◎11 ヤマニントレモロ 42.3% / ○10 ルナティックブルー 17.4% / ▲12 マニーシーン 11.4% / △9 スマイルフェリス 7.5% / ★6 トラストテンホー 4.6% | 1着:11番／2着:4番／3着:12番 | 単勝 | 10000 | 0 | 9240 | -760 |
| 12-18 17:45 | NAR nar-20261218-21-07 | strong_logistic_c010_v2 | S1_equal_5types | ◎11 ヤマニントレモロ 13.6% / ○7 ミラクルガイ 11.7% / ▲6 トラストテンホー 11.6% / △9 スマイルフェリス 10.4% / ★12 マニーシーン 9.4% | 1着:11番／2着:4番／3着:12番 | 単勝／複勝 | 10000 | 0 | 9500 | -500 |
| 12-18 17:45 | NAR nar-20261218-21-07 | strong_logistic_c010_v2 | S2_core_low_variance | ◎11 ヤマニントレモロ 13.6% / ○7 ミラクルガイ 11.7% / ▲6 トラストテンホー 11.6% / △9 スマイルフェリス 10.4% / ★12 マニーシーン 9.4% | 1着:11番／2着:4番／3着:12番 | 複勝／単勝 | 10000 | 0 | 12100 | 2100 |
| 12-18 17:45 | NAR nar-20261218-21-07 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎11 ヤマニントレモロ 13.6% / ○7 ミラクルガイ 11.7% / ▲6 トラストテンホー 11.6% / △9 スマイルフェリス 10.4% / ★12 マニーシーン 9.4% | 1着:11番／2着:4番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 17:45 | NAR nar-20261218-21-07 | strong_logistic_c010_v2 | S4_trio_leverage | ◎11 ヤマニントレモロ 13.6% / ○7 ミラクルガイ 11.7% / ▲6 トラストテンホー 11.6% / △9 スマイルフェリス 10.4% / ★12 マニーシーン 9.4% | 1着:11番／2着:4番／3着:12番 | 単勝／複勝 | 10000 | 0 | 10800 | 800 |
| 12-18 17:45 | NAR nar-20261218-21-07 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎11 ヤマニントレモロ 13.6% / ○7 ミラクルガイ 11.7% / ▲6 トラストテンホー 11.6% / △9 スマイルフェリス 10.4% / ★12 マニーシーン 9.4% | 1着:11番／2着:4番／3着:12番 | 複勝／単勝 | 10000 | 0 | 10600 | 600 |
| 12-18 17:45 | NAR nar-20261218-21-07 | strong_logistic_c010_v2 | S6_equalized_win | ◎11 ヤマニントレモロ 13.6% / ○7 ミラクルガイ 11.7% / ▲6 トラストテンホー 11.6% / △9 スマイルフェリス 10.4% / ★12 マニーシーン 9.4% | 1着:11番／2着:4番／3着:12番 | 単勝 | 10000 | 0 | 10640 | 640 |
| 12-18 17:15 | NAR nar-20261218-21-06 | race_relative_calibrated_v4 | S1_equal_5types | ◎2 トラステッド 29.6% / ○3 ポートエレン 21.1% / ▲4 スティールスピネル 19.9% / △11 ドジッコ 7.7% / ★7 トゥレアレンシス 4.7% | 1着:2番／2着:4番／3着:3番 | 単勝／複勝／馬連／ワイド | 10000 | 0 | 15070 | 5070 |
| 12-18 17:15 | NAR nar-20261218-21-06 | race_relative_calibrated_v4 | S2_core_low_variance | ◎2 トラステッド 29.6% / ○3 ポートエレン 21.1% / ▲4 スティールスピネル 19.9% / △11 ドジッコ 7.7% / ★7 トゥレアレンシス 4.7% | 1着:2番／2着:4番／3着:3番 | 複勝／単勝／ワイド | 10000 | 0 | 12800 | 2800 |
| 12-18 17:15 | NAR nar-20261218-21-06 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎2 トラステッド 29.6% / ○3 ポートエレン 21.1% / ▲4 スティールスピネル 19.9% / △11 ドジッコ 7.7% / ★7 トゥレアレンシス 4.7% | 1着:2番／2着:4番／3着:3番 | 馬連／ワイド | 10000 | 0 | 18520 | 8520 |
| 12-18 17:15 | NAR nar-20261218-21-06 | race_relative_calibrated_v4 | S4_trio_leverage | ◎2 トラステッド 29.6% / ○3 ポートエレン 21.1% / ▲4 スティールスピネル 19.9% / △11 ドジッコ 7.7% / ★7 トゥレアレンシス 4.7% | 1着:2番／2着:4番／3着:3番 | 単勝／複勝／ワイド | 10000 | 0 | 12400 | 2400 |
| 12-18 17:15 | NAR nar-20261218-21-06 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎2 トラステッド 29.6% / ○3 ポートエレン 21.1% / ▲4 スティールスピネル 19.9% / △11 ドジッコ 7.7% / ★7 トゥレアレンシス 4.7% | 1着:2番／2着:4番／3着:3番 | ワイド／馬連 | 10000 | 0 | 18520 | 8520 |
| 12-18 17:15 | NAR nar-20261218-21-06 | race_relative_calibrated_v4 | S6_equalized_win | ◎2 トラステッド 29.6% / ○3 ポートエレン 21.1% / ▲4 スティールスピネル 19.9% / △11 ドジッコ 7.7% / ★7 トゥレアレンシス 4.7% | 1着:2番／2着:4番／3着:3番 | 単勝 | 10000 | 0 | 8400 | -1600 |
| 12-18 17:15 | NAR nar-20261218-21-06 | strong_logistic_c010_v2 | S1_equal_5types | ◎2 トラステッド 18.9% / ○1 チョゴリザ 11.7% / ▲4 スティールスピネル 10.6% / △3 ポートエレン 10.5% / ★7 トゥレアレンシス 9.9% | 1着:2番／2着:4番／3着:3番 | 単勝／複勝／馬連／ワイド | 10000 | 0 | 13270 | 3270 |
| 12-18 17:15 | NAR nar-20261218-21-06 | strong_logistic_c010_v2 | S2_core_low_variance | ◎2 トラステッド 18.9% / ○1 チョゴリザ 11.7% / ▲4 スティールスピネル 10.6% / △3 ポートエレン 10.5% / ★7 トゥレアレンシス 9.9% | 1着:2番／2着:4番／3着:3番 | 複勝／単勝／ワイド | 10000 | 0 | 11000 | 1000 |
| 12-18 17:15 | NAR nar-20261218-21-06 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎2 トラステッド 18.9% / ○1 チョゴリザ 11.7% / ▲4 スティールスピネル 10.6% / △3 ポートエレン 10.5% / ★7 トゥレアレンシス 9.9% | 1着:2番／2着:4番／3着:3番 | 馬連／ワイド | 10000 | 0 | 14770 | 4770 |
| 12-18 17:15 | NAR nar-20261218-21-06 | strong_logistic_c010_v2 | S4_trio_leverage | ◎2 トラステッド 18.9% / ○1 チョゴリザ 11.7% / ▲4 スティールスピネル 10.6% / △3 ポートエレン 10.5% / ★7 トゥレアレンシス 9.9% | 1着:2番／2着:4番／3着:3番 | 単勝／複勝／ワイド | 10000 | 0 | 8800 | -1200 |
| 12-18 17:15 | NAR nar-20261218-21-06 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎2 トラステッド 18.9% / ○1 チョゴリザ 11.7% / ▲4 スティールスピネル 10.6% / △3 ポートエレン 10.5% / ★7 トゥレアレンシス 9.9% | 1着:2番／2着:4番／3着:3番 | ワイド／馬連 | 10000 | 0 | 13390 | 3390 |
| 12-18 17:15 | NAR nar-20261218-21-06 | strong_logistic_c010_v2 | S6_equalized_win | ◎2 トラステッド 18.9% / ○1 チョゴリザ 11.7% / ▲4 スティールスピネル 10.6% / △3 ポートエレン 10.5% / ★7 トゥレアレンシス 9.9% | 1着:2番／2着:4番／3着:3番 | 単勝 | 10000 | 0 | 8640 | -1360 |
| 12-18 16:45 | NAR nar-20261218-21-05 | race_relative_calibrated_v4 | S1_equal_5types | ◎4 コッシーブリリアン 57.8% / ○5 リバーブレーション 15.6% / ▲3 リケアフェデリーニ 7.0% / △1 ニットウカゼ 6.0% / ★2 ゼルノードゥス 4.9% | 1着:5番／2着:4番／3着:3番 | 複勝／馬連／ワイド | 10000 | 0 | 11270 | 1270 |
| 12-18 16:45 | NAR nar-20261218-21-05 | race_relative_calibrated_v4 | S2_core_low_variance | ◎4 コッシーブリリアン 57.8% / ○5 リバーブレーション 15.6% / ▲3 リケアフェデリーニ 7.0% / △1 ニットウカゼ 6.0% / ★2 ゼルノードゥス 4.9% | 1着:5番／2着:4番／3着:3番 | 複勝／ワイド | 10000 | 0 | 11850 | 1850 |
| 12-18 16:45 | NAR nar-20261218-21-05 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎4 コッシーブリリアン 57.8% / ○5 リバーブレーション 15.6% / ▲3 リケアフェデリーニ 7.0% / △1 ニットウカゼ 6.0% / ★2 ゼルノードゥス 4.9% | 1着:5番／2着:4番／3着:3番 | 馬連／ワイド | 10000 | 0 | 13920 | 3920 |
| 12-18 16:45 | NAR nar-20261218-21-05 | race_relative_calibrated_v4 | S4_trio_leverage | ◎4 コッシーブリリアン 57.8% / ○5 リバーブレーション 15.6% / ▲3 リケアフェデリーニ 7.0% / △1 ニットウカゼ 6.0% / ★2 ゼルノードゥス 4.9% | 1着:5番／2着:4番／3着:3番 | 複勝／ワイド | 10000 | 0 | 11500 | 1500 |
| 12-18 16:45 | NAR nar-20261218-21-05 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎4 コッシーブリリアン 57.8% / ○5 リバーブレーション 15.6% / ▲3 リケアフェデリーニ 7.0% / △1 ニットウカゼ 6.0% / ★2 ゼルノードゥス 4.9% | 1着:5番／2着:4番／3着:3番 | 馬連／複勝 | 10000 | 0 | 6820 | -3180 |
| 12-18 16:45 | NAR nar-20261218-21-05 | race_relative_calibrated_v4 | S6_equalized_win | ◎4 コッシーブリリアン 57.8% / ○5 リバーブレーション 15.6% / ▲3 リケアフェデリーニ 7.0% / △1 ニットウカゼ 6.0% / ★2 ゼルノードゥス 4.9% | 1着:5番／2着:4番／3着:3番 | 単勝 | 10000 | 0 | 8500 | -1500 |
| 12-18 16:45 | NAR nar-20261218-21-05 | strong_logistic_c010_v2 | S1_equal_5types | ◎4 コッシーブリリアン 24.8% / ○5 リバーブレーション 14.0% / ▲9 モンクラージュ 11.5% / △6 ワイドカクゲン 10.9% / ★3 リケアフェデリーニ 10.3% | 1着:5番／2着:4番／3着:3番 | 複勝／馬連／ワイド | 10000 | 0 | 7520 | -2480 |
| 12-18 16:45 | NAR nar-20261218-21-05 | strong_logistic_c010_v2 | S2_core_low_variance | ◎4 コッシーブリリアン 24.8% / ○5 リバーブレーション 14.0% / ▲9 モンクラージュ 11.5% / △6 ワイドカクゲン 10.9% / ★3 リケアフェデリーニ 10.3% | 1着:5番／2着:4番／3着:3番 | 複勝／ワイド | 10000 | 0 | 8100 | -1900 |
| 12-18 16:45 | NAR nar-20261218-21-05 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎4 コッシーブリリアン 24.8% / ○5 リバーブレーション 14.0% / ▲9 モンクラージュ 11.5% / △6 ワイドカクゲン 10.9% / ★3 リケアフェデリーニ 10.3% | 1着:5番／2着:4番／3着:3番 | 馬連／ワイド | 10000 | 0 | 7120 | -2880 |
| 12-18 16:45 | NAR nar-20261218-21-05 | strong_logistic_c010_v2 | S4_trio_leverage | ◎4 コッシーブリリアン 24.8% / ○5 リバーブレーション 14.0% / ▲9 モンクラージュ 11.5% / △6 ワイドカクゲン 10.9% / ★3 リケアフェデリーニ 10.3% | 1着:5番／2着:4番／3着:3番 | 複勝／ワイド | 10000 | 0 | 9000 | -1000 |
| 12-18 16:45 | NAR nar-20261218-21-05 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎4 コッシーブリリアン 24.8% / ○5 リバーブレーション 14.0% / ▲9 モンクラージュ 11.5% / △6 ワイドカクゲン 10.9% / ★3 リケアフェデリーニ 10.3% | 1着:5番／2着:4番／3着:3番 | ワイド／馬連 | 10000 | 0 | 8240 | -1760 |
| 12-18 16:45 | NAR nar-20261218-21-05 | strong_logistic_c010_v2 | S6_equalized_win | ◎4 コッシーブリリアン 24.8% / ○5 リバーブレーション 14.0% / ▲9 モンクラージュ 11.5% / △6 ワイドカクゲン 10.9% / ★3 リケアフェデリーニ 10.3% | 1着:5番／2着:4番／3着:3番 | 単勝 | 10000 | 0 | 9520 | -480 |
| 12-18 16:35 | NAR nar-20261218-27-12 | race_relative_calibrated_v4 | S1_equal_5types | ◎6 マイネルゼーロス 24.6% / ○10 シェナクィーン 13.0% / ▲8 アークブリッツ 11.9% / △12 エクスペリオン 11.0% / ★5 メイショウハチマキ 9.3% | 1着:6番／2着:9番／3着:12番 | 単勝／複勝 | 10000 | 0 | 9500 | -500 |
| 12-18 16:35 | NAR nar-20261218-27-12 | race_relative_calibrated_v4 | S2_core_low_variance | ◎6 マイネルゼーロス 24.6% / ○10 シェナクィーン 13.0% / ▲8 アークブリッツ 11.9% / △12 エクスペリオン 11.0% / ★5 メイショウハチマキ 9.3% | 1着:6番／2着:9番／3着:12番 | 複勝／単勝 | 10000 | 0 | 12100 | 2100 |
| 12-18 16:35 | NAR nar-20261218-27-12 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎6 マイネルゼーロス 24.6% / ○10 シェナクィーン 13.0% / ▲8 アークブリッツ 11.9% / △12 エクスペリオン 11.0% / ★5 メイショウハチマキ 9.3% | 1着:6番／2着:9番／3着:12番 | ワイド | 10000 | 0 | 7560 | -2440 |
| 12-18 16:35 | NAR nar-20261218-27-12 | race_relative_calibrated_v4 | S4_trio_leverage | ◎6 マイネルゼーロス 24.6% / ○10 シェナクィーン 13.0% / ▲8 アークブリッツ 11.9% / △12 エクスペリオン 11.0% / ★5 メイショウハチマキ 9.3% | 1着:6番／2着:9番／3着:12番 | 単勝／複勝 | 10000 | 0 | 10800 | 800 |
| 12-18 16:35 | NAR nar-20261218-27-12 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎6 マイネルゼーロス 24.6% / ○10 シェナクィーン 13.0% / ▲8 アークブリッツ 11.9% / △12 エクスペリオン 11.0% / ★5 メイショウハチマキ 9.3% | 1着:6番／2着:9番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 16:35 | NAR nar-20261218-27-12 | race_relative_calibrated_v4 | S6_equalized_win | ◎6 マイネルゼーロス 24.6% / ○10 シェナクィーン 13.0% / ▲8 アークブリッツ 11.9% / △12 エクスペリオン 11.0% / ★5 メイショウハチマキ 9.3% | 1着:6番／2着:9番／3着:12番 | 単勝 | 10000 | 0 | 14000 | 4000 |
| 12-18 16:35 | NAR nar-20261218-27-12 | strong_logistic_c010_v2 | S1_equal_5types | ◎6 マイネルゼーロス 15.4% / ○1 スノーガーネット 10.3% / ▲5 メイショウハチマキ 9.5% / △7 キュールエライジン 9.4% / ★9 ハギノギフテッド 8.7% | 1着:6番／2着:9番／3着:12番 | 単勝／複勝 | 10000 | 0 | 9500 | -500 |
| 12-18 16:35 | NAR nar-20261218-27-12 | strong_logistic_c010_v2 | S2_core_low_variance | ◎6 マイネルゼーロス 15.4% / ○1 スノーガーネット 10.3% / ▲5 メイショウハチマキ 9.5% / △7 キュールエライジン 9.4% / ★9 ハギノギフテッド 8.7% | 1着:6番／2着:9番／3着:12番 | 複勝／単勝 | 10000 | 0 | 12100 | 2100 |
| 12-18 16:35 | NAR nar-20261218-27-12 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎6 マイネルゼーロス 15.4% / ○1 スノーガーネット 10.3% / ▲5 メイショウハチマキ 9.5% / △7 キュールエライジン 9.4% / ★9 ハギノギフテッド 8.7% | 1着:6番／2着:9番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 16:35 | NAR nar-20261218-27-12 | strong_logistic_c010_v2 | S4_trio_leverage | ◎6 マイネルゼーロス 15.4% / ○1 スノーガーネット 10.3% / ▲5 メイショウハチマキ 9.5% / △7 キュールエライジン 9.4% / ★9 ハギノギフテッド 8.7% | 1着:6番／2着:9番／3着:12番 | 単勝／複勝 | 10000 | 0 | 10800 | 800 |
| 12-18 16:35 | NAR nar-20261218-27-12 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎6 マイネルゼーロス 15.4% / ○1 スノーガーネット 10.3% / ▲5 メイショウハチマキ 9.5% / △7 キュールエライジン 9.4% / ★9 ハギノギフテッド 8.7% | 1着:6番／2着:9番／3着:12番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 16:35 | NAR nar-20261218-27-12 | strong_logistic_c010_v2 | S6_equalized_win | ◎6 マイネルゼーロス 15.4% / ○1 スノーガーネット 10.3% / ▲5 メイショウハチマキ 9.5% / △7 キュールエライジン 9.4% / ★9 ハギノギフテッド 8.7% | 1着:6番／2着:9番／3着:12番 | 単勝 | 10000 | 0 | 16240 | 6240 |
| 12-18 16:15 | NAR nar-20261218-21-04 | race_relative_calibrated_v4 | S1_equal_5types | ◎7 アーキフェザー 36.2% / ○5 シャンハイハニー 15.3% / ▲1 アケノヒメ 11.6% / △10 アイノスカイライン 11.2% / ★3 マーラータン 10.0% | 1着:3番／2着:7番／3着:5番 | 複勝／ワイド | 10000 | 0 | 6300 | -3700 |
| 12-18 16:15 | NAR nar-20261218-21-04 | race_relative_calibrated_v4 | S2_core_low_variance | ◎7 アーキフェザー 36.2% / ○5 シャンハイハニー 15.3% / ▲1 アケノヒメ 11.6% / △10 アイノスカイライン 11.2% / ★3 マーラータン 10.0% | 1着:3番／2着:7番／3着:5番 | 複勝／ワイド | 10000 | 0 | 8500 | -1500 |
| 12-18 16:15 | NAR nar-20261218-21-04 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎7 アーキフェザー 36.2% / ○5 シャンハイハニー 15.3% / ▲1 アケノヒメ 11.6% / △10 アイノスカイライン 11.2% / ★3 マーラータン 10.0% | 1着:3番／2着:7番／3着:5番 | ワイド | 10000 | 0 | 4800 | -5200 |
| 12-18 16:15 | NAR nar-20261218-21-04 | race_relative_calibrated_v4 | S4_trio_leverage | ◎7 アーキフェザー 36.2% / ○5 シャンハイハニー 15.3% / ▲1 アケノヒメ 11.6% / △10 アイノスカイライン 11.2% / ★3 マーラータン 10.0% | 1着:3番／2着:7番／3着:5番 | 複勝／ワイド | 10000 | 0 | 10400 | 400 |
| 12-18 16:15 | NAR nar-20261218-21-04 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎7 アーキフェザー 36.2% / ○5 シャンハイハニー 15.3% / ▲1 アケノヒメ 11.6% / △10 アイノスカイライン 11.2% / ★3 マーラータン 10.0% | 1着:3番／2着:7番／3着:5番 | ワイド | 10000 | 0 | 4800 | -5200 |
| 12-18 16:15 | NAR nar-20261218-21-04 | race_relative_calibrated_v4 | S6_equalized_win | ◎7 アーキフェザー 36.2% / ○5 シャンハイハニー 15.3% / ▲1 アケノヒメ 11.6% / △10 アイノスカイライン 11.2% / ★3 マーラータン 10.0% | 1着:3番／2着:7番／3着:5番 | 単勝 | 10000 | 0 | 6440 | -3560 |
| 12-18 16:15 | NAR nar-20261218-21-04 | strong_logistic_c010_v2 | S1_equal_5types | ◎7 アーキフェザー 20.2% / ○10 アイノスカイライン 16.0% / ▲5 シャンハイハニー 12.1% / △1 アケノヒメ 8.4% / ★6 インチャージ 8.3% | 1着:3番／2着:7番／3着:5番 | 複勝／ワイド | 10000 | 0 | 6300 | -3700 |
| 12-18 16:15 | NAR nar-20261218-21-04 | strong_logistic_c010_v2 | S2_core_low_variance | ◎7 アーキフェザー 20.2% / ○10 アイノスカイライン 16.0% / ▲5 シャンハイハニー 12.1% / △1 アケノヒメ 8.4% / ★6 インチャージ 8.3% | 1着:3番／2着:7番／3着:5番 | 複勝／ワイド | 10000 | 0 | 8500 | -1500 |
| 12-18 16:15 | NAR nar-20261218-21-04 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎7 アーキフェザー 20.2% / ○10 アイノスカイライン 16.0% / ▲5 シャンハイハニー 12.1% / △1 アケノヒメ 8.4% / ★6 インチャージ 8.3% | 1着:3番／2着:7番／3着:5番 | ワイド | 10000 | 0 | 4000 | -6000 |
| 12-18 16:15 | NAR nar-20261218-21-04 | strong_logistic_c010_v2 | S4_trio_leverage | ◎7 アーキフェザー 20.2% / ○10 アイノスカイライン 16.0% / ▲5 シャンハイハニー 12.1% / △1 アケノヒメ 8.4% / ★6 インチャージ 8.3% | 1着:3番／2着:7番／3着:5番 | 複勝／ワイド | 10000 | 0 | 6400 | -3600 |
| 12-18 16:15 | NAR nar-20261218-21-04 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎7 アーキフェザー 20.2% / ○10 アイノスカイライン 16.0% / ▲5 シャンハイハニー 12.1% / △1 アケノヒメ 8.4% / ★6 インチャージ 8.3% | 1着:3番／2着:7番／3着:5番 | 複勝／ワイド | 10000 | 0 | 9200 | -800 |
| 12-18 16:15 | NAR nar-20261218-21-04 | strong_logistic_c010_v2 | S6_equalized_win | ◎7 アーキフェザー 20.2% / ○10 アイノスカイライン 16.0% / ▲5 シャンハイハニー 12.1% / △1 アケノヒメ 8.4% / ★6 インチャージ 8.3% | 1着:3番／2着:7番／3着:5番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 16:10 | NAR nar-20261218-23-12 | race_relative_calibrated_v4 | S1_equal_5types | ◎8 クレイジーリッチ 26.6% / ○9 アバンチュリエ 20.3% / ▲1 マリアナジャズ 13.3% / △2 リオサラ 9.5% / ★3 ペップトーク 6.3% | 1着:8番／2着:9番／3着:7番 | 単勝／複勝／馬連／ワイド | 10000 | 0 | 100210 | 90210 |
| 12-18 16:10 | NAR nar-20261218-23-12 | race_relative_calibrated_v4 | S2_core_low_variance | ◎8 クレイジーリッチ 26.6% / ○9 アバンチュリエ 20.3% / ▲1 マリアナジャズ 13.3% / △2 リオサラ 9.5% / ★3 ペップトーク 6.3% | 1着:8番／2着:9番／3着:7番 | 複勝／単勝／ワイド | 10000 | 0 | 47400 | 37400 |
| 12-18 16:10 | NAR nar-20261218-23-12 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎8 クレイジーリッチ 26.6% / ○9 アバンチュリエ 20.3% / ▲1 マリアナジャズ 13.3% / △2 リオサラ 9.5% / ★3 ペップトーク 6.3% | 1着:8番／2着:9番／3着:7番 | 馬連／ワイド | 10000 | 0 | 209270 | 199270 |
| 12-18 16:10 | NAR nar-20261218-23-12 | race_relative_calibrated_v4 | S4_trio_leverage | ◎8 クレイジーリッチ 26.6% / ○9 アバンチュリエ 20.3% / ▲1 マリアナジャズ 13.3% / △2 リオサラ 9.5% / ★3 ペップトーク 6.3% | 1着:8番／2着:9番／3着:7番 | 単勝／複勝／ワイド | 10000 | 0 | 77200 | 67200 |
| 12-18 16:10 | NAR nar-20261218-23-12 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎8 クレイジーリッチ 26.6% / ○9 アバンチュリエ 20.3% / ▲1 マリアナジャズ 13.3% / △2 リオサラ 9.5% / ★3 ペップトーク 6.3% | 1着:8番／2着:9番／3着:7番 | ワイド／馬連 | 10000 | 0 | 209270 | 199270 |
| 12-18 16:10 | NAR nar-20261218-23-12 | race_relative_calibrated_v4 | S6_equalized_win | ◎8 クレイジーリッチ 26.6% / ○9 アバンチュリエ 20.3% / ▲1 マリアナジャズ 13.3% / △2 リオサラ 9.5% / ★3 ペップトーク 6.3% | 1着:8番／2着:9番／3着:7番 | 単勝 | 10000 | 0 | 13320 | 3320 |
| 12-18 16:10 | NAR nar-20261218-23-12 | strong_logistic_c010_v2 | S1_equal_5types | ◎9 アバンチュリエ 21.4% / ○8 クレイジーリッチ 16.1% / ▲1 マリアナジャズ 15.5% / △10 ミカエル 10.0% / ★2 リオサラ 7.7% | 1着:8番／2着:9番／3着:7番 | 複勝／馬連／ワイド | 10000 | 0 | 114410 | 104410 |
| 12-18 16:10 | NAR nar-20261218-23-12 | strong_logistic_c010_v2 | S2_core_low_variance | ◎9 アバンチュリエ 21.4% / ○8 クレイジーリッチ 16.1% / ▲1 マリアナジャズ 15.5% / △10 ミカエル 10.0% / ★2 リオサラ 7.7% | 1着:8番／2着:9番／3着:7番 | 複勝／ワイド | 10000 | 0 | 76000 | 66000 |
| 12-18 16:10 | NAR nar-20261218-23-12 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎9 アバンチュリエ 21.4% / ○8 クレイジーリッチ 16.1% / ▲1 マリアナジャズ 15.5% / △10 ミカエル 10.0% / ★2 リオサラ 7.7% | 1着:8番／2着:9番／3着:7番 | 馬連／ワイド | 10000 | 0 | 176780 | 166780 |
| 12-18 16:10 | NAR nar-20261218-23-12 | strong_logistic_c010_v2 | S4_trio_leverage | ◎9 アバンチュリエ 21.4% / ○8 クレイジーリッチ 16.1% / ▲1 マリアナジャズ 15.5% / △10 ミカエル 10.0% / ★2 リオサラ 7.7% | 1着:8番／2着:9番／3着:7番 | 複勝／ワイド | 10000 | 0 | 98600 | 88600 |
| 12-18 16:10 | NAR nar-20261218-23-12 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎9 アバンチュリエ 21.4% / ○8 クレイジーリッチ 16.1% / ▲1 マリアナジャズ 15.5% / △10 ミカエル 10.0% / ★2 リオサラ 7.7% | 1着:8番／2着:9番／3着:7番 | ワイド／馬連 | 10000 | 0 | 150340 | 140340 |
| 12-18 16:10 | NAR nar-20261218-23-12 | strong_logistic_c010_v2 | S6_equalized_win | ◎9 アバンチュリエ 21.4% / ○8 クレイジーリッチ 16.1% / ▲1 マリアナジャズ 15.5% / △10 ミカエル 10.0% / ★2 リオサラ 7.7% | 1着:8番／2着:9番／3着:7番 | 単勝 | 10000 | 0 | 14800 | 4800 |
| 12-18 16:00 | NAR nar-20261218-27-11 | race_relative_calibrated_v4 | S1_equal_5types | ◎1 モカチャン 26.8% / ○9 ジェイエルバース 21.4% / ▲2 ペイシャツネ 11.6% / △5 フェゲフォイア 10.2% / ★3 スマートビビット 7.8% | 1着:12番／2着:9番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 16:00 | NAR nar-20261218-27-11 | race_relative_calibrated_v4 | S2_core_low_variance | ◎1 モカチャン 26.8% / ○9 ジェイエルバース 21.4% / ▲2 ペイシャツネ 11.6% / △5 フェゲフォイア 10.2% / ★3 スマートビビット 7.8% | 1着:12番／2着:9番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 16:00 | NAR nar-20261218-27-11 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎1 モカチャン 26.8% / ○9 ジェイエルバース 21.4% / ▲2 ペイシャツネ 11.6% / △5 フェゲフォイア 10.2% / ★3 スマートビビット 7.8% | 1着:12番／2着:9番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 16:00 | NAR nar-20261218-27-11 | race_relative_calibrated_v4 | S4_trio_leverage | ◎1 モカチャン 26.8% / ○9 ジェイエルバース 21.4% / ▲2 ペイシャツネ 11.6% / △5 フェゲフォイア 10.2% / ★3 スマートビビット 7.8% | 1着:12番／2着:9番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 16:00 | NAR nar-20261218-27-11 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎1 モカチャン 26.8% / ○9 ジェイエルバース 21.4% / ▲2 ペイシャツネ 11.6% / △5 フェゲフォイア 10.2% / ★3 スマートビビット 7.8% | 1着:12番／2着:9番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 16:00 | NAR nar-20261218-27-11 | race_relative_calibrated_v4 | S6_equalized_win | ◎1 モカチャン 26.8% / ○9 ジェイエルバース 21.4% / ▲2 ペイシャツネ 11.6% / △5 フェゲフォイア 10.2% / ★3 スマートビビット 7.8% | 1着:12番／2着:9番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 16:00 | NAR nar-20261218-27-11 | strong_logistic_c010_v2 | S1_equal_5types | ◎5 フェゲフォイア 16.5% / ○3 スマートビビット 12.6% / ▲6 スピネーカー 10.2% / △2 ペイシャツネ 9.3% / ★10 アオイアルザード 8.8% | 1着:12番／2着:9番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 16:00 | NAR nar-20261218-27-11 | strong_logistic_c010_v2 | S2_core_low_variance | ◎5 フェゲフォイア 16.5% / ○3 スマートビビット 12.6% / ▲6 スピネーカー 10.2% / △2 ペイシャツネ 9.3% / ★10 アオイアルザード 8.8% | 1着:12番／2着:9番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 16:00 | NAR nar-20261218-27-11 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎5 フェゲフォイア 16.5% / ○3 スマートビビット 12.6% / ▲6 スピネーカー 10.2% / △2 ペイシャツネ 9.3% / ★10 アオイアルザード 8.8% | 1着:12番／2着:9番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 16:00 | NAR nar-20261218-27-11 | strong_logistic_c010_v2 | S4_trio_leverage | ◎5 フェゲフォイア 16.5% / ○3 スマートビビット 12.6% / ▲6 スピネーカー 10.2% / △2 ペイシャツネ 9.3% / ★10 アオイアルザード 8.8% | 1着:12番／2着:9番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 16:00 | NAR nar-20261218-27-11 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎5 フェゲフォイア 16.5% / ○3 スマートビビット 12.6% / ▲6 スピネーカー 10.2% / △2 ペイシャツネ 9.3% / ★10 アオイアルザード 8.8% | 1着:12番／2着:9番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 16:00 | NAR nar-20261218-27-11 | strong_logistic_c010_v2 | S6_equalized_win | ◎5 フェゲフォイア 16.5% / ○3 スマートビビット 12.6% / ▲6 スピネーカー 10.2% / △2 ペイシャツネ 9.3% / ★10 アオイアルザード 8.8% | 1着:12番／2着:9番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 15:45 | NAR nar-20261218-21-03 | race_relative_calibrated_v4 | S1_equal_5types | ◎2 ワタボウ 29.3% / ○7 ララソレイユ 25.4% / ▲6 ゼロツッキー 10.3% / △1 キーセンレオパルド 9.2% / ★4 デーレーハヤテ 8.3% | 1着:6番／2着:1番／3着:2番 | 複勝／ワイド | 10000 | 0 | 6300 | -3700 |
| 12-18 15:45 | NAR nar-20261218-21-03 | race_relative_calibrated_v4 | S2_core_low_variance | ◎2 ワタボウ 29.3% / ○7 ララソレイユ 25.4% / ▲6 ゼロツッキー 10.3% / △1 キーセンレオパルド 9.2% / ★4 デーレーハヤテ 8.3% | 1着:6番／2着:1番／3着:2番 | 複勝／ワイド | 10000 | 0 | 8500 | -1500 |
| 12-18 15:45 | NAR nar-20261218-21-03 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎2 ワタボウ 29.3% / ○7 ララソレイユ 25.4% / ▲6 ゼロツッキー 10.3% / △1 キーセンレオパルド 9.2% / ★4 デーレーハヤテ 8.3% | 1着:6番／2着:1番／3着:2番 | ワイド | 10000 | 0 | 14340 | 4340 |
| 12-18 15:45 | NAR nar-20261218-21-03 | race_relative_calibrated_v4 | S4_trio_leverage | ◎2 ワタボウ 29.3% / ○7 ララソレイユ 25.4% / ▲6 ゼロツッキー 10.3% / △1 キーセンレオパルド 9.2% / ★4 デーレーハヤテ 8.3% | 1着:6番／2着:1番／3着:2番 | 複勝／ワイド | 10000 | 0 | 6400 | -3600 |
| 12-18 15:45 | NAR nar-20261218-21-03 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎2 ワタボウ 29.3% / ○7 ララソレイユ 25.4% / ▲6 ゼロツッキー 10.3% / △1 キーセンレオパルド 9.2% / ★4 デーレーハヤテ 8.3% | 1着:6番／2着:1番／3着:2番 | ワイド | 10000 | 0 | 14340 | 4340 |
| 12-18 15:45 | NAR nar-20261218-21-03 | race_relative_calibrated_v4 | S6_equalized_win | ◎2 ワタボウ 29.3% / ○7 ララソレイユ 25.4% / ▲6 ゼロツッキー 10.3% / △1 キーセンレオパルド 9.2% / ★4 デーレーハヤテ 8.3% | 1着:6番／2着:1番／3着:2番 | 単勝 | 10000 | 0 | 4690 | -5310 |
| 12-18 15:45 | NAR nar-20261218-21-03 | strong_logistic_c010_v2 | S1_equal_5types | ◎2 ワタボウ 19.3% / ○7 ララソレイユ 16.5% / ▲5 オリジン 16.3% / △3 ヤマニンリゼット 9.3% / ★4 デーレーハヤテ 9.0% | 1着:6番／2着:1番／3着:2番 | 複勝 | 10000 | 0 | 3300 | -6700 |
| 12-18 15:45 | NAR nar-20261218-21-03 | strong_logistic_c010_v2 | S2_core_low_variance | ◎2 ワタボウ 19.3% / ○7 ララソレイユ 16.5% / ▲5 オリジン 16.3% / △3 ヤマニンリゼット 9.3% / ★4 デーレーハヤテ 9.0% | 1着:6番／2着:1番／3着:2番 | 複勝 | 10000 | 0 | 5500 | -4500 |
| 12-18 15:45 | NAR nar-20261218-21-03 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎2 ワタボウ 19.3% / ○7 ララソレイユ 16.5% / ▲5 オリジン 16.3% / △3 ヤマニンリゼット 9.3% / ★4 デーレーハヤテ 9.0% | 1着:6番／2着:1番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 15:45 | NAR nar-20261218-21-03 | strong_logistic_c010_v2 | S4_trio_leverage | ◎2 ワタボウ 19.3% / ○7 ララソレイユ 16.5% / ▲5 オリジン 16.3% / △3 ヤマニンリゼット 9.3% / ★4 デーレーハヤテ 9.0% | 1着:6番／2着:1番／3着:2番 | 複勝 | 10000 | 0 | 4400 | -5600 |
| 12-18 15:45 | NAR nar-20261218-21-03 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎2 ワタボウ 19.3% / ○7 ララソレイユ 16.5% / ▲5 オリジン 16.3% / △3 ヤマニンリゼット 9.3% / ★4 デーレーハヤテ 9.0% | 1着:6番／2着:1番／3着:2番 | 複勝 | 10000 | 0 | 6600 | -3400 |
| 12-18 15:45 | NAR nar-20261218-21-03 | strong_logistic_c010_v2 | S6_equalized_win | ◎2 ワタボウ 19.3% / ○7 ララソレイユ 16.5% / ▲5 オリジン 16.3% / △3 ヤマニンリゼット 9.3% / ★4 デーレーハヤテ 9.0% | 1着:6番／2着:1番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 15:35 | NAR nar-20261218-23-11 | race_relative_calibrated_v4 | S1_equal_5types | ◎7 クールチェンジ 30.7% / ○2 ダイナマイトガンモ 25.6% / ▲6 オメガヒストリー 14.4% / △5 ハヤテノオジョー 13.4% / ★8 ドールズ 8.9% | 1着:7番／2着:1番／3着:2番 | 単勝／複勝／ワイド | 10000 | 0 | 10150 | 150 |
| 12-18 15:35 | NAR nar-20261218-23-11 | race_relative_calibrated_v4 | S2_core_low_variance | ◎7 クールチェンジ 30.7% / ○2 ダイナマイトガンモ 25.6% / ▲6 オメガヒストリー 14.4% / △5 ハヤテノオジョー 13.4% / ★8 ドールズ 8.9% | 1着:7番／2着:1番／3着:2番 | 複勝／単勝／ワイド | 10000 | 0 | 12150 | 2150 |
| 12-18 15:35 | NAR nar-20261218-23-11 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎7 クールチェンジ 30.7% / ○2 ダイナマイトガンモ 25.6% / ▲6 オメガヒストリー 14.4% / △5 ハヤテノオジョー 13.4% / ★8 ドールズ 8.9% | 1着:7番／2着:1番／3着:2番 | ワイド | 10000 | 0 | 6750 | -3250 |
| 12-18 15:35 | NAR nar-20261218-23-11 | race_relative_calibrated_v4 | S4_trio_leverage | ◎7 クールチェンジ 30.7% / ○2 ダイナマイトガンモ 25.6% / ▲6 オメガヒストリー 14.4% / △5 ハヤテノオジョー 13.4% / ★8 ドールズ 8.9% | 1着:7番／2着:1番／3着:2番 | 単勝／複勝／ワイド | 10000 | 0 | 14900 | 4900 |
| 12-18 15:35 | NAR nar-20261218-23-11 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎7 クールチェンジ 30.7% / ○2 ダイナマイトガンモ 25.6% / ▲6 オメガヒストリー 14.4% / △5 ハヤテノオジョー 13.4% / ★8 ドールズ 8.9% | 1着:7番／2着:1番／3着:2番 | ワイド | 10000 | 0 | 6750 | -3250 |
| 12-18 15:35 | NAR nar-20261218-23-11 | race_relative_calibrated_v4 | S6_equalized_win | ◎7 クールチェンジ 30.7% / ○2 ダイナマイトガンモ 25.6% / ▲6 オメガヒストリー 14.4% / △5 ハヤテノオジョー 13.4% / ★8 ドールズ 8.9% | 1着:7番／2着:1番／3着:2番 | 単勝 | 10000 | 0 | 6630 | -3370 |
| 12-18 15:35 | NAR nar-20261218-23-11 | strong_logistic_c010_v2 | S1_equal_5types | ◎7 クールチェンジ 19.4% / ○2 ダイナマイトガンモ 16.0% / ▲5 ハヤテノオジョー 15.7% / △6 オメガヒストリー 14.5% / ★1 リュウジンマル 13.5% | 1着:7番／2着:1番／3着:2番 | 単勝／複勝／ワイド | 10000 | 0 | 10150 | 150 |
| 12-18 15:35 | NAR nar-20261218-23-11 | strong_logistic_c010_v2 | S2_core_low_variance | ◎7 クールチェンジ 19.4% / ○2 ダイナマイトガンモ 16.0% / ▲5 ハヤテノオジョー 15.7% / △6 オメガヒストリー 14.5% / ★1 リュウジンマル 13.5% | 1着:7番／2着:1番／3着:2番 | 複勝／単勝／ワイド | 10000 | 0 | 12150 | 2150 |
| 12-18 15:35 | NAR nar-20261218-23-11 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎7 クールチェンジ 19.4% / ○2 ダイナマイトガンモ 16.0% / ▲5 ハヤテノオジョー 15.7% / △6 オメガヒストリー 14.5% / ★1 リュウジンマル 13.5% | 1着:7番／2着:1番／3着:2番 | ワイド | 10000 | 0 | 5250 | -4750 |
| 12-18 15:35 | NAR nar-20261218-23-11 | strong_logistic_c010_v2 | S4_trio_leverage | ◎7 クールチェンジ 19.4% / ○2 ダイナマイトガンモ 16.0% / ▲5 ハヤテノオジョー 15.7% / △6 オメガヒストリー 14.5% / ★1 リュウジンマル 13.5% | 1着:7番／2着:1番／3着:2番 | 単勝／複勝／ワイド | 10000 | 0 | 14900 | 4900 |
| 12-18 15:35 | NAR nar-20261218-23-11 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎7 クールチェンジ 19.4% / ○2 ダイナマイトガンモ 16.0% / ▲5 ハヤテノオジョー 15.7% / △6 オメガヒストリー 14.5% / ★1 リュウジンマル 13.5% | 1着:7番／2着:1番／3着:2番 | 複勝／ワイド／単勝 | 10000 | 0 | 11450 | 1450 |
| 12-18 15:35 | NAR nar-20261218-23-11 | strong_logistic_c010_v2 | S6_equalized_win | ◎7 クールチェンジ 19.4% / ○2 ダイナマイトガンモ 16.0% / ▲5 ハヤテノオジョー 15.7% / △6 オメガヒストリー 14.5% / ★1 リュウジンマル 13.5% | 1着:7番／2着:1番／3着:2番 | 単勝 | 10000 | 0 | 6290 | -3710 |
| 12-18 15:26 | NAR nar-20261218-27-10 | race_relative_calibrated_v4 | S1_equal_5types | ◎4 キミガスキダ 36.2% / ○1 ブラックジャック 29.4% / ▲11 タイシン 10.9% / △6 レイチェルペガサス 4.2% / ★9 スピリトーゾ 4.0% | 1着:4番／2着:1番／3着:9番 | 単勝／複勝／馬連／ワイド | 10000 | 0 | 10530 | 530 |
| 12-18 15:26 | NAR nar-20261218-27-10 | race_relative_calibrated_v4 | S2_core_low_variance | ◎4 キミガスキダ 36.2% / ○1 ブラックジャック 29.4% / ▲11 タイシン 10.9% / △6 レイチェルペガサス 4.2% / ★9 スピリトーゾ 4.0% | 1着:4番／2着:1番／3着:9番 | 複勝／単勝／ワイド | 10000 | 0 | 10150 | 150 |
| 12-18 15:26 | NAR nar-20261218-27-10 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎4 キミガスキダ 36.2% / ○1 ブラックジャック 29.4% / ▲11 タイシン 10.9% / △6 レイチェルペガサス 4.2% / ★9 スピリトーゾ 4.0% | 1着:4番／2着:1番／3着:9番 | 馬連／ワイド | 10000 | 0 | 15130 | 5130 |
| 12-18 15:26 | NAR nar-20261218-27-10 | race_relative_calibrated_v4 | S4_trio_leverage | ◎4 キミガスキダ 36.2% / ○1 ブラックジャック 29.4% / ▲11 タイシン 10.9% / △6 レイチェルペガサス 4.2% / ★9 スピリトーゾ 4.0% | 1着:4番／2着:1番／3着:9番 | 単勝／複勝／ワイド | 10000 | 0 | 11700 | 1700 |
| 12-18 15:26 | NAR nar-20261218-27-10 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎4 キミガスキダ 36.2% / ○1 ブラックジャック 29.4% / ▲11 タイシン 10.9% / △6 レイチェルペガサス 4.2% / ★9 スピリトーゾ 4.0% | 1着:4番／2着:1番／3着:9番 | ワイド／馬連 | 10000 | 0 | 15130 | 5130 |
| 12-18 15:26 | NAR nar-20261218-27-10 | race_relative_calibrated_v4 | S6_equalized_win | ◎4 キミガスキダ 36.2% / ○1 ブラックジャック 29.4% / ▲11 タイシン 10.9% / △6 レイチェルペガサス 4.2% / ★9 スピリトーゾ 4.0% | 1着:4番／2着:1番／3着:9番 | 単勝 | 10000 | 0 | 6110 | -3890 |
| 12-18 15:26 | NAR nar-20261218-27-10 | strong_logistic_c010_v2 | S1_equal_5types | ◎11 タイシン 14.6% / ○4 キミガスキダ 12.2% / ▲1 ブラックジャック 11.2% / △7 テッシン 10.8% / ★8 ウイングラドナス 8.3% | 1着:4番／2着:1番／3着:9番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 15:26 | NAR nar-20261218-27-10 | strong_logistic_c010_v2 | S2_core_low_variance | ◎11 タイシン 14.6% / ○4 キミガスキダ 12.2% / ▲1 ブラックジャック 11.2% / △7 テッシン 10.8% / ★8 ウイングラドナス 8.3% | 1着:4番／2着:1番／3着:9番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 15:26 | NAR nar-20261218-27-10 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎11 タイシン 14.6% / ○4 キミガスキダ 12.2% / ▲1 ブラックジャック 11.2% / △7 テッシン 10.8% / ★8 ウイングラドナス 8.3% | 1着:4番／2着:1番／3着:9番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 15:26 | NAR nar-20261218-27-10 | strong_logistic_c010_v2 | S4_trio_leverage | ◎11 タイシン 14.6% / ○4 キミガスキダ 12.2% / ▲1 ブラックジャック 11.2% / △7 テッシン 10.8% / ★8 ウイングラドナス 8.3% | 1着:4番／2着:1番／3着:9番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 15:26 | NAR nar-20261218-27-10 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎11 タイシン 14.6% / ○4 キミガスキダ 12.2% / ▲1 ブラックジャック 11.2% / △7 テッシン 10.8% / ★8 ウイングラドナス 8.3% | 1着:4番／2着:1番／3着:9番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 15:26 | NAR nar-20261218-27-10 | strong_logistic_c010_v2 | S6_equalized_win | ◎11 タイシン 14.6% / ○4 キミガスキダ 12.2% / ▲1 ブラックジャック 11.2% / △7 テッシン 10.8% / ★8 ウイングラドナス 8.3% | 1着:4番／2着:1番／3着:9番 | 単勝 | 10000 | 0 | 6890 | -3110 |
| 12-18 15:15 | NAR nar-20261218-21-02 | race_relative_calibrated_v4 | S1_equal_5types | ◎8 ロゴモンモン 19.2% / ○5 カナールレオン 13.1% / ▲4 ウインシックス 10.5% / △3 ライセツ 9.7% / ★7 メキメキラブミー 9.4% | 1着:5番／2着:2番／3着:10番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 15:15 | NAR nar-20261218-21-02 | race_relative_calibrated_v4 | S2_core_low_variance | ◎8 ロゴモンモン 19.2% / ○5 カナールレオン 13.1% / ▲4 ウインシックス 10.5% / △3 ライセツ 9.7% / ★7 メキメキラブミー 9.4% | 1着:5番／2着:2番／3着:10番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 15:15 | NAR nar-20261218-21-02 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎8 ロゴモンモン 19.2% / ○5 カナールレオン 13.1% / ▲4 ウインシックス 10.5% / △3 ライセツ 9.7% / ★7 メキメキラブミー 9.4% | 1着:5番／2着:2番／3着:10番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 15:15 | NAR nar-20261218-21-02 | race_relative_calibrated_v4 | S4_trio_leverage | ◎8 ロゴモンモン 19.2% / ○5 カナールレオン 13.1% / ▲4 ウインシックス 10.5% / △3 ライセツ 9.7% / ★7 メキメキラブミー 9.4% | 1着:5番／2着:2番／3着:10番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 15:15 | NAR nar-20261218-21-02 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎8 ロゴモンモン 19.2% / ○5 カナールレオン 13.1% / ▲4 ウインシックス 10.5% / △3 ライセツ 9.7% / ★7 メキメキラブミー 9.4% | 1着:5番／2着:2番／3着:10番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 15:15 | NAR nar-20261218-21-02 | race_relative_calibrated_v4 | S6_equalized_win | ◎8 ロゴモンモン 19.2% / ○5 カナールレオン 13.1% / ▲4 ウインシックス 10.5% / △3 ライセツ 9.7% / ★7 メキメキラブミー 9.4% | 1着:5番／2着:2番／3着:10番 | 単勝 | 10000 | 0 | 20140 | 10140 |
| 12-18 15:15 | NAR nar-20261218-21-02 | strong_logistic_c010_v2 | S1_equal_5types | ◎8 ロゴモンモン 18.9% / ○5 カナールレオン 12.8% / ▲4 ウインシックス 11.1% / △7 メキメキラブミー 10.5% / ★3 ライセツ 9.6% | 1着:5番／2着:2番／3着:10番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 15:15 | NAR nar-20261218-21-02 | strong_logistic_c010_v2 | S2_core_low_variance | ◎8 ロゴモンモン 18.9% / ○5 カナールレオン 12.8% / ▲4 ウインシックス 11.1% / △7 メキメキラブミー 10.5% / ★3 ライセツ 9.6% | 1着:5番／2着:2番／3着:10番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 15:15 | NAR nar-20261218-21-02 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎8 ロゴモンモン 18.9% / ○5 カナールレオン 12.8% / ▲4 ウインシックス 11.1% / △7 メキメキラブミー 10.5% / ★3 ライセツ 9.6% | 1着:5番／2着:2番／3着:10番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 15:15 | NAR nar-20261218-21-02 | strong_logistic_c010_v2 | S4_trio_leverage | ◎8 ロゴモンモン 18.9% / ○5 カナールレオン 12.8% / ▲4 ウインシックス 11.1% / △7 メキメキラブミー 10.5% / ★3 ライセツ 9.6% | 1着:5番／2着:2番／3着:10番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 15:15 | NAR nar-20261218-21-02 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎8 ロゴモンモン 18.9% / ○5 カナールレオン 12.8% / ▲4 ウインシックス 11.1% / △7 メキメキラブミー 10.5% / ★3 ライセツ 9.6% | 1着:5番／2着:2番／3着:10番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 15:15 | NAR nar-20261218-21-02 | strong_logistic_c010_v2 | S6_equalized_win | ◎8 ロゴモンモン 18.9% / ○5 カナールレオン 12.8% / ▲4 ウインシックス 11.1% / △7 メキメキラブミー 10.5% / ★3 ライセツ 9.6% | 1着:5番／2着:2番／3着:10番 | 単勝 | 10000 | 0 | 20140 | 10140 |
| 12-18 15:00 | NAR nar-20261218-23-10 | race_relative_calibrated_v4 | S1_equal_5types | ◎3 オラロア 46.4% / ○4 モカプウイング 27.1% / ▲2 サンモリッツ 9.0% / △8 ホロキキ 8.7% / ★5 ヒロノエクスカリバ 3.4% | 1着:6番／2着:4番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 15:00 | NAR nar-20261218-23-10 | race_relative_calibrated_v4 | S2_core_low_variance | ◎3 オラロア 46.4% / ○4 モカプウイング 27.1% / ▲2 サンモリッツ 9.0% / △8 ホロキキ 8.7% / ★5 ヒロノエクスカリバ 3.4% | 1着:6番／2着:4番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 15:00 | NAR nar-20261218-23-10 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎3 オラロア 46.4% / ○4 モカプウイング 27.1% / ▲2 サンモリッツ 9.0% / △8 ホロキキ 8.7% / ★5 ヒロノエクスカリバ 3.4% | 1着:6番／2着:4番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 15:00 | NAR nar-20261218-23-10 | race_relative_calibrated_v4 | S4_trio_leverage | ◎3 オラロア 46.4% / ○4 モカプウイング 27.1% / ▲2 サンモリッツ 9.0% / △8 ホロキキ 8.7% / ★5 ヒロノエクスカリバ 3.4% | 1着:6番／2着:4番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 15:00 | NAR nar-20261218-23-10 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎3 オラロア 46.4% / ○4 モカプウイング 27.1% / ▲2 サンモリッツ 9.0% / △8 ホロキキ 8.7% / ★5 ヒロノエクスカリバ 3.4% | 1着:6番／2着:4番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 15:00 | NAR nar-20261218-23-10 | race_relative_calibrated_v4 | S6_equalized_win | ◎3 オラロア 46.4% / ○4 モカプウイング 27.1% / ▲2 サンモリッツ 9.0% / △8 ホロキキ 8.7% / ★5 ヒロノエクスカリバ 3.4% | 1着:6番／2着:4番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 15:00 | NAR nar-20261218-23-10 | strong_logistic_c010_v2 | S1_equal_5types | ◎3 オラロア 27.4% / ○8 ホロキキ 20.0% / ▲4 モカプウイング 17.0% / △5 ヒロノエクスカリバ 11.8% / ★6 ミユキアモーレミオ 7.1% | 1着:6番／2着:4番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 15:00 | NAR nar-20261218-23-10 | strong_logistic_c010_v2 | S2_core_low_variance | ◎3 オラロア 27.4% / ○8 ホロキキ 20.0% / ▲4 モカプウイング 17.0% / △5 ヒロノエクスカリバ 11.8% / ★6 ミユキアモーレミオ 7.1% | 1着:6番／2着:4番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 15:00 | NAR nar-20261218-23-10 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎3 オラロア 27.4% / ○8 ホロキキ 20.0% / ▲4 モカプウイング 17.0% / △5 ヒロノエクスカリバ 11.8% / ★6 ミユキアモーレミオ 7.1% | 1着:6番／2着:4番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 15:00 | NAR nar-20261218-23-10 | strong_logistic_c010_v2 | S4_trio_leverage | ◎3 オラロア 27.4% / ○8 ホロキキ 20.0% / ▲4 モカプウイング 17.0% / △5 ヒロノエクスカリバ 11.8% / ★6 ミユキアモーレミオ 7.1% | 1着:6番／2着:4番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 15:00 | NAR nar-20261218-23-10 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎3 オラロア 27.4% / ○8 ホロキキ 20.0% / ▲4 モカプウイング 17.0% / △5 ヒロノエクスカリバ 11.8% / ★6 ミユキアモーレミオ 7.1% | 1着:6番／2着:4番／3着:2番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 15:00 | NAR nar-20261218-23-10 | strong_logistic_c010_v2 | S6_equalized_win | ◎3 オラロア 27.4% / ○8 ホロキキ 20.0% / ▲4 モカプウイング 17.0% / △5 ヒロノエクスカリバ 11.8% / ★6 ミユキアモーレミオ 7.1% | 1着:6番／2着:4番／3着:2番 | 単勝 | 10000 | 0 | 10530 | 530 |
| 12-18 14:55 | NAR nar-20261218-27-09 | race_relative_calibrated_v4 | S1_equal_5types | ◎9 クロスボーダー 55.6% / ○4 ノリウッドテール 8.2% / ▲2 ラナイ 8.0% / △8 ミリオングローリー 7.2% / ★5 モンテール 7.1% | 1着:4番／2着:8番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 14:55 | NAR nar-20261218-27-09 | race_relative_calibrated_v4 | S2_core_low_variance | ◎9 クロスボーダー 55.6% / ○4 ノリウッドテール 8.2% / ▲2 ラナイ 8.0% / △8 ミリオングローリー 7.2% / ★5 モンテール 7.1% | 1着:4番／2着:8番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 14:55 | NAR nar-20261218-27-09 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎9 クロスボーダー 55.6% / ○4 ノリウッドテール 8.2% / ▲2 ラナイ 8.0% / △8 ミリオングローリー 7.2% / ★5 モンテール 7.1% | 1着:4番／2着:8番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 14:55 | NAR nar-20261218-27-09 | race_relative_calibrated_v4 | S4_trio_leverage | ◎9 クロスボーダー 55.6% / ○4 ノリウッドテール 8.2% / ▲2 ラナイ 8.0% / △8 ミリオングローリー 7.2% / ★5 モンテール 7.1% | 1着:4番／2着:8番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 14:55 | NAR nar-20261218-27-09 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎9 クロスボーダー 55.6% / ○4 ノリウッドテール 8.2% / ▲2 ラナイ 8.0% / △8 ミリオングローリー 7.2% / ★5 モンテール 7.1% | 1着:4番／2着:8番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 14:55 | NAR nar-20261218-27-09 | race_relative_calibrated_v4 | S6_equalized_win | ◎9 クロスボーダー 55.6% / ○4 ノリウッドテール 8.2% / ▲2 ラナイ 8.0% / △8 ミリオングローリー 7.2% / ★5 モンテール 7.1% | 1着:4番／2着:8番／3着:6番 | 単勝 | 10000 | 0 | 6110 | -3890 |
| 12-18 14:55 | NAR nar-20261218-27-09 | strong_logistic_c010_v2 | S1_equal_5types | ◎9 クロスボーダー 19.8% / ○2 ラナイ 16.5% / ▲5 モンテール 14.4% / △8 ミリオングローリー 12.4% / ★4 ノリウッドテール 9.6% | 1着:4番／2着:8番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 14:55 | NAR nar-20261218-27-09 | strong_logistic_c010_v2 | S2_core_low_variance | ◎9 クロスボーダー 19.8% / ○2 ラナイ 16.5% / ▲5 モンテール 14.4% / △8 ミリオングローリー 12.4% / ★4 ノリウッドテール 9.6% | 1着:4番／2着:8番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 14:55 | NAR nar-20261218-27-09 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎9 クロスボーダー 19.8% / ○2 ラナイ 16.5% / ▲5 モンテール 14.4% / △8 ミリオングローリー 12.4% / ★4 ノリウッドテール 9.6% | 1着:4番／2着:8番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 14:55 | NAR nar-20261218-27-09 | strong_logistic_c010_v2 | S4_trio_leverage | ◎9 クロスボーダー 19.8% / ○2 ラナイ 16.5% / ▲5 モンテール 14.4% / △8 ミリオングローリー 12.4% / ★4 ノリウッドテール 9.6% | 1着:4番／2着:8番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 14:55 | NAR nar-20261218-27-09 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎9 クロスボーダー 19.8% / ○2 ラナイ 16.5% / ▲5 モンテール 14.4% / △8 ミリオングローリー 12.4% / ★4 ノリウッドテール 9.6% | 1着:4番／2着:8番／3着:6番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 14:55 | NAR nar-20261218-27-09 | strong_logistic_c010_v2 | S6_equalized_win | ◎9 クロスボーダー 19.8% / ○2 ラナイ 16.5% / ▲5 モンテール 14.4% / △8 ミリオングローリー 12.4% / ★4 ノリウッドテール 9.6% | 1着:4番／2着:8番／3着:6番 | 単勝 | 10000 | 0 | 6110 | -3890 |
| 12-18 14:45 | NAR nar-20261218-21-01 | race_relative_calibrated_v4 | S1_equal_5types | ◎10 ピスコ 13.7% / ○1 セカンドグランス 11.4% / ▲8 サラサガーデニア 11.0% / △9 テンザンクーニャン 10.8% / ★7 ナガタパテック 10.1% | 1着:3番／2着:7番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 14:45 | NAR nar-20261218-21-01 | race_relative_calibrated_v4 | S2_core_low_variance | ◎10 ピスコ 13.7% / ○1 セカンドグランス 11.4% / ▲8 サラサガーデニア 11.0% / △9 テンザンクーニャン 10.8% / ★7 ナガタパテック 10.1% | 1着:3番／2着:7番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 14:45 | NAR nar-20261218-21-01 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎10 ピスコ 13.7% / ○1 セカンドグランス 11.4% / ▲8 サラサガーデニア 11.0% / △9 テンザンクーニャン 10.8% / ★7 ナガタパテック 10.1% | 1着:3番／2着:7番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 14:45 | NAR nar-20261218-21-01 | race_relative_calibrated_v4 | S4_trio_leverage | ◎10 ピスコ 13.7% / ○1 セカンドグランス 11.4% / ▲8 サラサガーデニア 11.0% / △9 テンザンクーニャン 10.8% / ★7 ナガタパテック 10.1% | 1着:3番／2着:7番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 14:45 | NAR nar-20261218-21-01 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎10 ピスコ 13.7% / ○1 セカンドグランス 11.4% / ▲8 サラサガーデニア 11.0% / △9 テンザンクーニャン 10.8% / ★7 ナガタパテック 10.1% | 1着:3番／2着:7番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 14:45 | NAR nar-20261218-21-01 | strong_logistic_c010_v2 | S1_equal_5types | ◎1 セカンドグランス 13.2% / ○10 ピスコ 12.4% / ▲3 カサガナイ 11.4% / △9 テンザンクーニャン 11.2% / ★8 サラサガーデニア 10.8% | 1着:3番／2着:7番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 14:45 | NAR nar-20261218-21-01 | strong_logistic_c010_v2 | S2_core_low_variance | ◎1 セカンドグランス 13.2% / ○10 ピスコ 12.4% / ▲3 カサガナイ 11.4% / △9 テンザンクーニャン 11.2% / ★8 サラサガーデニア 10.8% | 1着:3番／2着:7番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 14:45 | NAR nar-20261218-21-01 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎1 セカンドグランス 13.2% / ○10 ピスコ 12.4% / ▲3 カサガナイ 11.4% / △9 テンザンクーニャン 11.2% / ★8 サラサガーデニア 10.8% | 1着:3番／2着:7番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 14:45 | NAR nar-20261218-21-01 | strong_logistic_c010_v2 | S4_trio_leverage | ◎1 セカンドグランス 13.2% / ○10 ピスコ 12.4% / ▲3 カサガナイ 11.4% / △9 テンザンクーニャン 11.2% / ★8 サラサガーデニア 10.8% | 1着:3番／2着:7番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 14:45 | NAR nar-20261218-21-01 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎1 セカンドグランス 13.2% / ○10 ピスコ 12.4% / ▲3 カサガナイ 11.4% / △9 テンザンクーニャン 11.2% / ★8 サラサガーデニア 10.8% | 1着:3番／2着:7番／3着:8番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 14:25 | NAR nar-20261218-23-09 | race_relative_calibrated_v4 | S1_equal_5types | ◎1 バルフルール 54.3% / ○5 テーオーウィルソン 20.6% / ▲4 ヴィルナタール 7.9% / △8 アルマヘクトール 6.1% / ★7 アメリータ 4.8% | 1着:5番／2着:1番／3着:4番 | 複勝／馬連／ワイド | 10000 | 0 | 7990 | -2010 |
| 12-18 14:25 | NAR nar-20261218-23-09 | race_relative_calibrated_v4 | S2_core_low_variance | ◎1 バルフルール 54.3% / ○5 テーオーウィルソン 20.6% / ▲4 ヴィルナタール 7.9% / △8 アルマヘクトール 6.1% / ★7 アメリータ 4.8% | 1着:5番／2着:1番／3着:4番 | 複勝／ワイド | 10000 | 0 | 8450 | -1550 |
| 12-18 14:25 | NAR nar-20261218-23-09 | race_relative_calibrated_v4 | S3_quinella_wide_focus | ◎1 バルフルール 54.3% / ○5 テーオーウィルソン 20.6% / ▲4 ヴィルナタール 7.9% / △8 アルマヘクトール 6.1% / ★7 アメリータ 4.8% | 1着:5番／2着:1番／3着:4番 | 馬連／ワイド | 10000 | 0 | 10610 | 610 |
| 12-18 14:25 | NAR nar-20261218-23-09 | race_relative_calibrated_v4 | S4_trio_leverage | ◎1 バルフルール 54.3% / ○5 テーオーウィルソン 20.6% / ▲4 ヴィルナタール 7.9% / △8 アルマヘクトール 6.1% / ★7 アメリータ 4.8% | 1着:5番／2着:1番／3着:4番 | 複勝／ワイド | 10000 | 0 | 8500 | -1500 |
| 12-18 14:25 | NAR nar-20261218-23-09 | race_relative_calibrated_v4 | S5_adaptive_allocator | ◎1 バルフルール 54.3% / ○5 テーオーウィルソン 20.6% / ▲4 ヴィルナタール 7.9% / △8 アルマヘクトール 6.1% / ★7 アメリータ 4.8% | 1着:5番／2着:1番／3着:4番 | 馬連／複勝 | 10000 | 0 | 5960 | -4040 |
| 12-18 14:25 | NAR nar-20261218-23-09 | race_relative_calibrated_v4 | S6_equalized_win | ◎1 バルフルール 54.3% / ○5 テーオーウィルソン 20.6% / ▲4 ヴィルナタール 7.9% / △8 アルマヘクトール 6.1% / ★7 アメリータ 4.8% | 1着:5番／2着:1番／3着:4番 | 単勝 | 10000 | 0 | 10360 | 360 |
| 12-18 14:25 | NAR nar-20261218-23-09 | strong_logistic_c010_v2 | S1_equal_5types | ◎8 アルマヘクトール 27.6% / ○5 テーオーウィルソン 20.0% / ▲1 バルフルール 17.9% / △7 アメリータ 10.2% / ★6 アデラパフューム 9.2% | 1着:5番／2着:1番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 14:25 | NAR nar-20261218-23-09 | strong_logistic_c010_v2 | S2_core_low_variance | ◎8 アルマヘクトール 27.6% / ○5 テーオーウィルソン 20.0% / ▲1 バルフルール 17.9% / △7 アメリータ 10.2% / ★6 アデラパフューム 9.2% | 1着:5番／2着:1番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 14:25 | NAR nar-20261218-23-09 | strong_logistic_c010_v2 | S3_quinella_wide_focus | ◎8 アルマヘクトール 27.6% / ○5 テーオーウィルソン 20.0% / ▲1 バルフルール 17.9% / △7 アメリータ 10.2% / ★6 アデラパフューム 9.2% | 1着:5番／2着:1番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 14:25 | NAR nar-20261218-23-09 | strong_logistic_c010_v2 | S4_trio_leverage | ◎8 アルマヘクトール 27.6% / ○5 テーオーウィルソン 20.0% / ▲1 バルフルール 17.9% / △7 アメリータ 10.2% / ★6 アデラパフューム 9.2% | 1着:5番／2着:1番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 14:25 | NAR nar-20261218-23-09 | strong_logistic_c010_v2 | S5_adaptive_allocator | ◎8 アルマヘクトール 27.6% / ○5 テーオーウィルソン 20.0% / ▲1 バルフルール 17.9% / △7 アメリータ 10.2% / ★6 アデラパフューム 9.2% | 1着:5番／2着:1番／3着:4番 | ― | 10000 | 0 | 0 | -10000 |
| 12-18 14:25 | NAR nar-20261218-23-09 | strong_logistic_c010_v2 | S6_equalized_win | ◎8 アルマヘクトール 27.6% / ○5 テーオーウィルソン 20.0% / ▲1 バルフルール 17.9% / △7 アメリータ 10.2% / ★6 アデラパフューム 9.2% | 1着:5番／2着:1番／3着:4番 | 単勝 | 10000 | 0 | 10730 | 730 |


## 事後の定量診断研究（Layer A/B）
独立した事後診断。事前封印された昇格用レースを除外し、本番判定や配分を書き換えません。
診断入力コミット: 4200bf117073112b036661d98676b01d1d170b2e。候補取得 112 R、封印済み除外 435 R。
定量診断データSHA: 702b9e99e58dd6f1c25bc5813b5f2930e12c06ddffbe11b22b5365096af34ccf
JRA: 適格精算 20 R、採点 0 R / 0 開催日。判定なし（標本不足または未計測）。
NAR: 適格精算 92 R、採点 35 R / 5 開催日。判定なし（標本不足または未計測）。
仮説 6 件、PR候補 0 件。


[統合研究モニターへ戻る](UNIFIED_MONITOR.md)
