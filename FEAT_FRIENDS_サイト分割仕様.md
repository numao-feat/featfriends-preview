# FEAT FRIENDS サイト分割仕様（WIX HTML埋め込み版）

元にするデザイン：Claudeで作ったサイト更新案（1ページ版）
公開先：WIX（company.kurogo.studio）。各ページに「HTML埋め込み」を1つずつ貼る。

## ページ構成とURL

WIXの「サイトの階層」で、featfriends を親ページにして、4ページを子ページにする。

| ページ | URL | 中身 |
|---|---|---|
| Home | /featfriends | KV、最新リリース、最新ニュース、Aboutへの導線、SNS |
| About | /featfriends/about | レーベル紹介文、ビジュアル、製作陣3人 |
| Release | /featfriends/release | FF-01〜FF-04の全リリース |
| News | /featfriends/news | お知らせ一覧 |
| Contact | /featfriends/contact | 問い合わせ |

## 全ページ共通

- **ヘッダー**：ロゴ（FEAT FRIENDS / Music Label）、メニュー（Home・About・Release・News・Contact）、Followボタン。今いるページのメニューを目立たせる。
- **フッター**：「FOLLOW THE SIGNAL.」の大きな文字、SNS（X・Instagram・TikTok・YouTube・BOOTH）、© 2026 KUROGO Inc.
- **リンク**：すべて完全なURL（https://company.kurogo.studio/featfriends/...）で書き、`target="_top"` を付ける。付けないと、埋め込みの枠の中だけでページが切り替わる。
- **画像**：WIXのメディアにアップし、そのURL（static.wixstatic.com/...）に置き換える。同じフォルダのファイルを読む書き方は使えない。
- **見た目**：今のデザインのまま（夜のコンクリート、ライム #C6F73B、ブルー #1F2FE6、ピンク #EE3BD6、Archivoの横長の太字）。
- **データ**：リリースとニュースは1つのファイルにまとめる。そこから5ページ分の埋め込みHTMLを書き出す形にして、更新は1か所で済むようにする。

## 各ページ

### Home（/featfriends）
1. **KV**：壁の写真＋標識＋「FOLLOW THE SIGNAL.」。今のレイアウトとブレイクポイントのまま。日付つきのライムの帯も残す。
2. **最新リリース**：新しい2曲をジャケット大きめで。「Releaseをすべて見る」ボタン。
3. **最新ニュース**：3件。「Newsをすべて見る」ボタン。
4. **About導線**：紹介文の冒頭2行と、2人のポスタービジュアル。「Aboutを見る」ボタン。

### About（/featfriends/about）
1. 見出し「Our Label / レーベルについて」
2. 紹介文（今の3段落）
3. 2人のポスタービジュアル
4. **製作陣（Producers）**：ページの下部に3人を並べる。写真、名前、役割、紹介文、タグ。
   - Numao Yuto：Executive producer
   - Kijibato：Sound producer
   - Alicemetix：Sound director（作曲とアーティストとのコラボレーション。映像・デザインの記載はしない）

### Release（/featfriends/release）
- FF-04 → FF-01 の新しい順に、ジャケット・曲名・配信日・参加クリエイター・タグ。
  - FF-04「わかんないよ〜」2027.01.20 配信予定：Kijibato / ハマダコウキ / 現実みろ
  - FF-03「我愛你」2026.11.11：Numao Yuto / Plastic Fruits / sayu
  - FF-02「もっとギュッとしててね」2026.10.07：Numao Yuto / Ganba / 覆水
  - FF-01「気づいてよビーーーム!!!」2026.09（正確な日付は確認中）：Kijibato / 瀬名航 / ねんね
- 各曲に配信リンク（Spotify・Apple Music など）を付けられる枠を用意する。URLは別途用意。

### News（/featfriends/news）
- 新しい順の一覧。日付、タイトル、タグ（Release / Event / Store / Renewal）、サムネイル。
- タグで絞り込めるとよい。

### Contact（/featfriends/contact）
- 埋め込みの枠の中のフォームは送信先が作れないため、**フォームはWIXの標準フォームを使う**。
- 埋め込みはヘッダー・見出し・説明文・フッターだけにし、その間にWIXのフォームを置く。
- 問い合わせの種類の例：お仕事の依頼、楽曲の利用、取材、その他。

## WIXで気をつけること

- **埋め込みの高さ**：WIXのHTML埋め込みは、編集画面で決めた固定の高さになる。ページの長さに合わせて高さを設定しないと、ページの中にもう1本スクロールが出る。パソコン用とスマホ用で別々に設定する。
- **スクロールの動き**：埋め込みの中のスクロール演出（GSAP・Lenis）は、枠の中のスクロールで動く。WIXのページ全体のスクロールとは連動しないので、長いページでは演出を控えめにする。
- **検索**：埋め込みの中の文章は検索に拾われにくい。各ページのタイトルと説明文は、WIXのSEO設定に入れる。

## Claude Codeで進める順番

1. このファイルと、今の1ページ版のHTML・画像を1つのフォルダに入れる。
2. 共通部分（ヘッダー・フッター・スタイル）とデータを分け、5ページを書き出す仕組みを作る。
3. 5ページを作り、パソコンで表示を確認する。
4. 画像をWIXにアップし、URLを置き換えて書き出す。
5. WIXでページを作って親子を設定し、HTMLを貼って高さを調整する。
