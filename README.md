# コラッツ軌道と算術繊維長方形論

コラッツ軌道の合流・逆像の自己相似性から、一本の軌道の偶奇予測と切断純度までを調べた研究資料です。奇数時は (3n+1)/2、偶数時は n/2 を1ステップと数えます。

## 最新の研究ノート

[第XI稿　正整数の条件は、どの桁の長方形に現れるか](research/XI/README.md)　·　[証明補遺](research/XI/proofs.md)　·　[検算結果](research/XI/checks.md)

3進の過去と2進の未来を接合し、次の偶奇を一つ予測します。奇数率が $2/3$ に収束する無限語に限ると、指定した89問を全ての十分大きな桁数で正解することと、途中から正整数の軌道になることが同値です。各問で読む桁数は増えます。この条件に合う語が存在するかは未解決です。

## 原稿と検算資料

| 部 | 主な内容 | 資料 |
|---|---|---|
| I | 合流繊維の高階差分、偶奇交換と 3x−1 写像 | [論文PDF](Collatz_Rectangles.pdf) · [原稿・コード・検算原票](Collatz_Research.zip) |
| II | 連動する偶奇変更、多体相互作用、6ステップ逆像の自己相似性 | [論文PDF](Collatz_Rectangles_II.pdf) · [原稿・コード・検算原票](Collatz_Research_II.zip) |
| III | 最高値の剰余条件、13体交換、競合経路による発散の必要条件 | [PDF](Collatz_Rectangles_III.pdf) / [ZIP](Collatz_Research_III.zip) |
| IV | 合流経路と軌道の構造 | [PDF](Collatz_Rectangles_IV.pdf) · [原稿・コード・検算原票](Collatz_Research_IV.zip) |
| V | コラッツグラフと合流の解析 | [PDF](Collatz_Graph_V.pdf) · [原稿・コード・検算原票](Collatz_Graph_V.zip) |
| VI | 初合流行列と行列式の成長条件 | [PDF](Collatz_Graph_VI.pdf) · [原稿・コード・検算原票](Collatz_Graph_VI.zip) |
| VII | 固定点の接合、有限状態の予測、誤りの必要条件 | [PDF](Collatz_Graph_VII.pdf) · [ZIP](Collatz_Graph_VII.zip) |
| VIII | 二進窓、離れた窓、初期値を変えた比較列 | [PDF](Collatz_Graph_VIII.pdf) · [ZIP](Collatz_Graph_VIII.zip) |
| IX | 条件付き一致確率、逐次予測に必要な記憶 | [PDF](Collatz_Graph_IX.pdf) · [ZIP](Collatz_Graph_IX.zip) |
| X | 切断純度、桁ごとの相互情報量、予測成績 | [PDF](Collatz_Graph_X.pdf) · [ZIP](Collatz_Graph_X.zip) |
| XI | 第I〜X稿の集約、初到達の検出、隣接する桁の接合と逆向きの復元 | [本文](research/XI/README.md) · [証明](research/XI/proofs.md) · [コード](research/XI/verify.py) · [原票](research/XI/results.json) |

## 検算

各ZIPを別々に展開して、同梱の README_ja.md を参照してください。Python 3.10以上の通常モードで、第I部は `python3 -B verify.py`、第II部は `python3 -B replay.py` を実行します。保存済み資料の検算と `--full` での探索表の再生成は別です。配布原本のハッシュは [SHA256SUMS.txt](SHA256SUMS.txt) に記録しています。

第III稿は展開後に `Collatz_Research_III` で `python3 -B replay.py` を実行します。任意の `--full` は別の大規模な C++ 計算です。

第IV〜X稿も別々に展開し、各ZIPの手順に従ってください。第XI稿はリポジトリのルートで次を実行すると、標準ライブラリだけで同梱の結果を照合できます。

~~~sh
python3 -B research/XI/verify.py
~~~

## 適用範囲

コラッツ予想そのものの証明、文献上の優先権、独立査読を主張するものではありません。自己相似性は条件を課した逆像の正規化極限についての結果です。[基礎理論の固定版](https://github.com/corcondor/arithmetic-fiber-rectangle-theory/tree/cd35642f838515761145bfc0a9c32bf971036fbc/research/fiber-rectangle)
