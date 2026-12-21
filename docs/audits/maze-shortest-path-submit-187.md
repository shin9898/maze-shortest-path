# maze-shortest-path 署名つき提出（187）

- slug: `u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447`
- 報酬 $2.01、締切 2026-12-21 23:00 JST（`deadlines.entries_close` = `2026-12-21T14:00:00.000Z`）、entry_fee null
- 作業 worktree: `~/claude-queue/worktrees/187`、ブランチ `maint/maze-shortest-path-submit-187`
- 作業ファイル（リポジトリ外・mode 700）: `~/claude-queue/artifacts/maze-shortest-path-187/`

## 結論: 署名つき提出 1 回・accepted・checks passed

submission id `01a29639-cd2b-7176-887c-ac9db73d0856`（HTTP 202 accepted、server_time 2026-12-21T01:31:40.192Z = 10:31 JST）。サイト側の validity check は全項目 pass（skip 2）。採点は dev phase のキュー待ちで、結果は未確定（blind rounds のため、順位とスコアは締切の final 後に公開）。submit は 1 回だけ実行し、再提出はしていない。

| 段階 | 結果 |
|---|---|
| 0. 環境ゲート（Node） | OK: v24.22.1 を使用（§1） |
| 1. gh auth / 資格情報の存在確認 | OK（`shin9898`、credentials あり） |
| 2. キー有効性ゲート | **有効**（§3） |
| 3. 提出対象コミット | `106afac803a9e421383d455a4c71e4d42c33f775`（origin に存在） |
| 4. requirements / kit 照合 | open・entry_fee null・bundle_sha256 3 者一致 |
| 5. bundle（R11 レシピ） | 作成済み（sha256 `4709e1da…43a8`） |
| 6. kit check ＋ 採点経路 | 17 pass / 0 fail / 5 skip / 5 checked at submission。引数なし経路も 3 例で一致（§7） |
| 7. submit | **1 回**・accepted・checked（全 check pass） |

## 1. 環境ゲート: 通信できる Node の用意

184 は sandbox 内の Node v22.18.0 が proxy を使えず止まった。今回は先に Mac 上の Node を探した（インストール・バージョン変更はしていない。sandbox の外でも実行していない）。

| 探した場所 | 結果 |
|---|---|
| `which -a node` | `/usr/local/bin/node` のみ → v22.18.0（不適格） |
| `~/.nvm/versions/node/` | ディレクトリなし |
| `/opt/homebrew/opt` | 空（node@24 なし） |
| `/usr/local/opt/node*` | 該当なし |
| `/Applications/Cursor.app/Contents/Resources/app/resources/helpers/node` | v24.22.1（適格・**使用**） |
| `/Applications/ChatGPT.app/Contents/Resources/cua_node/bin/node` | v24.22.1（適格） |

186 と同じく、アプリ本体に固定で入っている Cursor 同梱の v24.22.1 を選んだ。以降の make.fun 通信はすべて `NODE_USE_ENV_PROXY=1 <Cursor の node> cli/makefun.mjs …` で、sandbox 内で実行した。requirements・kit の取得は `curl` で行い、これも sandbox 内で通った。

## 2. gh auth と資格情報の存在確認（値は読んでいない）

- `/usr/local/bin/gh auth status` → `Logged in to github.com account shin9898 (keyring)`、Active account: true
- `ls -la` で存在・mode・サイズ・更新時刻だけを確認した。中身は開いていない

| ファイル | mode | bytes | 更新時刻 |
|---|---|---|---|
| `~/claude-queue/.makefun/credentials` | 600 | 531 | Dec 21 09:02 |
| `~/claude-queue/.makefun/keypair.json` | 600 | 225 | Dec 4 15:53 |
| `~/claude-queue/.makefun/owner.json` | — | — | 存在しない |

## 3. キー有効性ゲート（受け入れ基準 2）

- 判定時刻: 2026-12-21T01:29:36Z（10:29 JST）
- 判定方法: 本バウンティ向けに再取得した kit の CLI（`cli/makefun.mjs` sha256 `cc30c1c6642ee35d8705fc948a298c8cb3cd5fc8559c06bf027f88f794cb72b1`）で、読み取り専用の `status --competition <slug>` を実行した。`HOME=/Users/apple/claude-queue` を付けて CLI に保存済みの credentials を読ませた。キーの値は扱っていない
- 結果: **有効**（rc=0）。認証が必要な quota 情報が返った:
  - `entries made 0 (kept: 0)`、`left today 5 of 5`、`can submit now yes`
  - 「この版への提出はまだない」という前提とも一致した
- 182 のキー失効（期限 2026-12-17T06:03:46.818Z）は、本人の 2026-12-21 09:02 JST の更新で解消していた（credentials の更新時刻も 09:02）

## 4. 提出対象（受け入れ基準 1）

- ブランチ: `maint/maze-shortest-path-build-180`
- `git ls-remote origin refs/heads/maint/maze-shortest-path-build-180` → `106afac803a9e421383d455a4c71e4d42c33f775`（origin に存在。10:29 JST と submit 直前 10:31 JST の 2 回確認し、同じ値）
- 先端: `106afac803a9e421383d455a4c71e4d42c33f775`（docs: finalize build report for ticket 180）
- 親: `4bd0cdfa7b5a06295c4ba1395fea25dcf3e4f3c8`（180 結果ファイルの構築コミット `4bd0cdf…`。perf: switch main.py to bidirectional scalar BFS on a padded bytearray）
- 先端はレポート最終化コミットなので、指示書どおり bundle と kit check は先端 `106afac…` で実行した
- tree: `LICENSE`、`README.md`、`docs/audits/maze-shortest-path-report-180.md`、`main.py`（`.makefun/owner.json` は含まない）
- `gh repo view`: PUBLIC、作成 2026-12-20T02:51:30Z（開幕 2026-12-17T16:53:39Z より後）、owner `shin9898`

### repo_owner と `.makefun/owner.json` の要否（最初に確かめる項目、182・180 の DEBT）

- 事前確認: make.fun の API に GitHub login を返す読み取り専用の項目はない（186 で `profile` を確認済み）。ただし 186 は同じ credentials（同じ make.fun アカウント）で submit し、サイト判定 `repo_owner: … owned by your GitHub login shin9898` が pass していた。このため、本アカウントの GitHub login は `shin9898` と判断し、owner.json は付けずに進めた
- kit check: `repo_owner` は「at submission」（サイト側だけが判定する項目）で、fail ではなかった
- submit 後のサイト判定: `pass repo_owner: shin9898/maze-shortest-path is owned by your GitHub login shin9898`
- 結論: make.fun アカウントの GitHub login は `shin9898` と一致し、`.makefun/owner.json` は**不要**だった

## 5. requirements と kit（受け入れ基準 3）

- 取得時刻: 2026-12-21T01:29:23Z
- `GET /api/competitions/<slug>/requirements` → HTTP 200
  - `competition.status` = `open`
  - `entry_fee` = `null`（キーはあり、値が null。参加費 $0。RULES.txt にも「Entry is free」）
  - `deadlines.entries_close` = `2026-12-21T14:00:00.000Z`。確認時点で締切前
- `GET /api/competitions/<slug>/kit` → HTTP 200
- `GET /c/<slug>/kit` → HTTP 200、application/gzip、9,117,788 bytes（kit.tgz sha256 `66cc5abc78c380aceb8c26a43313d7f6363ad565199060dd9e11ac4ca0419741`）。180 の kit.tgz（9,102,605 bytes）から tgz は変わったが、bundle_sha256 は同じ

| 出所 | bundle_sha256 |
|---|---|
| kit 側（`kit.json` の `bundle_sha256`） | `0a4a48fff4c4881fe58b4c4dbd810687cc8c2773239641c82ba6adf8c32a5a23` |
| サイト側（`/api/competitions/<slug>/kit` の `bundle_sha256`） | `0a4a48fff4c4881fe58b4c4dbd810687cc8c2773239641c82ba6adf8c32a5a23` |
| サイト側（requirements の `escrow.hashes.rules_sha256`） | `0a4a48fff4c4881fe58b4c4dbd810687cc8c2773239641c82ba6adf8c32a5a23` |

**3 者一致**。180 の記録（0a4a48ff…5a23）とも同じ。

## 6. bundle（受け入れ基準 4、正典 R11 レシピ）

構築セッションは discovery で見つからない（worktree 180 は削除済み）ため、`~/.claude/projects/-Users-apple-claude-queue-worktrees-180/` の 2 本を `--session` で指定した。`--parent-session` は付けていない。

```
cd <kit>
NODE_USE_ENV_PROXY=1 <node v24.22.1> cli/makefun.mjs bundle --repo ~/claude-queue/worktrees/187 \
  --session ~/.claude/projects/-Users-apple-claude-queue-worktrees-180/c59d89f4-3473-4247-9b97-ae70e471c633.jsonl \
  --session ~/.claude/projects/-Users-apple-claude-queue-worktrees-180/db8f5f7b-8607-4e87-9bf6-670c099f7cc9.jsonl \
  --prompt-file ~/claude-queue/assets/makefun/prompt-free0.txt --prompt-origin other \
  --prompt-via "the person's instruction in the Muse chat on 2026-12-18 to enter every free-entry make.fun bounty, relayed through the folder queue by the Muse orchestrator session" \
  --redact-file ~/claude-queue/assets/makefun/redact.txt --no-warp-local \
  --out ~/claude-queue/artifacts/maze-shortest-path-187/bundle.tar.gz   # 先に --dry-run（--no-warp-local なし）で確認
```

- dry-run（01:30:33Z）: rc=0、sessions 3 本・instruction files 55。warning は 1 件だけで、Warp の検索が 20 秒で終わらず除外されたというもの。構築に Warp は使っていないので、本番では `--no-warp-local` を付けた
- 本番（01:31:10Z）: rc=0、`wrote bundle.tar.gz (988744 bytes, sha256 4709e1dafcf5e02d6545783419fb9d78e896cfec071acee11cc35f2a5cc543a8)`
- sessions 3 本: `--session` の 2 本（45 turns・7 turns、whole file）と、discovery で見つかった本セッション（`8375d1f6…`、26 turns）
- 自動除去: email 9、home path 1802、username 764、credential 34、`--redact` の個人情報 16
- run record: prompt（other, via …）、system prompt in-session、instruction files collected (55)、MCP none

## 7. kit check と引数なし採点経路（受け入れ基準 4）

```
HOME=/Users/apple/claude-queue NODE_USE_ENV_PROXY=1 <node v24.22.1> cli/makefun.mjs check --kit . \
  --repo ~/claude-queue/worktrees/187 --commit 106afac803a9e421383d455a4c71e4d42c33f775 \
  --transcripts ~/claude-queue/artifacts/maze-shortest-path-187/bundle.tar.gz
```

実行時刻 2026-12-21T01:31:18Z、rc=0。最終行: `17 passed, 0 failed, 5 skipped, 5 checked at submission` / `ok: every check run here passes; the rest are the site's at submission`

| 結果 | 項目 | 要旨 |
|---|---|---|
| pass | competition_open | 開始 2026-12-17T16:53:39Z と締切の間 |
| pass | snapshot | 4 files, 20,862 bytes |
| pass | license_osi | MIT |
| pass | entrypoint | main.py → python3.13 |
| skip | strategy_note | 求められていない |
| pass | repo_readme | badge 3 つと make.fun へのリンクあり |
| pass | entry_size | 20862 bytes ≤ 1 MiB |
| pass | entry_source | 4 files すべて source text |
| skip | committed_secret | `--dotenv` なし |
| pass | transcripts_present | 3 sessions |
| pass | transcripts_recorded | 3 sessions |
| pass | thinking_wellformed | 173 messages |
| pass | thinking_in_window | 226 timestamps が窓内 |
| skip | thinking_committed | check 時点では未署名（submit で署名） |
| pass | thinking_reproduces | 226/255 行（88.6%） |
| skip | thinking_on_task | task terms なし |
| pass | thinking_turns | 22 turns |
| pass | thinking_priced | 75 usage records |
| pass | thinking_revised | main.py を 6 messages が書いた |
| skip | thinking_fresh | GitHub repo のため beacon なし |
| pass | transcripts_run_record | run record が upload と一致 |
| pass | thinking_own_work | 226/255 行が agent 自身の記述 |
| at submission | repo_public / repo_owner / repo_created_after_open / commit_in_repo / duplicate_snapshot | サイト側で判定（§8 ですべて pass） |

### 引数なしで動かす採点経路（180 の DEBT）

kit check はファイルと transcripts を検査するだけで、プログラムを実行する項目はない。CLI の注記も「grading is grade-local's, not check's」と言っている。そこで次のように確かめた。

- `grade-local --driver docker`（`/input` `/output` をマウントする本番相当の経路）は、sandbox が Docker ソケットへの接続を拒否したため実行できなかった（`connect: operation not permitted`）。sandbox 設定は変えていない
- `grade-local --driver process` は `/input` をマウントせず `MAKEFUN_INPUT_DIR` を渡す方式で、RULES.txt に「an entry that opens /input itself scores 0 on that driver」とある。main.py は `/input` を直接開くので、この driver では本番の経路を再現できない。実行していない
- 代わりに、先端 `106afac…` の main.py（sha256 `ff1a13dc…f451`）を作業ディレクトリへ取り出し、次の 2 通りで kit の公開例 3 本（`ex1-brief`、`ex2-edges`、`p1-practice`）を `python3.13 -P -s`（ローカル 3.13.2）で実行した
  1. 引数あり（`main.py <in> <out>`）: 3 本とも `examples/reference/<id>.out` と `cmp` で一致
  2. 引数なし: 作業用コピーで、`'/input'` `'/input/'` `'/output/'` の 3 つの文字列リテラルだけを一時ディレクトリに置き換えた（`diff` で 3 行だけの差を確認）。入力ディレクトリに `<id>.in` を 1 本だけ置き、cwd を `/`、stdin を閉じて引数なしで実行した。3 本とも `<id>.out` という名前で出力され、reference と `cmp` で一致した（wall 0.01〜0.04 秒）
- 結論: 引数なしの分岐（`os.listdir` で唯一のファイルを取り、拡張子 `.in` を `.out` に替えて書く）は意図どおり動く。本番の `/input` マウントそのものはローカルで再現できていない。ただしサイトの dev 採点（公開例 3 本）がこの経路を通るので、失敗すれば `status --submission` に出る
- 置き換えたコピーは作業ディレクトリ内だけで使った。提出物（main.py）は変えていない

## 8. 署名つき submit（受け入れ基準 5）

```
HOME=/Users/apple/claude-queue NODE_USE_ENV_PROXY=1 <node v24.22.1> cli/makefun.mjs submit \
  --competition u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447 \
  --repo-url https://github.com/shin9898/maze-shortest-path \
  --commit 106afac803a9e421383d455a4c71e4d42c33f775 \
  --bundle ~/claude-queue/artifacts/maze-shortest-path-187/bundle.tar.gz --kit . \
  --keypair ~/claude-queue/.makefun/keypair.json
```

- 実行: 2026-12-21T01:31:31Z 開始 → 01:31:59Z 終了、rc=0、**1 回のみ**
- 出力（要旨。claim code などの本人専用の値は記載しない）:
  - `accepted (HTTP 202): submission 01a29639-cd2b-7176-887c-ac9db73d0856`
  - サイトが付けた名前: `Boreal Horizon JJTVN`
  - `signed by wallet BKDWMziEUADd8xBEzjwZsMdrt713DGhmMWRcSt7f5nz8, the entry's payout wallet`
  - receipt: `server_time 2026-12-21T01:31:40.192Z`、commit `106afac803a9e421383d455a4c71e4d42c33f775`
  - `This entry counts from round 3 of 3, the final at the deadline.`
  - `checked: entry 01a29639-cd2b-7176-887c-ac9db73d0856 passed its checks (stage checked)`
- 状態（01:32:02Z、読み取り専用の `status --submission` を 1 回実行）:
  - `checked, outcome not decided yet`（entry 1）。採点はキュー待ちで「do not resubmit」と表示された
  - サイト側 check: account_wallet、competition_open、quota、form、entry_signature、**repo_owner**（GitHub login shin9898）、repo_public、license_osi、repo_created_after_open（2026-12-20T02:51:30Z 作成）、commit_in_repo、duplicate_snapshot、sponsor_self_entry、entry_size、entry_source、committed_secret、security_audit、repo_readme、repo_about、transcripts_*、thinking_*（thinking_committed は bundle sha256 `4709e1da…43a8` が署名メッセージと一致）がすべて pass。skip は thinking_on_task と thinking_fresh の 2 件
  - repo_about の推奨: About の topics に `ai-agents`、`bounties` を足すとよい（pass 済み。推奨のみ）

| 項目 | 値 |
|---|---|
| submission id | `01a29639-cd2b-7176-887c-ac9db73d0856` |
| 提出時刻 | 2026-12-21T01:31:40.192Z（10:31 JST） |
| ステータス | checked（validity check 全 pass）、採点結果は未確定 |
| 結果の期限 | `result_due` 2027-01-12T18:00:00.000Z |

## 9. 引き継いだ DEBT の扱い

1. 184: 環境（Node v22.18.0 と proxy の非互換）→ §1 のとおり Cursor 同梱 v24.22.1 ＋ `NODE_USE_ENV_PROXY=1` で解消
2. 182・setup179: キー失効 → §3 のとおり有効（更新済み）
3. 180: 引数なし採点経路 → §7 のとおり、公開例 3 本で分岐を確かめた（Docker での本番相当の経路は sandbox で不可）
4. 180・182: `.makefun/owner.json` → §4 のとおり不要（repo_owner は GitHub login で pass）

## 10. 指示書との食い違い・気づき

- 指示書は「本チケットの kit check で採点経路を確かめる」としていたが、kit check はプログラムを実行しない。採点経路を確かめられるのは `grade-local` で、その docker driver は sandbox で使えず、process driver は `/input` を直接開く main.py には合わない。§7 の方法で代わりに確かめた
- Node は 186 と同じくアプリ同梱（Cursor）のものしか適格なものがなかった。キューの環境要件として固定しておくとよい
- サイトは本 entry を「round 3 of 3（締切の final）」から数えると表示した。dev 採点で失敗が出た場合は締切（23:00 JST）までなら修正版を出せるが、同じ版への 2 回目の提出は本チケットの範囲外なので、出していない

## 11. 秘密情報の扱い

credentials と keypair.json は `ls -la` で存在・mode・サイズ・更新時刻を見ただけで、読み取り・出力・コピーはしていない。CLI にはパス（`HOME` と `--keypair`）だけを渡した。本レポートに API キー・鍵・claim code の値と、redact.txt の中身は含めていない。64 桁の hex は sha256、40 桁の hex はコミット SHA、base58 の文字列は公開の wallet・escrow アドレス。
