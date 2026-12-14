from fastapi import FastAPI, File, UploadFile
from fastapi.responses import Response
import cv2
import numpy as np
import io
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:8000"],  # Next.js の URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/api/upload")
async def upload_image(file: UploadFile = File(...)):
    # 画像をバイナリデータとして読み込む
    contents = await file.read()
    image = cv2.imdecode(np.frombuffer(contents, np.uint8), cv2.IMREAD_COLOR)

    # ここで画像処理（例: グレースケール変換）
    processed_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # 画像をエンコード
    _, encoded_image = cv2.imencode('.png', processed_image)
    return Response(content=encoded_image.tobytes(), media_type="image/png")
