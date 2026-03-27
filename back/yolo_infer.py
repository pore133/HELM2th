# yolo_infer.py
import io
from PIL import Image
import torch

# YOLOv5 모델 불러오기
# yolov5 폴더가 백엔드 최상단에 있다고 가정
model = torch.hub.load(
    'yolov5',                # 로컬 yolov5 폴더 이름
    'custom',                # custom 모델 사용
    path='weights/best.pt',  # 학습한 모델 경로
    source='local'           # 로컬에서 yolov5 로드
)

# YOLOv5 모델 클래스 이름 (모델에 내장됨)
model_classes = model.names  # {0: '밥', 1: '김치', ...}

def detect_foods(image_bytes: bytes):
    # 1. bytes → PIL Image 변환
    img = Image.open(io.BytesIO(image_bytes)).convert("RGB")

    # 2. YOLOv5 추론 실행
    results = model(img)

    # pandas DataFrame 형태로 결과 받기
    df = results.pandas().xyxy[0]

    detected = []

    for _, row in df.iterrows():
        cls_id = int(row['class'])
        cls_name = model_classes[cls_id]
        conf = float(row['confidence'])

        # confidence threshold(신뢰도 커트라인)
        if conf < 0.3:
            continue

        detected.append({
            "foodName": cls_name,
            "weight": 100  # 기본값, 나중에 프론트에서 변경 가능
        })

    return detected
