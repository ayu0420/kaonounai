# 顔脳内メーカー

カメラで撮った顔写真から、その人の「脳内」を漢字で描いた画像を作るWebアプリです。(脳内メーカーを顔写真でやるWebアプリ)2025年2月〜3月に開発しました。

## このリポジトリについて

- 非公開リポジトリから、**最新版のソースコードだけ**をコピーしたものです。コミット履歴は含みません。
- 顔認識の学習済みモデル、フォント、テスト用の画像、実行時に作られる顔データは含めていません。

## 仕組み

```
webapp (Next.js)                         server (FastAPI)
  トップ → カメラ撮影 → 画像を送信  →   /api/upload で画像を受け取り、加工して返す
                     ← 結果を表示   ←
```

1. トップ画面で Start を押すとカメラ画面へ移動します。
2. カメラ画面では `getUserMedia` で映像を表示し、シャッターを押すとその瞬間を canvas に描いて PNG にします。
3. PNG をサーバーの `/api/upload` に送り、返ってきた画像をプレビュー画面に表示します。

## 開発状況

途中までの状態です。

- **できているもの**: 撮影 → 送信 → 結果表示までの画面の流れ。サーバーAPIは受け取った画像を加工して返します(現在はグレースケール変換)。
- **単体で動くもの**: `server/image_processer.py` は、顔を検出し、同じ人には毎回同じ結果になるように顔ごとの乱数の種を保存して、顔の上の楕円の中に漢字を並べます。
- **未完成**: 上の2つをつなぐ部分。API から `image_processer.py` を呼ぶところは未実装です。


## 技術スタック

| 分類 | 使用技術 |
|---|---|
| フロントエンド | Next.js 15 (App Router) / React 19 / TypeScript / Tailwind CSS |
| サーバー | Python / FastAPI / OpenCV / Pillow |
| 顔認識 | face_recognition (dlib) |

## 起動方法

フロントエンド:

```bash
cd webapp
npm install
npm run dev
```

サーバー:

```bash
cd server
pip install -r requirements.txt
uvicorn main:app --port 8001
```

`image_processer.py` と `test.py` / `test2.py` を動かすには、別途 `face_recognition` のインストールが必要です。
