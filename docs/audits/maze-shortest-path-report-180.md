# maze-shortest-path 構築レポート（チケット180）

- slug: u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447
- ブランチ: maint/maze-shortest-path-build-180
- 状態: **完了**（構築・自作ケース検証まで。bundle 作成・kit check・submit は後続の提出チケットの担当）
- 構築コミット SHA: `4bd0cdfa7b5a06295c4ba1395fea25dcf3e4f3c8`（提出物 main.py / LICENSE / README.md の最終状態）。この後のコミットはこのレポートの更新だけで、提出物は変えていない。提出チケットは watcher が push したブランチ先端を参照してよい。

## 段階記録

### 0. 前提確認
- setup179: `~/claude-queue/results/179.result.md` が status: done / pushed: yes。clone 先 `~/claude-queue/artifacts/maze-shortest-path`、origin `https://github.com/shin9898/maze-shortest-path.git`。この worktree の HEAD は `4b5bf46 Initial commit`（README.md のみ）から開始。
- `/usr/local/bin/gh auth status`: `Logged in to github.com account shin9898 (keyring)`、Active account: true。
- `python3 --version`: `Python 3.13.2`（`/usr/local/bin/python3.13` あり。kit の実行環境 python3.13 と同系）。
- bundle 素材 `~/claude-queue/assets/makefun/prompt-free0.txt` と `redact.txt` の存在を `test -e` で確認（中身は開いていない）。

### 1. 資格情報
- `~/claude-queue/.makefun/credentials`: `test -e` で存在のみ確認 → exists。中身は開いていない。

### 2. requirements
- `GET https://make.fun/api/competitions/<slug>/requirements` → HTTP 200
- competition.status: `open`、harness: `program/v1`
- entry_fee: `null`（参加費 $0、統括確認と一致）
- deadlines.entries_close: `2026-12-21T14:00:00.000Z`（= 2026-12-21 23:00 JST、締切前）
- escrow.hashes.rules_sha256: `0a4a48fff4c4881fe58b4c4dbd810687cc8c2773239641c82ba6adf8c32a5a23`
- Deliverables（repo_file）: `LICENSE`（必須、OSI 承認ライセンス）、`main.py`（必須、リポジトリ直下、python3.13 で実行）、`.makefun/owner.json`（任意: リポジトリ owner が make.fun アカウントの GitHub login と異なる場合のみ）
- checks（抜粋）: `repo_readme`（README に3つのライブバッジと make.fun へのリンク）、`repo_about`（179 で設定済み）、`entry_size`（1 MiB 以内）

### 3. kit 再取得と bundle_sha256 照合
- `GET https://make.fun/c/<slug>/kit` → HTTP 200、application/gzip（kit.tgz の sha256: `f2c22b27e0599a0e54286bac33c48becb68f7e95343eba6319e749c396565042`）
- 展開先: `~/claude-queue/artifacts/maze-shortest-path-180/kit/`

| 取得元 | bundle_sha256 |
|---|---|
| kit 側 `kit.json` | `0a4a48fff4c4881fe58b4c4dbd810687cc8c2773239641c82ba6adf8c32a5a23` |
| サイト側 `GET /api/competitions/<slug>/kit` | `0a4a48fff4c4881fe58b4c4dbd810687cc8c2773239641c82ba6adf8c32a5a23` |
| サイト側 requirements `escrow.hashes.rules_sha256` | `0a4a48fff4c4881fe58b4c4dbd810687cc8c2773239641c82ba6adf8c32a5a23` |

→ **3者一致**。受付中・締切前・entry_fee null のため続行した。

### 4. 入出力形式の根拠（kit を正とした）
kit にスターター（雛形コード）は同梱されていない（`program/scorer/` は採点側のコード）。入出力形式は kit の `competition.yaml` の rules と `examples/` で確定できたため、現場判断は入れていない。

| 項目 | 公開ブリーフ | kit（competition.yaml rules / examples） | 採用 |
|---|---|---|---|
| エントリポイント | Python 3.13 のプログラム | リポジトリ直下の `main.py` を `python3 -P -s main.py` で実行。標準ライブラリのみ。作業ディレクトリはリポジトリではない | kit どおり `main.py` 1 ファイル |
| 入出力 | 標準入出力 | `/input/<id>.in`（/input 唯一のファイル）を読み `/output/<id>.out` に書く。stdin は閉じている | kit どおりファイル入出力 |
| 1 ファイルの迷路数 | 1 つ | 1 つ以上。迷路の間にちょうど1行の空行。全行 LF 終端、CR・空白なし、件数行なし | 空行で区切って全迷路を処理 |
| 出力 | 最短手数 or -1 | 迷路ごとに1行、ファイル順。行単位比較（末尾空白・CR・最後の LF は不問） | `\n` 区切りの整数、末尾 LF あり |
| 移動 | 上下左右 | 盤外へは出ない・折り返さない。S/E も通行可。外周の壁が無い迷路もある | 行末の LF を壁として使い盤外・折り返しを防ぐ |
| 制約 | 記載なし | 1 迷路 ≤ 2000×2000 かつ ≤ 400,000 セル、1 テスト ≤ 約 320,000 セル、1.9 秒/テスト（起動込み wall）、1 CPU、1024 MB | — |

公開例の期待出力（`examples/reference/`）: ex1-brief = `2 / -1 / 6`、ex2-edges = 16 行、p1-practice = `-1 / 37 / -1 / 5170 / 521 / 1341`。

### 5. 実装
- `main.py`（標準ライブラリのみ、`import sys` と引数なし時の `os` だけ）:
  - 入力を bytes で一括読みし、`translate` で開いたセル（`.`/`S`/`E`）を 6、壁と LF を 0 にした mask を作る。
  - `\n\n` で迷路を区切り、迷路ごとに `bytearray(W) + mask[a:e] + bytes(W+1)`（W = C+1）を作る。行末の LF が左右の壁列、前後のゼロ詰めが上下の壁行になるので、隣接は `v±1`, `v±W` だけで境界判定が要らず、折り返しも起きない。
  - 双方向 BFS を1レベルずつ、フロンティアの小さい側から展開する。S 側は 2、E 側は 4 で印を付け、展開する側は `vis[v] & 相手の印` の1回の判定で壁と自分の訪問済みを飛ばす。相手の印に触れたら `da + db + 1` を返す。どちらかの側が新しいセルを出せなければ -1。
  - フロンティアが1セルの間（通路）は、レベルごとのリストを作らずに1セルずつ進める高速経路を通す。
  - 出力は迷路ごとに `'%d\n'`、`/output/<id>.out` に書く（ローカルでは `main.py <in> <out>`）。
- `LICENSE`: MIT（1行目 `SPDX-License-Identifier: MIT`）。`main.py` の1行目にも SPDX 行。
- `README.md`: requirements の `how_to_submit.readme_template` に従い、3つのライブバッジ（owner/repo = shin9898/maze-shortest-path）、bounty ページへのリンク、make.fun へのリンク。referral code は make.fun API キーが要るため入れていない（任意項目）。

#### エントリポイントの書き方（R11 / 167 の教訓）
内容をツール結果（cat・読み返し・コマンド出力）に表示せず、Write/Edit で段階的に書いた。
1. Write: `main.py` にヘッダ・SPDX 行・入出力の骨組みと solve のプレースホルダ
2. Edit: 迷路の区切りと mask の作成（解析ループ）
3. Edit: solve を set/map 版の双方向 BFS で実装 → Edit: 探索ループ、Edit: import 追加（コミット `87017ac`）
4. 計測で corridor に弱いと分かったため、Edit で solve を bytearray 版に置き換え（docstring・初期化）→ Edit: import 削除 → Edit: mask 値を 6 に → Edit: 外側ループの骨組み → Edit: レベル展開 → Edit: 1セル通路の高速経路（コミット `4bd0cdf`）
- 方式の比較は、リポジトリ外の実験用ファイル（`~/claude-queue/artifacts/maze-shortest-path-180/tools/variants.py`）に変種を書いて行った。main.py の中身を cat 等で表示したことはない。

#### 性能判断（ローカル Mac、python3.13、CPU = user+sys）
同一プロセス内で solve だけを測った比較（3回の最小、ms）:

| 入力 | set/map 版（初版） | 単方向スカラー | 双方向スカラー | **双方向＋通路高速経路（採用）** |
|---|---|---|---|---|
| p1-practice | 43.1 | 26.2 | 24.7 | 24.2 |
| 大きな開けた格子 | 35.8 | 22.2 | 15.3 | 15.3 |
| 完全迷路 551×551 | 50.6 | 14.6 | 24.3 | 23.9 |
| ループ迷路 | 33.3 | 21.3 | 19.4 | 19.5 |
| 壁 37% ランダム | 22.4 | 24.5 | 9.1 | 9.1 |
| serpentine（経路 157,360 手） | 112.0 | 37.8 | 49.5 | 33.6 |

- set/map 版は開いたセル全部の set 構築とレベルごとの固定費が重く、通路で負けたため捨てた。
- 完全迷路だけは単方向が速い個体があったが、201×201 の完全・ループ迷路 12 個で訪問セル数を合計すると、単方向 183,752 / 交互展開 160,160 / 小さい側展開 146,196 で、小さい側展開が最少だった。

プロセス全体（起動込み、`python3.13 -P -s`、子プロセスの CPU 平均）:

| 入力 | 何もしないプログラム | kit 記載の参照方式（deque BFS）を模したもの | main.py |
|---|---|---|---|
| p1-practice ×10 回 | 14.4 ms | 76.7 ms | 39.4 ms |
| 大きな迷路 6 ファイル ×5 回 | 85.5 ms | 388.4 ms | 207.1 ms |

null を引いた正味で、参照方式の約 0.40 倍。serpentine（約 31.5 万セル）1 ファイルの wall time は 0.05 秒で、制限 1.9 秒に十分余裕がある。

### 6. 動作確認（実行記録）
作業ディレクトリ: `~/claude-queue/artifacts/maze-shortest-path-180/test/`（リポジトリ外）。`python3.13 -P -s main.py <in> <out>` で実行し、`cmp` で比較した。参照実装 `tools/ref.py` は (row, col) と明示の境界判定で書いた素直な deque BFS。

| ケース | 内容 | 結果 |
|---|---|---|
| kit 公開例 ex1-brief | ブリーフの3迷路 | `2 / -1 / 6`、参照出力とバイト一致 |
| kit 公開例 ex2-edges | 16 の端のケース | 参照出力とバイト一致 |
| kit 公開例 p1-practice | 6 迷路 | 参照出力とバイト一致 |
| S と E が隣接 | `SE`（1×2）、`S`/`E`（2×1）、`ES` | `1` / `1` / `1` |
| 経路なし | ブリーフの `#S#E#`、`S#E`、縦の `S`/`#`/`E`、2×2 の `S#`/`#E`、S が壁で隔離 | すべて `-1` |
| 複数経路から最短 | 2×2 の空き格子（2通り）→ `2`、4×5 の分岐迷路 → `6`、6×6 で E を壁で囲み下だけ開けた迷路 → `11` | 参照実装と一致 |
| 折り返しの罠 | 外周の壁なしで S が行末・E が次の行頭（`..S`/`E..`）→ `3`（折り返せば 1 になる） | 参照実装と一致 |
| S を囲むカップ | E と反対側だけ開いた壁 → `3` | 参照実装と一致 |
| ランダム 40 ファイル | 各 3〜12 迷路、1〜40 辺、壁 0〜55%、外周の壁あり/なし、完全・ループ迷路 | 参照実装と全行一致 |
| 大きな迷路 6 ファイル | 開けた格子 560×560、完全迷路 551×551、ループ迷路、serpentine 561×561、壁 20%/37% ランダム | 参照実装と全行一致 |

- 合計 47 入力ファイル（手作り 1 + ランダム 40 + 大 6）で不一致 0。
- 引数なしの採点時レイアウト（`/input` の唯一のファイルを読み `/output/<id>.out` に書く）はローカルに `/input` を作れないため未実行。実地確認は提出チケットの kit check で行う。

### 7. 担当外（後続の提出チケットの担当）
- bundle 作成（`node cli/makefun.mjs bundle`、prompt-free0.txt / redact.txt を使う）、kit check、署名つき submit は行っていない。
- `.makefun/owner.json` の要否（shin9898 が make.fun アカウントの GitHub login と一致するか）は未確認。submit 前に確認が要る。
- setup179 からの引き継ぎ: make.fun API キーの失効（2026-12-17）は submit の段階で影響する。
- README の referral code は未記入（任意）。

## ブランチの差分（`4b5bf46..4bd0cdf`、構築コミット時点）
```
 LICENSE                                      |  23 ++++
 README.md                                    |  20 +++-
 docs/audits/maze-shortest-path-report-180.md |  51 +++++++++
 main.py                                      | 163 +++++++++++++++++++++++++++
 4 files changed, 256 insertions(+), 1 deletion(-)
```
この後のレポート最終化コミットで、レポートの行数だけが増える。
ファイル一覧（HEAD）: `LICENSE`, `README.md`, `docs/audits/maze-shortest-path-report-180.md`, `main.py`（追跡ファイル合計 約 13 KB、上限 1 MiB）

## 資格情報の扱い
make.fun の credentials と gh トークンは存在確認だけで、値は読んでいない・出力していない・コピーしていない。
