# FEAT FRIENDS サイト（WIX埋め込み用・5ページ）

元：`index.html`（1ページ版）／仕様：`FEAT_FRIENDS_サイト分割仕様.md`

## フォルダ

| 場所 | 中身 |
|---|---|
| `src/data.json` | **更新するのはここだけ**。リリース・ニュース・製作陣・紹介文（改行位置つき）・SNS・問い合わせの種類 |
| `assets.json` | 画像ファイル名 → WIXにアップした画像のURL |
| `src/site.css` `src/pages.css` | 見た目（共通／ページごと） |
| `src/site.js` `src/home.js` `src/news.js` | 動き（共通／KV／ニュースの絞り込み） |
| `build.py` | 書き出し。`python3 build.py` |
| `dist/preview/` | パソコンで確認する版。`check.html` でWIXと同じ「枠の中でスクロールしない」状態と高さを確認できる |
| `dist/wix/` | **WIXに貼る版** |

## 更新のしかた

1. `src/data.json` を直す（リリースとニュースは上から新しい順。その順のまま表示される）
2. `python3 build.py`
3. `dist/wix/` の該当ページのHTMLを、WIXの埋め込みに貼り直す（Homeは最新リリース2曲・最新ニュース3件も出しているので、Homeも貼り直す）

配信リンクは各リリースの `links` の `url` に入れる。製作陣のXは `producers` の `x` に入れる（空ならボタンは出ない）。URLが1つもない曲は「配信リンクは準備中です」と出る。

## 仮サイト（GitHub Pages）

https://numao-feat.github.io/featfriends-preview/ （リポジトリ：numao-feat/featfriends-preview、Public。検索エンジンには載らない設定）

更新するときは、`python3 build.py` のあと次を実行する（1〜2分で反映）。

```bash
git add -A && git commit -m "更新" && git push
```

## 確認のしかた

```bash
cd ~/Downloads/ffpack && python3 -m http.server 8765
```

ブラウザで `http://localhost:8765/dist/preview/check.html` を開く。ページと幅を切り替えると、その幅での中身の高さ（＝WIXで設定する高さ）が出る。

## WIXでの作業

1. **画像**：11枚をWIXのメディアにアップし、URLを `assets.json` に入れて `python3 build.py`。空のURLが残っていると警告が出る。
2. **ページ**：「サイトの階層」で featfriends を親にして、About・Release・News・Contact を子ページにする（URLが /featfriends/about などになるように）。
3. **貼る**：各ページに「HTML埋め込み（コード）」を1つ置き、`dist/wix/` のHTMLを貼る。

   | ページ | 貼るファイル |
   |---|---|
   | /featfriends | `home.html` |
   | /featfriends/about | `about.html` |
   | /featfriends/release | `release.html` |
   | /featfriends/news | `news.html` |
   | /featfriends/contact | 上に `contact-1-top.html`、その下にWIXの標準フォーム、さらに下に `contact-2-footer.html` |

4. **高さ**：PC用とスマホ用で別々に設定する。目安（2026-12-16 時点の内容で測った値）：

   | ファイル | PC（幅1280） | スマホ（幅375） |
   |---|---|---|
   | home.html | 3473 | 4400 |
   | about.html | 2390 | 3473 |
   | release.html | 3304 | 3815 |
   | news.html | 2530 | 2431 |
   | contact-1-top.html | 614 | 552 |
   | contact-2-footer.html | 686 | 812 |

   レイアウトは幅に合わせて伸び縮みするので、**埋め込みの幅を変えると高さも変わる**。WIXで埋め込みの幅を決めたら、`check.html` にその幅を入れて測り直す。中身を更新したときも測り直す。
5. **SEO**：埋め込みの中の文章は検索に拾われにくいので、各ページのSEO設定に入れる。

   | ページ | タイトル | 説明文（例） |
   |---|---|---|
   | Home | FEAT FRIENDS｜Music Label | 未知の音楽やクリエイティビティを発信し、新しい出会いを生み出す音楽レーベル。最新リリースとニュース。 |
   | About | About｜FEAT FRIENDS | FEAT FRIENDSについて。レーベルの紹介と、製作陣（Numao Yuto・Kijibato・Alicemetix）。 |
   | Release | Release｜FEAT FRIENDS | FEAT FRIENDSのリリース一覧。FF-01〜FF-04の配信日・参加クリエイター・配信リンク。 |
   | News | News｜FEAT FRIENDS | リリース、イベント、ストアなど、FEAT FRIENDSのお知らせ。 |
   | Contact | Contact｜FEAT FRIENDS | お仕事の依頼、楽曲の利用、取材など、FEAT FRIENDSへのお問い合わせ。 |

6. **Contactのフォーム**：項目の例は「お名前・メール・問い合わせの種類（お仕事の依頼／楽曲の利用／取材／その他）・内容」。背景色は #0C131E 付近、文字とボタンはライム #C6F73B に合わせると埋め込みとなじむ。

## 1ページ版から変えたところ（埋め込みで動かないため）

- **ヘッダー**：白を薄く乗せて後ろをぼかす半透明のバー。画面上に固定はせず、枠の上端に置いた（枠の中ではスクロールしないため）。今いるページのメニューはライム色＋下線。Followボタンはなし。
- **KVの縦長レイアウト**：元は画面の縦横比で切り替えていたが、埋め込みの枠は縦に長いので、**幅860px以下**で切り替えるようにした。KVの高さも画面の高さ（vh）ではなく幅から決めている。
- **スクロール演出**：GSAP・Lenis、オープニングの円、パネルが重なる演出、スクロールに合わせて動く文字はやめた。見出しの文字が跳ねる、カードがせり上がる、写真が開く、は残している（WIXのページのスクロールでも動く）。
- **KVの下端**：流れる帯をやめ、半透明のバーで最新ニュース4件を5秒ごとに切り替えて見せる（`data.json` のニュースの上から4件）。
- **書体**：英字はすべて Space Grotesk（KV・ロゴ・フッターの流れる文字は太字）、和文は Zen Kaku Gothic New。
- **フッターの「FOLLOW THE SIGNAL.」**：スクロール連動の代わりに、帯のように流れ続ける。「ページの先頭へ」は埋め込みからは動かせないので外した。
- **リンク**：サイト内は完全なURL＋`target="_top"`。SNSや配信サービスなど外部へのリンクは新しいタブ（`target="_blank"`）で開く。
- **ニュースの並び**：日付の新しい順にしたため、M3（2027.04.25）がいちばん上になっている。告知した日の順にしたい場合は `data.json` の並びを変えるだけでよい。
- **ニュースの絞り込み**：絞り込むと中身が短くなり、枠の下に空きが出る（枠の高さは変わらないため）。
