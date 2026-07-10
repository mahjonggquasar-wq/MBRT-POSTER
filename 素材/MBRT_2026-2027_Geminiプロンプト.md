# MBRT 2026-2027 ポップ用ベース画像 ― Gemini / 画像生成プロンプト

コンセプト: **炎 × 金 × 光/宇宙（新時代の頂上決戦）**
用途: 告知ポップの**背景ベース**。後から「選手の切り抜き写真」「MBRTロゴ」「開催情報のテロップ」を重ねるので、
- 上部 … ロゴ／タイトル用の空きと神々しい光
- 中央 … 人物を置くための“やや暗いステージ”
- 下部 … 炎・麻雀牌・チップで迫力を出す
を意識した構図にする。**比率は 3:4（縦）**、文字は入れない。

---

## ① 日本語プロンプト（メイン）

> 麻雀のバトルロワイヤル・トーナメントを告知する、縦長3:4の超高級ポスター背景。上半分は深い宇宙空間で、青紫とマゼンタの壮大な星雲が広がり、中央上部から黄金の光芒（ゴッドレイ）が放射状に降り注ぐ「新時代の幕開け」の神々しい雰囲気。中央は人物を立たせるためにやや暗く落ち着いた“ステージ”で、上からの淡いスポットライト。下半分は燃え盛る炎の闘技場で、赤と橙の炎が下から立ち上り、無数のオレンジの火の粉と金の粒子が舞い上がる。前景には光沢のある高級麻雀牌が一列に整然と並び、その横に赤と黒のカジノチップが積み重なる。宇宙と炎の境界には熱く輝く黄金の地平線。全体は黒・深紅・黄金を基調にした重厚でドラマチックなカジノ／バトルロイヤルの世界観。シネマティックライティング、超高精細、8K、写真のようなリアルさ、高コントラスト、プレミアムで荘厳、見る者が「参加したい」と高揚する熱量。**文字・ロゴ・人物の顔は入れない。中央は重ねる写真のために空けておく。**

---

## ② English prompt（画像モデルは英語の方が安定しやすい）

> Vertical 3:4 luxury poster background for a "Mahjong Battle Royale Tournament". Upper half: deep cosmic space with a grand blue-purple and magenta nebula, golden volumetric god rays radiating from the upper center, a divine "dawn of a new era" atmosphere. Center: a slightly darker, calm "stage" with a soft top-down spotlight, deliberately left open for a person to be placed later. Lower half: a blazing fire arena, red and orange flames rising from the bottom, countless orange embers and golden sparks floating upward. Foreground: glossy premium mahjong tiles neatly lined up in a row, with stacks of red and black casino chips beside them. A hot glowing golden horizon where cosmos meets fire. Overall palette of black, deep crimson and gold; heavy, dramatic casino / battle-royale mood. Cinematic lighting, ultra-detailed, 8K, photorealistic, high contrast, premium and majestic, thrilling energy that makes viewers want to join. **No text, no logo, no human face. Keep the center area open for an overlaid photo. Aspect ratio 3:4.**

---

## ③ ネガティブプロンプト（除外したい要素）

> text, letters, words, watermark, signature, logo, captions, human face, person, blurry, low quality, distorted tiles, cluttered center, busy middle, oversaturated, cartoon, flat lighting, jpeg artifacts

---

## ④ バリエーション指示（雰囲気を振りたいとき、上の一文を差し替え）

- **炎を主役に（よりMBRTらしく熱く）**:
  「下半分の炎をより大きく激しく、画面の半分以上を覆う業火に。火柱・舞う火の粉を増やし、宇宙は上端の細い帯だけ残す。」
- **宇宙を主役に（新時代・上品さ重視）**:
  「宇宙の星雲を画面の2/3まで広げ、炎は最下部の地平線グローのみ。黄金の光芒を強め、荘厳で神秘的に。」
- **金×緑の高級カジノ路線（別案）**:
  「背景を深いカジノグリーンのフェルトに変更。金のフレーム装飾、舞う金貨とチップ、整列した金縁の麻雀牌。豪華で祝祭的に。」

---

## ⑤ 使い方メモ

1. ①または②を画像生成にそのまま貼り付け（Gemini / Imagen / nano-banana 等）。比率は **3:4** を指定。
2. 気に入った1枚を選び、上から **MBRTロゴ・タイトル・選手写真・開催情報** を重ねて告知ポップ完成。
3. 中央が明るすぎて人物が抜けにくい場合は④の「宇宙を主役に」で中央を落とすか、生成後に中央を軽く暗くする。
4. 並行して、本リポジトリの `tools/make_pop_base.py`（既存素材のコード合成版・差し替え自由）でもベースを書き出せる。
   出力: `素材/MBRT_ポップベース_2026-2027.png`（1792×2400）。
