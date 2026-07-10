#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
MBRT ポスター自動生成（Google AI Studio / Gemini API版）
- ベース画像 + 人物画像 + テキスト6項目 を Nano Banana Pro に投げてポスター生成
- 変わるのは VARS の中身だけ（= 毎回の {} 部分）

前提:
  pip install google-genai pillow
  環境変数 GEMINI_API_KEY に Google AI Studio の APIキーを設定
  （APIキーはコードに直書きせず、必ず環境変数で渡すこと）

モデル仕様は2026年6月時点。実行前に最新docで確認:
  https://ai.google.dev/gemini-api/docs/image-generation
"""
import os, sys
from google import genai
from google.genai import types
from PIL import Image

# ===== 毎回変わる項目（ここだけ書き換える / 将来はGAS・CSV等から渡す）=====
VARS = {
    "kicker": "麻雀界のパイオニア",   # 肩書
    "name":   "卓上のハッケヨイ",         # 名前
    "date":   "7.26（日）13:00～",
    "place":  "秋葉原三人麻雀ゆんゆん",
    "fee":    "4000円",
    "rule":   "Vトリガー",
    "tid":    "T049",                     # トーナメントID（出力ファイル名に使う）
}
BASE_IMG   = "./素材/MBRT2026-2027poster_Base.jpg"   # 固定のベース画像
PERSON_IMG = "./素材/ハッケヨイ.png"                   # 今回のゲスト写真
OUT_DIR    = "./out"
# モデルは環境変数 MBRT_MODEL で上書き可（未指定なら Nano Banana Pro）
# 例: 無料枠で試す → MBRT_MODEL=gemini-2.5-flash-image
MODEL      = os.environ.get("MBRT_MODEL", "gemini-3-pro-image-preview")  # Nano Banana Pro（文字精度94%）

# ===== あなたの「いつものプロンプト」をテンプレ化したもの =====
def build_prompt(v):
    return f"""1枚目の画像をベースにして、「MBRT」の文字を上部に大きく金色の立体的なロゴで表示。
その下に「Mahjong Battle Royal Tournament」を上のMBRTに納まるように表示。
2枚目の画像から人物だけを切り抜いて、中央〜右に大きく自然に配置。2枚目の元の背景は使わず、人物のみを合成する。炎のエフェクトを人物にもなじませる。
肩書「{v['kicker']}」を金色の縁取りで、名前「{v['name']}」を赤×金の大きな立体文字で目立たせて表示。
参加意欲をそそる熱いイメージ。
下の黒い帯の部分に以下を白文字で読みやすく表示:
開催日時：{v['date']}
開催場所：{v['place']}
エントリー料：{v['fee']}
ルール：{v['rule']}
最下部に「事前予約不要、途中参加OK、途中離脱OK」と表示。
縦長ポスター。日本語の文字は正確に、誤字なく描画すること。
背景は必ず1枚目の画像（炎と麻雀牌）を全面に使い、隅々まで塗りつぶすこと。透明な部分・市松模様（チェッカーボード）・白抜きの余白を絶対に作らず、完全に不透明な1枚のポスターとして出力すること。"""

def main():
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        sys.exit("環境変数 GEMINI_API_KEY が未設定です。")
    os.makedirs(OUT_DIR, exist_ok=True)

    client = genai.Client(api_key=api_key)
    base   = Image.open(BASE_IMG)
    person = Image.open(PERSON_IMG)
    prompt = build_prompt(VARS)

    resp = client.models.generate_content(
        model=MODEL,
        contents=[prompt, base, person],
        config=types.GenerateContentConfig(
            response_modalities=["TEXT", "IMAGE"],
            image_config=types.ImageConfig(
                image_size="2K",      # 2K解像度（Nano Banana Proは 1K/2K/4K 対応）
                aspect_ratio="3:4",   # 縦長ポスター（ベース画像 3584x4800 ≒ 3:4）
            ),
        ),
    )

    # 画像は parts の inline_data に base64 で入る。index固定にせずループで探す
    saved = None
    for part in resp.candidates[0].content.parts:
        if getattr(part, "inline_data", None) and part.inline_data.data:
            out = f"{OUT_DIR}/poster_{VARS['tid']}.png"
            with open(out, "wb") as f:
                f.write(part.inline_data.data)
            saved = out
        elif getattr(part, "text", None):
            print("[model note]", part.text)  # 補足テキストが返ることがある

    if saved:
        print("生成完了:", saved)
    else:
        sys.exit("画像が返りませんでした。プロンプトかモデルIDを確認してください。")

if __name__ == "__main__":
    main()
