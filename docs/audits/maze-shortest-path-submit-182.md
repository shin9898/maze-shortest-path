# maze-shortest-path 署名つき提出（チケット182）レポート

## 結論

**キー更新待ち（待機報告）。submit は 0 回。** make.fun APIキーが失効したままなので、キー有効性ゲートで止めた。submission id はない。

- 対象 slug: `u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447`（報酬 $2.01、entry_fee null）
- 締切: 2026-12-21 23:00 JST（判定時点 2026-12-20 12:11 JST では締切前）

## 段階記録

| # | 段階 | 結果 |
|---|---|---|
| 1 | レポート初期版のコミット | 済（`337eabd`） |
| 2 | 資格情報ファイルの存在確認 | `~/claude-queue/.makefun/credentials` は存在する（権限 0600、更新日 2026-11-29）。中身は開いていない |
| 3 | キー有効性ゲート | **失効**。submit を実行せずに終了した |
| 4 | 提出対象の SHA 確認（読み取りのみ） | 記録済み（下記）。repo_owner の確認は未実施 |
| 5〜8 | requirements 確認・kit 再取得・bundle・kit check・submit | **未実施**（ゲートで停止したため） |

### 3. キー有効性ゲート

- 判定方法: 読み取り専用の `makefun status --competition <slug>` を使った（署名も書き込みもしない）。169 と同じ方法で、`HOME=/Users/apple/claude-queue` を指定し、CLI は 180 の kit 同梱版（`artifacts/maze-shortest-path-180/kit/.../cli/makefun.mjs`）を使った
- 実行時刻: 2026-12-20 12:11:16 JST
- 結果: **失効**（rc=2）
- エラー原文（キーの値は含まれない）:

```
makefun status: the API key stored for https://make.fun (wallet 6RtmsjKh9DBk7KTeT21gc5xiVPXetKQwBZCAoEYoNnzc) expired at 2026-12-17T06:03:46.818Z: run register --keypair <file> again, or login if it came from a person's account
```

- 対応: CLI は register / login を勧めているが、どちらも範囲外なので実行していない。再試行もしていない。submit は 0 回で、本人がキーを更新するのを待つ。

### 4. 提出対象（次の提出チケットへの引き継ぎ用）

- ブランチ: `maint/maze-shortest-path-build-180`
- origin の先端 SHA: `106afac803a9e421383d455a4c71e4d42c33f775`（`git ls-remote origin` で origin にあることを確認）
  - 親は構築コミット `4bd0cdfa7b5a06295c4ba1395fea25dcf3e4f3c8`。先端の変更は「docs: finalize build report for ticket 180」（レポート最終化コミット）
  - 指示書のとおり、bundle と kit check は先端 `106afac…` でやり直す必要がある
- `gh auth status`: github.com のアカウント `shin9898` でログイン済み

## 未完了のまま引き継ぐ項目

キーが更新されたあとの提出チケットで扱う:

1. requirements の受付状態・締切・entry_fee の確認、kit の再取得、bundle_sha256 の照合（180 の時点では `0a4a48ff…5a23` で一致していた）
2. 正典R11レシピで先端 `106afac…` の bundle を作る（`--prompt-origin other` と `--prompt-via` を指定）
3. kit check の全項目 pass を確かめる。repo_owner 項目と、引数なしで動かす採点経路（`/input`→`/output/<id>.out`）の確認もここで行う（180 から持ち越した DEBT）
4. `.makefun/owner.json` が要るかどうか（`shin9898` が make.fun アカウントの GitHub login と一致するか）は未確認のまま
5. 締切は 2026-12-21 23:00 JST。キーの更新がこれより遅れると、この版には提出できない

## 秘密情報の扱い

資格情報ファイルと keypair は存在を確かめただけで、中身は読んでいない。このレポートに載せたのは CLI のエラー原文に出た公開のウォレットアドレスと期限だけで、APIキーの値は含まない。
