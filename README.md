# MBRT ポスター自動生成

MBRT（Mahjong Battle Royal Tournament）の告知ポスターを、Google AI Studio / Gemini API（Nano Banana Pro）で自動生成するスクリプトです。

ベース画像＋人物画像＋テキスト6項目を渡すと、縦長ポスターを1枚生成します。

## 必要環境

```bash
pip install google-genai pillow
```

環境変数 `GEMINI_API_KEY` に Google AI Studio の API キーを設定してください（コードに直書きしないこと）。

## 使い方

[mbrt_poster_gen.py](mbrt_poster_gen.py) の `VARS` を書き換えて実行します。

```bash
export GEMINI_API_KEY=...        # PowerShell: $env:GEMINI_API_KEY="..."
python mbrt_poster_gen.py
```

生成結果は `out/poster_<tid>.png` に保存されます。

| 変数 | 内容 |
|------|------|
| `kicker` | 肩書 |
| `name` | 名前 |
| `date` | 開催日時 |
| `place` | 開催場所 |
| `fee` | エントリー料 |
| `rule` | ルール |
| `tid` | トーナメントID（出力ファイル名に使用） |

## モデル

デフォルトは `gemini-3-pro-image-preview`（Nano Banana Pro）。環境変数 `MBRT_MODEL` で上書きできます。

```bash
# 無料枠で試す場合
export MBRT_MODEL=gemini-2.5-flash-image
```

## ファイル構成

- `mbrt_poster_gen.py` … 生成スクリプト
- `MBRT2026-2027poster_Base.jpg` … 固定のベース画像
- `nikuchan.jpg` … ゲスト人物画像（差し替え用）
- `out/` … 生成物（gitignore 対象）
