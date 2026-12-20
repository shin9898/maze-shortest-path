# maze-shortest-path 構築レポート（チケット180）

- slug: u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447
- ブランチ: maint/maze-shortest-path-build-180
- 状態: **作業中**（段階 0〜4 まで記録済み）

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
