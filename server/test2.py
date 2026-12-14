import face_recognition
import cv2
import random
import pickle
import os

# 顔データを保存するディレクトリ（seed値）
known_face_encodings = []
known_face_seeds = []

# 既存の顔データがあれば読み込む
if os.path.exists("known_faces.pkl"):
    with open("known_faces.pkl", "rb") as f:
        known_face_encodings, known_face_seeds = pickle.load(f)

# カメラの設定
video_capture = cv2.VideoCapture(0)

# フレーム数カウント用（間引きのため）
frame_count = 0

while True:
    # カメラからフレームを取得
    ret, frame = video_capture.read()

    if not ret:
        print("フレームの取得に失敗しました")
        continue

    # フレームが正しい形式であることを確認
    if frame is None:
        print("フレームが取得できませんでした")
        break

    # フレーム数をカウント
    frame_count += 1

    # 顔検出を1秒に1回だけ行う
    if frame_count % 10 == 0:  # ここで10フレームごとに顔検出を行う（速度向上のため）
        # フレームをRGBに変換
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        # 顔検出
        try:
            face_locations = face_recognition.face_locations(rgb_frame)
        except Exception as e:
            print(f"顔認識でエラーが発生しました: {e}")
            continue

        face_encodings = face_recognition.face_encodings(rgb_frame, face_locations)

        # 顔ごとに処理
        for (top, right, bottom, left), face_encoding in zip(face_locations, face_encodings):
            # すでに登録されている顔と照合
            matches = face_recognition.compare_faces(known_face_encodings, face_encoding, tolerance=0.6)

            if all(x == False for x in matches):  # 既存の顔と一致しなかった場合
                # 新しい顔の場合
                seed = random.randint(1000, 9999)  # 新しい乱数（seed値）を生成
                known_face_encodings.append(face_encoding)
                known_face_seeds.append(seed)
                print(f"新しい顔が検出されました！ seed: {seed}")
            else:
                # 既存の顔の場合
                first_match_index = matches.index(True)
                seed = known_face_seeds[first_match_index]
                print(f"既存の顔が検出されました！ seed: {seed}")

            # 顔を枠で囲み、乱数（seed）を表示
            cv2.rectangle(frame, (left, top), (right, bottom), (0, 0, 255), 2)
            cv2.putText(frame, str(seed), (left + 6, bottom - 6), cv2.FONT_HERSHEY_DUPLEX, 0.5, (255, 255, 255), 1)

    # 結果を表示
    cv2.imshow('Video', frame)

    # 'q'キーで終了
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# 顔データを保存（新しい顔が検出された場合のみ）
with open("known_faces.pkl", "wb") as f:
    pickle.dump((known_face_encodings, known_face_seeds), f)

# リソース解放
video_capture.release()
cv2.destroyAllWindows()
