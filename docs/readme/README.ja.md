<div align="center">

<a href="https://shisei.indaloop.app/ja/"><img src="../logo.svg" width="72" alt="Shisei"></a>

# Shisei 姿勢

**無料（CC0）の素体ポーズ集。4 シリーズ 280 ポーズ × 5 アングルの線画（ほとんどのアングルはクレイ・深度・法線マップ付き）を、Nano Banana・ChatGPT・ComfyUI・Midjourney など画像生成 AI のポーズ指定にそのまま使えます。**

[English](../../README.md) · [简体中文](README.zh-CN.md) · 日本語 · [한국어](README.ko.md)

**[ギャラリーを開く](https://shisei.indaloop.app/ja/) · [線画をダウンロード（36.5 MB）](https://github.com/wquguru/shisei/releases/download/v0.4.1/shisei-all-v0.4.1.zip) · [ほかのダウンロード](#ダウンロード)**

[![Poses](https://img.shields.io/badge/ポーズ-280-15171A?style=flat-square)](../../data/catalog.json)
[![Line art](https://img.shields.io/badge/線画-1212%20QC%20passed-1A5CC8?style=flat-square)](../GENERATION.md)
[![Maps](https://img.shields.io/badge/クレイ·深度·法線-944-4A4A4A?style=flat-square)](../GENERATION.md)
[![Photos](https://img.shields.io/badge/実写-89-5B616A?style=flat-square)](../GENERATION.md)
[![Languages](https://img.shields.io/badge/名称-ja%20·%20zh%20·%20en%20·%20ko-0aa06e?style=flat-square)](../../data/catalog.csv)
[![Dependencies](https://img.shields.io/badge/ランタイム依存-0-E07A52?style=flat-square)](../../web)
[![Images](https://img.shields.io/badge/images-CC0--1.0-blue?style=flat-square)](../../LICENSE-images)
[![Code](https://img.shields.io/badge/code-Apache--2.0-blue?style=flat-square)](../../LICENSE)

</div>

---

> **ご注意：**全身・セクシーとふたりのシリーズは、やや性的な成人向けポーズ参考です（素体、露出の描写なし）。プレビューや検索用ページには出さず、ギャラリーでは初期状態でぼかしてあり、1 枚ずつタップするかスイッチを入れると見られます。

[![Shisei ギャラリー：カテゴリ色のタイルの線画に、クレイ・深度・法線マップが混ざって流れるトップ画面](../screenshot.png)](https://shisei.indaloop.app/ja/)

Shisei は自作のポーズ参照ライブラリです。すべてのポーズは顔なしの素体で、正面・斜め・横・上から・下からの五つのアングルで描いています。必要なカメラ位置の一枚をそのまま画像モデルに渡せます。ポーズ名とカテゴリは日本語・中国語・英語・韓国語の四か国語です。

画像はすべて本プロジェクトのオリジナルです。

## 収録内容

| シリーズ | 表示ポーズ | 品質チェック合格 | サイトでの扱い |
|---|---:|---:|---|
| 全身・標準（`std`、P###） | 71 / 73 | 300 / 365 | 表示 |
| 上半身（`upper`、U###） | 80 / 80 | 359 / 400 | 表示 |
| 全身・セクシー（`sexy`、S###） | 80 / 80 | 352 / 400 | ぼかし（タップかスイッチで表示） |
| ふたり（`duo`、D###） | 49 / 55 | 201 / 275 | ぼかし（タップかスイッチで表示） |

`suggestive` のポーズ（全身・セクシー、ふたり、上半身のセクシー系・胸元強調系）はギャラリーで初期状態ぼかし表示で、トップのスクロール、ポーズページ、シェアカード、sitemap には入りません。1 枚ずつタップで表示でき、スイッチひとつでまとめて表示できます。

- **すべてのアングルを品質チェック**しています（[docs/qc/](../qc/README.md)）。乳首の印、顔や髪、衣服、背景、崩れた構造、違うアングル、未成年に見える人物、名前と違うポーズのものは `images/` と catalog から外し、理由を `data/qc.json` に残しています。
- 元の絵が 2 アングル以下、または名前と違うポーズだった 43 セットは、別の生成元で描き直しました（catalog の `source: digi`。少し違うマネキンで、俯瞰・あおりの角度は控えめ。セット単位で差し替え、混在はさせません）。P038 と P052 は名前と絵が合わないため非表示のままです。
- 生成できなかったアングルは、崩れた絵で埋めずに空けています。
- **実写 89 枚**（std の P001–P022 と P050。P019・P020・P022 は旧い絵のポーズなので外しています）。線画と同じく品質チェック済みです。AI 生成の成人で、実在の人物ではありません。
- **クレイ・深度・法線マップ**：線画 944 アングル（270 セット）ぶん。線画から作り、ピクセル単位で重なります。クレイは立体感と陰影のあるグレーのマネキン、深度と法線は ControlNet 用です。線画と同じく品質チェック済みで、拡大表示で切り替えられます。
- `data/catalog.json` / `catalog.csv`：シリーズ、レーティング、4 言語の分類と名前、std の英語ポーズ説明、アングルごとのファイル、空欄の理由。

## 使い方

画像生成ツールのポーズ参照や構図参照に、アングルを一枚アップロードします。同じポーズの複数アングルを続けて使うと、人物のポーズが安定します。顔・服装・背景はプロンプトや別の参照画像で指定してください。

| サイズ | 場所 | 寸法 | 1 枚あたり |
|---|---|---|---|
| `w300` | `images/*/w300/` | 幅 300 px | 約 7 KB |
| `w600` | `images/*/w600/` | 600 × 800 | 約 17 KB |
| `w900` | `images/*/w900/` | 900 × 1200 | 約 29 KB |
| 原寸 | [原寸の zip](#ダウンロード) | 1344 × 1792（実写 1120 × 2240、描き直したセット 900 × 1200） | 約 100 KB |

リポジトリには Web 用の 3 サイズを置いています（ポーズは線画・実写・クレイ・深度・法線で約 145 MB、ほかに衣装ライブラリが約 150 MB）。ほとんどの人は zip だけで十分です。原寸とまとめた zip は [Releases](https://github.com/wquguru/shisei/releases) ページにあります。

### ダウンロード

v0.4.1。ギャラリーのダウンロードパネルと同じファイルです。原寸以外はどれも品質チェックを通ったアングルの 900 px 版で、LICENSE、LICENSE-images、NOTICE 入り。各 zip の隣に `.sha256` があります。ほとんどの人は線画だけで十分です。クレイ・深度・法線は元から 900 px なので原寸版はありません。

| zip | 内容 | セット | 画像 | サイズ |
|---|---|---:|---:|---:|
| [線画・全シリーズ](https://github.com/wquguru/shisei/releases/download/v0.4.1/shisei-all-v0.4.1.zip)（おすすめ） | 線画 + 実写 | 280 | 1301 | 36.5 MB |
| [全形式・全シリーズ](https://github.com/wquguru/shisei/releases/download/v0.4.1/shisei-complete-v0.4.1.zip) | 線画、実写、クレイ、深度、法線 | 280 | 4133 | 69.0 MB |
| [クレイ・全シリーズ](https://github.com/wquguru/shisei/releases/download/v0.4.1/shisei-clay-v0.4.1.zip) | クレイ | 270 | 944 | 9.2 MB |
| [深度・全シリーズ](https://github.com/wquguru/shisei/releases/download/v0.4.1/shisei-depth-v0.4.1.zip) | 深度マップ（ControlNet Depth 用） | 270 | 944 | 7.1 MB |
| [法線・全シリーズ](https://github.com/wquguru/shisei/releases/download/v0.4.1/shisei-normal-v0.4.1.zip) | 法線マップ（ControlNet Normal 用） | 270 | 944 | 16.2 MB |
| [全身・標準](https://github.com/wquguru/shisei/releases/download/v0.4.1/shisei-std-v0.4.1.zip) | 線画 + 実写 | 71 | 389 | 9.4 MB |
| [上半身](https://github.com/wquguru/shisei/releases/download/v0.4.1/shisei-upper-v0.4.1.zip) | 線画 | 80 | 359 | 10.0 MB |
| [全身・セクシー](https://github.com/wquguru/shisei/releases/download/v0.4.1/shisei-sexy-v0.4.1.zip)（やや性的） | 線画 | 80 | 352 | 9.3 MB |
| [ふたり](https://github.com/wquguru/shisei/releases/download/v0.4.1/shisei-duo-v0.4.1.zip)（やや性的） | 線画 | 49 | 201 | 7.7 MB |
| [原寸](https://github.com/wquguru/shisei/releases/download/v0.4.1/shisei-original-v0.4.1.zip) | 線画 + 実写、原寸 | 280 | 1301 | 152.3 MB |

## ギャラリー

`web/` はカタログから生成する依存ゼロの静的ギャラリーです。シリーズタブ（シリーズを選ぶと分類で絞り込み）、アングル絞り込み、線画 / 実写の切り替え、ポーズ単位・一枚単位の表示、セクシー系のぼかしを外すスイッチ、キーボードとスワイプで操作でき線画 / 実写 / 比較を切り替えられるライトボックス、ポーズごとのページ、四か国語の UI、ダークモードに対応しています。仕様は [DESIGN.md](../DESIGN.md) にあります。

```bash
python3 tools/build_site.py --link-images      # site/ を生成（画像はシンボリックリンクで高速プレビュー）
python3 -m http.server 8000 -d site            # http://localhost:8000
python3 -I tools/build_site.py --public --site https://shisei.indaloop.app --media https://shisei-media.indaloop.app/
  # デプロイ用ビルド：ページとシェアカードは site/、画像は site-media/
python3 -I tools/sync_media.py                 # site-media/ を画像ホスト（R2）へアップロード
```

ディープリンクでライトボックスを直接開けます：`#P001-diag`、`#P001-diag-photo`、`#P001-diag-compare`。絞り込み条件はクエリ文字列に入ります（`?lang=ja&series=std&cat=5&angle=1&src=photo`）。

## 構成

```
data/       catalog.json、catalog.csv — 唯一のデータソース
images/     line/ と photo/、それぞれ w300/、w600/、w900/
web/        静的ギャラリーのソース（index.html、app.js、app.css、i18n.js、common.js、changelog.yaml）
tools/      build_images.py、build_site.py、verify.py、import_series.py、qc_merge.py、review_sheets.py、pack_release.py ほか
docs/       DESIGN、DECISIONS、GENERATION、LICENSING、各言語の README、ロゴ、スクリーンショット
```

カタログと画像が一致しているか確認するには：

```bash
python3 tools/verify.py
```

コントリビュート歓迎です。まず **[CONTRIBUTING.md](../../CONTRIBUTING.md)** をお読みください（コーディングエージェントは **[AGENTS.md](../../AGENTS.md)** にも従います）。セキュリティの問題は [SECURITY.md](../../SECURITY.md) の手順で非公開でご報告ください。

## 状況とロードマップ

現在 **v0.4.0**。4 シリーズ 280 ポーズで、カタログは安定しており ID は変わりません。リリースノートは [CHANGELOG.md](../../CHANGELOG.md)、未決事項は [DECISIONS.md](../DECISIONS.md) にあります。

| マイルストーン | 状況 |
|---|---|
| 標準 73 ポーズ × 5 アングル、カタログ、Web 用サイズ、検証 | ✅ v0.1.0 |
| 上半身・セクシー・ふたりのシリーズ、アングルごとの品質チェック | ✅ v0.2.0 |
| 実写を品質チェック後に公開（D-03） | ✅ 公開 |
| 公開ギャラリー [shisei.indaloop.app](https://shisei.indaloop.app/ja/)（Cloudflare Pages） | ✅ 公開中 |
| アングルが少ない・別のポーズだった 43 セットをセット単位で描き直し（D-09） | ✅ v0.3.0 |
| 944 アングルのクレイ・深度・法線マップ（線画と位置合わせ） | ✅ v0.4.0 |
| P038・P052：絵が別のポーズ | ☐ 未解決 |
| P062 の下からのアングル | ☐ 未解決 |

## 謝辞

ギャラリーでは [Inter Tight](https://fonts.google.com/specimen/Inter+Tight)、[Noto Sans SC](https://fonts.google.com/noto/specimen/Noto+Sans+SC)、[JetBrains Mono](https://www.jetbrains.com/lp/mono/)（SIL OFL 1.1、Google Fonts で配信）を使っています。README のバッジは [shields.io](https://shields.io) です。ライセンスの方針は [LICENSING.md](../LICENSING.md) にあります。

ポーズの一覧（収録するポーズ、番号 `orig_id`、名前、分類）は [ギア (@giaaibusi)](https://x.com/giaaibusi) さんの [ai-pose-gallery](https://ai-pose-gallery.pages.dev/) の公開カタログに沿っています。中国語・英語・韓国語の名前はその翻訳です。ありがとうございます。借りているのは一覧だけで、画像はすべて本プロジェクトで作ったものです。Shisei は原作者とは関係がなく、原作者の承認も受けていません。

## 注意事項

画像はすべて本プロジェクトのために作ったもので、他のポーズ集からのコピー・トレース・派生ではありません。人物は素体または AI 生成の成人で、実在の人物ではありません。実在の人物や未成年を表す用途、露骨な表現には使わないでください。画像のメタデータは削除済みです。

## ライセンス

- **画像**（`images/` と Release の zip）と `data/` の本プロジェクト独自のデータは [CC0 1.0](../../LICENSE-images) で権利を放棄しています。商用を含めて自由に利用・改変・再配布でき、クレジットも不要です。
- **コードとドキュメント**は [Apache License 2.0](../../LICENSE) です。
- **ポーズの一覧**（選定、番号、名前、分類）は ai-pose-gallery のカタログに由来し、出典の明記のみで、上の二つのライセンスの対象外です。[NOTICE](../../NOTICE) を参照してください。

ポーズ参照として使って生成した画像には、追加の条件はありません。
