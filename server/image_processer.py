import face_recognition
import cv2
import numpy as np
import random
import pickle
import os
import string
from PIL import Image, ImageDraw, ImageFont
import platform


symbols = ["愛", "嘘", "欲", "金", "友", "迷", "寂", "眠", "謎", "休", "食", "妄", "家", "遊", "悩", "怒", "楽", "夢", "幻"]

pattern = [{
            "symbol_count": 2,
            "pattern": [
                {
                  "symbol": 0,
                  "x": -0.7,
                  "y": -0.4,
                },
                {
                  "symbol": 0,
                  "x": -0.5,
                  "y": -0.45,
                },
                {
                  "symbol": 0,
                  "x": -0.4,
                  "y": -0.5,
                },
                {
                  "symbol": 0,
                  "x": -0.2,
                  "y": -0.4,
                },
                {
                  "symbol": 0,
                  "x": -0.5,
                  "y": -0.2,
                },
                {
                  "symbol": 0,
                  "x": 0.5,
                  "y": 0.2,
                },
                {
                  "symbol": 0,
                  "x": 0.3,
                  "y": 0.1,
                },
                {
                  "symbol": 1,
                  "x": 0,
                  "y": 0,
                },
                {
                  "symbol": 0,
                  "x": -0.3,
                  "y": -0.2,
                },
                {
                  "symbol": 0,
                  "x": 0.2,
                  "y": 0.8,
                },
                {
                  "symbol": 0,
                  "x": 0.6,
                  "y": -0.2,
                },
                {
                  "symbol": 0,
                  "x": 0.2,
                  "y": -0.4,
                },
                {
                  "symbol": 0,
                  "x": 0.3,
                  "y": -0.7,
                },
                {
                  "symbol": 0,
                  "x": 0.5,
                  "y": -0.2,
                },
                {
                  "symbol": 0,
                  "x": -0.5,
                  "y": 0.2,
                },
                {
                  "symbol": 0,
                  "x": -0.5,
                  "y": 0.5,
                },
                {
                  "symbol": 0,
                  "x": -0.6,
                  "y": 0.6,
                },
                {
                  "symbol": 0,
                  "x": 0.6,
                  "y": -0.8,
                },
                ]},
                {
            "symbol_count": 1,
            "pattern": [
                {
                  "symbol": 0,
                  "x": -0.7,
                  "y": -0.4,
                },
                {
                  "symbol": 0,
                  "x": -0.5,
                  "y": -0.45,
                },
                {
                  "symbol": 0,
                  "x": -0.4,
                  "y": -0.5,
                },
                {
                  "symbol": 0,
                  "x": -0.2,
                  "y": -0.4,
                },
                {
                  "symbol": 0,
                  "x": -0.5,
                  "y": -0.2,
                },
                {
                  "symbol": 0,
                  "x": 0.5,
                  "y": 0.2,
                },
                {
                  "symbol": 0,
                  "x": 0.3,
                  "y": 0.1,
                },
                {
                  "symbol": 0,
                  "x": 0,
                  "y": 0,
                },
                {
                  "symbol": 0,
                  "x": -0.3,
                  "y": -0.2,
                },
                {
                  "symbol": 0,
                  "x": 0.2,
                  "y": 0.8,
                },
                {
                  "symbol": 0,
                  "x": 0.6,
                  "y": -0.2,
                },
                {
                  "symbol": 0,
                  "x": 0.2,
                  "y": -0.4,
                },
                {
                  "symbol": 0,
                  "x": 0.3,
                  "y": -0.7,
                },
                {
                  "symbol": 0,
                  "x": 0.5,
                  "y": -0.2,
                },
                {
                  "symbol": 0,
                  "x": -0.5,
                  "y": 0.2,
                },
                {
                  "symbol": 0,
                  "x": -0.5,
                  "y": 0.5,
                },
                {
                  "symbol": 0,
                  "x": -0.6,
                  "y": 0.6,
                },
                {
                  "symbol": 0,
                  "x": 0.6,
                  "y": -0.8,
                },

                
                ]},
                {
            "symbol_count": 1,
            "pattern": [
                {
                  "symbol": 1,
                  "x": 0,
                  "y": 0,
                },
                ]},
                {
            "symbol_count": 3,
            "pattern": [
                {
                  "symbol": 0,
                  "x": -0.8,
                  "y": 0.6,
                },
                {
                  "symbol": 0,
                  "x": -0.6,
                  "y": -0.6,
                },
                {
                  "symbol": 0,
                  "x": -0.4,
                  "y": 0.5,
                },
                {
                  "symbol": 0,
                  "x": -0.6,
                  "y": 0.4,
                },
                {
                  "symbol": 0,
                  "x": -0.7,
                  "y": 0.6,
                },
                {
                  "symbol": 0,
                  "x": -0.7,
                  "y": -0.4,
                },
                {
                  "symbol": 0,
                  "x": -0.6,
                  "y": 0.1,
                },
                {
                  "symbol": 1,
                  "x": 0,
                  "y": 0,
                },
                {
                  "symbol": 1,
                  "x": -0.2,
                  "y": -0.2,
                },
                {
                  "symbol": 1,
                  "x": 0.2,
                  "y": 0.3,
                },
                {
                  "symbol": 1,
                  "x": 0.1,
                  "y": 0.4,
                },
                {
                  "symbol": 1,
                  "x": -0.2,
                  "y": 0.5,
                },
                {
                  "symbol": 1,
                  "x": 0.3,
                  "y": 0.6,
                },
                {
                  "symbol": 1,
                  "x": 0.2,
                  "y": -0.6,
                },
                {
                  "symbol": 2 ,
                  "x": 0.4,
                  "y": -0.6,
                },
                {
                  "symbol": 2 ,
                  "x": 0.5,
                  "y": -0.7,
                },
                {
                  "symbol": 2 ,
                  "x": 0.5,
                  "y": 0.6,
                },
                {
                  "symbol": 2 ,
                  "x": 0.6,
                  "y": -0,
                },
                {
                  "symbol": 2 ,
                  "x": 0.8,
                  "y": -0.4,
                },
                ]},
                {
            "symbol_count": 4,
            "pattern": [
                {
                  "symbol": 1,
                  "x": -0.8,
                  "y": 0.6,
                },
                {
                  "symbol": 0,
                  "x": -0.6,
                  "y": -0.6,
                },
                {
                  "symbol": 0,
                  "x": -0.4,
                  "y": 0.5,
                },
                {
                  "symbol": 0,
                  "x": -0.6,
                  "y": 0.4,
                },
                {
                  "symbol": 0,
                  "x": -0.7,
                  "y": 0.6,
                },
                {
                  "symbol": 0,
                  "x": -0.7,
                  "y": -0.4,
                },
                {
                  "symbol": 0,
                  "x": -0.6,
                  "y": 0.1,
                },
                {
                  "symbol": 0,
                  "x": 0,
                  "y": 0,
                },
                {
                  "symbol": 0,
                  "x": -0.2,
                  "y": -0.2,
                },
                {
                  "symbol": 3,
                  "x": 0.2,
                  "y": 0.3,
                },
                {
                  "symbol": 0,
                  "x": 0.1,
                  "y": 0.4,
                },
                {
                  "symbol": 0,
                  "x": -0.2,
                  "y": 0.5,
                },
                {
                  "symbol": 0,
                  "x": 0.3,
                  "y": 0.6,
                },
                {
                  "symbol": 3,
                  "x": 0.2,
                  "y": -0.6,
                },
                {
                  "symbol": 0 ,
                  "x": 0.4,
                  "y": -0.6,
                },
                {
                  "symbol": 0 ,
                  "x": 0.5,
                  "y": -0.7,
                },
                {
                  "symbol": 0 ,
                  "x": 0.5,
                  "y": 0.6,
                },
                {
                  "symbol": 0 ,
                  "x": 0.6,
                  "y": -0,
                },
                {
                  "symbol": 2 ,
                  "x": 0.8,
                  "y": -0.4,
                },
                ]}]


def get_font_path():
    system = platform.system()
    
    if system == 'Darwin':  # macOSの場合
        # macOSの日本語フォントの例
        font_path = '/Library/Fonts/ヒラギノ角ゴシック W3.otf'
        if not os.path.exists(font_path):
            font_path = '/System/Library/Fonts/ヒラギノ角ゴシック W3.otf'
    
    elif system == 'Windows':  # Windowsの場合
        # Windowsの日本語フォントの例
        font_path = 'C:/Windows/Fonts/meiryo.ttc'
        if not os.path.exists(font_path):
            font_path = 'C:/Windows/Fonts/msgothic.ttc'
    
    else:  # その他のプラットフォーム
        raise OSError("このプラットフォームには対応していません。")
    
    return font_path

def generate_random_string(length=1):
    # ランダムな文字を生成
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))


def process(frame):
    # 顔データを保存するディレクトリ（seed値）
    known_face_encodings = []
    known_face_seeds = []

    # 既存の顔データがあれば読み込む
    if os.path.exists("known_faces.pkl"):
        with open("known_faces.pkl", "rb") as f:
            known_face_encodings, known_face_seeds = pickle.load(f)

    # フレームをRGBに変換
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    rgb_frame = cv2.resize(rgb_frame, (0, 0), fx=0.25, fy=0.25)

    # 顔検出
    try:
        face_locations = face_recognition.face_locations(rgb_frame, model="hog")
    except Exception as e:
        print(f"顔認識でエラーが発生しました: {e}")
        return

    face_encodings = face_recognition.face_encodings(rgb_frame, face_locations)

    # 顔ごとに処理
    for (top, right, bottom, left), face_encoding in zip(face_locations, face_encodings):
        top *= 4
        right *= 4
        bottom *= 4
        left *= 4
        
        # すでに登録されている顔と照合
        matches = face_recognition.compare_faces(known_face_encodings, face_encoding, tolerance=0.4)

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

    font = ImageFont.truetype('/System/Library/Fonts/ヒラギノ明朝 ProN.ttc', 24)


    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    # Pillowを使うために、OpenCVのframeをPillowのImageに変換
    image = Image.fromarray(frame_rgb)
    draw = ImageDraw.Draw(image)

    # 顔を枠で囲む
    draw.rectangle([left, top, right, bottom], outline="red", width=2)

    # 横長の楕円を顔の上に描画（顔の上部中央に位置）
    center = (left + right) // 2, top - 60
    axes = ((right - left) * 0.6, (right - left) // 3)  # 楕円の軸
    # 楕円の枠を描画（色はRGB形式で指定）
    draw.ellipse([center[0] - axes[0], center[1] - axes[1], center[0] + axes[0], center[1] + axes[1]], outline=(0, 255, 0), width=2)

    # ランダムなシンボルを描画
    random.seed(seed)
    random_number = random.randint(0, 4)
    p = pattern[random_number]
    symbol_count = p["symbol_count"]
    random_symbols = random.sample(symbols, symbol_count)

    # 楕円内での位置を計算し、文字を描画
    for item in p["pattern"]:
        # 楕円内の座標に変換
        x_ratio = item["x"]
        y_ratio = item["y"]

        # 楕円の座標に変換
        x = int(center[0] + x_ratio * axes[0])
        y = int(center[1] + y_ratio * axes[1])

        # 楕円の外に出ないか確認（楕円の方程式に基づく判定）
        if ((x - center[0]) ** 2) / axes[0] ** 2 + ((y - center[1]) ** 2) / axes[1] ** 2 <= 1:
            # ランダムに文字を生成
            text = random_symbols[item["symbol"]]
            
            # フォントを指定して文字を描画
            font = ImageFont.load_default()
            draw.text((x, y), text, font=font, fill=(255, 255, 255))
    
    image.show()
    
    # 顔データを保存
    with open("known_faces.pkl", "wb") as f:
        pickle.dump((known_face_encodings, known_face_seeds), f)

    return frame

if __name__ == '__main__':
    frame = cv2.imread("test.jpg")
    frame = process(frame)

    cv2.imwrite("./a.png", frame)