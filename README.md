# コラッツ軌道と算術繊維長方形論

同じ時刻に合流するコラッツ軌道を、偶奇列の変更・高階長方形差分・逆像の自己相似性から調べた研究資料です。奇数時は (3n+1)/2、偶数時は n/2 を1ステップと数えます。

| 部 | 主な内容 | 資料 |
|---|---|---|
| I | 合流繊維の高階差分、偶奇交換と 3x−1 写像 | [論文PDF](Collatz_Rectangles.pdf) · [原稿・コード・検算原票](Collatz_Research.zip) |
| II | 連動する偶奇変更、多体相互作用、6ステップ逆像の自己相似性 | [論文PDF](Collatz_Rectangles_II.pdf) · [原稿・コード・検算原票](Collatz_Research_II.zip) |
| III | 最高値の剰余条件、13体交換、競合経路による発散の必要条件 | [PDF](Collatz_Rectangles_III.pdf) / [ZIP](Collatz_Research_III.zip) |
| IV | 合流経路と軌道の構造 | [PDF](Collatz_Rectangles_IV.pdf) · [原稿・コード・検算原票](Collatz_Research_IV.zip) |
| V | コラッツグラフと合流の解析 | [PDF](Collatz_Graph_V.pdf) · [原稿・コード・検算原票](Collatz_Graph_V.zip) |
| VI | 初合流行列と行列式の成長条件 | [PDF](Collatz_Graph_VI.pdf) · [原稿・コード・検算原票](Collatz_Graph_VI.zip) |

## 検算

各ZIPを別々に展開して、同梱の README_ja.md を参照してください。Python 3.10以上の通常モードで、第I部は `python3 -B verify.py`、第II部は `python3 -B replay.py` を実行します。保存済み資料の検算と `--full` での探索表の再生成は別です。配布原本のハッシュは [SHA256SUMS.txt](SHA256SUMS.txt) に記録しています。

Part III: unzip into a separate folder, enter Collatz_Research_III, and run `python3 -B replay.py`. The optional `--full` mode is a separate large C++ computation.

第IV〜VI部も別々に展開し、各ZIPの手順に従ってください。

## 適用範囲

コラッツ予想そのものの証明、文献上の優先権、独立査読を主張するものではありません。自己相似性は条件を課した逆像の正規化極限についての結果です。[基礎理論の固定版](https://github.com/corcondor/arithmetic-fiber-rectangle-theory/tree/cd35642f838515761145bfc0a9c32bf971036fbc/research/fiber-rectangle)
