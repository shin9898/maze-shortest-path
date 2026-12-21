# maze-shortest-path 署名つき提出（184）

- slug: `u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447`
- 報酬 $2.01、締切 2026-12-21 23:00 JST、entry_fee null（指示書の記載。requirements はゲート停止のため取得していない）
- ブランチ: `maint/maze-shortest-path-submit-184`

## 結論: 判定不能のため submit 0 回（キー更新待ち扱い）

キー有効性ゲートの結果は **判定不能**。指示書の冒頭条件と手順3に従い、submit は実行していない（submit 0 回、submission id なし）。再試行・register・対話的 login もしていない。この版への提出枠は未使用のまま残っている。

判定不能の原因はキーではなく実行環境である。183（bulk-iban-validator）と同じく、kit CLI は make.fun との通信で止まった。このセッションの sandbox は通信を proxy（`127.0.0.1:<port>`）経由に制限している。マシンの Node は v22.18.0 だけで、この版は環境変数の proxy を使えない。CLI のエラー文は Node 22.21.0 / 24.0.0 以上と `NODE_USE_ENV_PROXY=1` を求めている。本人がキーを再更新しても、この状態は解消しない見込み。

| 段階 | 結果 |
|---|---|
| 0. gh auth / 資格情報の存在確認 | OK（`shin9898`、credentials あり） |
| 1. キー有効性ゲート | **判定不能**（rc=1。CLI が make.fun に届かない） |
| 2. 提出対象コミット（参考記録） | `106afac803a9e421383d455a4c71e4d42c33f775`（origin に存在） |
| 3. repo_owner / `.makefun/owner.json` の確認 | 未確認（ゲート停止） |
| 4. requirements / kit 再取得・bundle_sha256 照合 | 未実行（ゲート停止） |
| 5. bundle（R11 レシピ）・kit check・引数なし採点経路 | 未実行（ゲート停止） |
| 6. submit | **0 回** |

## 1. gh auth と資格情報の存在確認（値は読んでいない）

- `/usr/local/bin/gh auth status` → `Logged in to github.com account shin9898 (keyring)`、Active account: true
- `ls -la ~/claude-queue/.makefun/` で存在・mode・サイズ・更新時刻だけを確認した。中身は開いていない。

| ファイル | mode | bytes | 更新時刻 |
|---|---|---|---|
| `~/claude-queue/.makefun/credentials` | 600 | 531 | Dec 21 09:02 |
| `~/claude-queue/.makefun/keypair.json` | 600 | 225 | Dec 4 15:53 |

credentials の更新時刻は、本人の「2026-12-21 09:02 JST に更新完了」という連絡と一致する。

## 2. キー有効性ゲート（受け入れ基準 2）

- 判定時刻: 2026-12-21T00:07:23Z（09:07 JST）
- 判定方法: kit CLI の読み取り専用コマンド `status --competition <slug>`（quota と提出一覧の取得のみ。書き込み・署名はしない）。`HOME=/Users/apple/claude-queue` を付け、CLI に `~/claude-queue/.makefun/credentials` を読ませた。キーの値は扱っていない
- CLI: 本バウンティ向け kit（180 が取得したもの）の `cli/makefun.mjs`（sha256 `cf0957cd6c0a7d182209b0933588e993eeb40fa9ee0c9f610a545827eac1a552`）。パス: `~/claude-queue/artifacts/maze-shortest-path-180/kit/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447-kit/`
- コマンド（kit ディレクトリから）: `HOME=/Users/apple/claude-queue node cli/makefun.mjs status --competition u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447`
- 結果: **判定不能**（rc=1）
- 出力（node の ExperimentalWarning を除く全文。キーの値は含まれていない）:

> makefun status: cannot reach https://make.fun/api/competitions/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/quota: fetch failed (getaddrinfo ENOTFOUND make.fun); the environment names a proxy (127.0.0.1:61532), which Node v22.18.0 does not take: upgrade to Node 22.21.0 or 24.0.0 or newer, then run with NODE_USE_ENV_PROXY=1

182 では同じコマンドが通信前に「expired at 2026-12-17T06:03:46.818Z」で止まっていた。今回は失効メッセージが出ずに通信段階まで進んだので、保存済みキーの期限はローカルの記録上は切れていない。ただしサーバー側でキーが有効かは確かめられていないため、「有効」ではなく「判定不能」とした。

`which -a node` で見つかる Node は `/usr/local/bin/node`（v22.18.0）だけ。Node の入れ替えや proxy agent の差し込みで通信を通すのは「別経路で回避しない」「sandbox 設定を変更しない」に当たるため、していない。

## 3. 提出対象（受け入れ基準 1、参考記録）

ゲートで停止したが、基準1の記録のため読み取り専用の確認だけ行った（182 の DEBT にある手順順序のずれは、この参考記録に限る）。

- ブランチ: `maint/maze-shortest-path-build-180`
- `git ls-remote origin refs/heads/maint/maze-shortest-path-build-180` → `106afac803a9e421383d455a4c71e4d42c33f775`（origin に存在。2026-12-21 09:07 JST 確認）
- 先端: `106afac803a9e421383d455a4c71e4d42c33f775`（docs: finalize build report for ticket 180）
- 親: `4bd0cdfa7b5a06295c4ba1395fea25dcf3e4f3c8`（perf: switch main.py to bidirectional scalar BFS on a padded bytearray）= 180 結果ファイルの構築コミット `4bd0cdf…`
- 182 の記録から先端は動いていない。submit 時は先端 `106afac…` で bundle と kit check を行うこと

## 4. 実行しなかった段階と引き継ぎ

| 段階 | 状態 | 理由 |
|---|---|---|
| repo_owner 確認（`shin9898` と make.fun アカウントの GitHub login の一致、`.makefun/owner.json` の要否） | 未確認 | ゲート判定不能で停止。make.fun 側のアカウント情報は CLI 経由でしか取れず、同じエラーで止まる |
| requirements 確認・kit 再取得・bundle_sha256 照合（基準 3） | 未実行 | 同上 |
| bundle 作成（R11 レシピ）・kit check・引数なし採点経路の確認（基準 4） | 未実行 | 同上 |
| 署名つき submit（基準 5） | **0 回** | 判定不能のときの submit は禁止事項 |

再投入する場合の前提:

1. **実行環境の手当てが必要**。bundle・check・submit も同じ CLI が make.fun と通信するので、今の環境では status 以外も同じエラーで止まる見込み。次のどちらかが要る（本人か統括の判断。このセッションでは変えていない）
   - Node を 22.21.0 以上（または 24.0.0 以上）にし、`NODE_USE_ENV_PROXY=1` を付けて実行する
   - sandbox の外で CLI を実行する
2. 締切は 2026-12-21 23:00 JST。これを過ぎたら提出しない
3. 最初に §2 と同じ `status --competition <slug>` を流してキーの有効性を確かめ、続けて repo_owner を確かめる
4. 提出対象は §3 の先端 `106afac803a9e421383d455a4c71e4d42c33f775`。再投入時に origin で先端が変わっていないか確かめ直す
5. 180 の DEBT（引数なし採点経路 `/input` → `/output/<id>.out` の確認、`.makefun/owner.json` の要否）は未検証のまま引き継ぐ

## 5. 指示書との食い違い

- 指示書は「失効・判定不能なら『キー更新待ち』」と定めているが、今回の判定不能の原因はキーではなく Node のバージョンと sandbox proxy の組み合わせ。記録上は規則どおりキー更新待ちの扱いにしたが、本人がキーを更新しても解決しない。
- 指示書の前提「sandbox 許可リストに make.fun 追加済み」は満たされているが（proxy が名前を出している）、Node v22.18.0 がその proxy を使えないため、許可リストだけでは CLI が届かない。183 の DEBT（Node と proxy の非互換をキュー全体の環境要件に書く）はまだ反映されていない。

## 6. 秘密情報の扱い

credentials と keypair.json は `ls -la` で存在・mode・サイズ・更新時刻を見ただけで、読み取り・出力・コピーはしていない。本レポートに API キーや鍵の値は含まない。64 桁の hex は sha256、40 桁の hex はコミット SHA。
