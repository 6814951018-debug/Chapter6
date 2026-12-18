import cv2
import torch
from transformers import AutoImageProcessor, AutoModelForImageClassification

# โหลดโมเดลตรวจจับอารมณ์ใบหน้าจาก Hugging Face
MODEL_NAME = "dima806/facial_emotions_image_detection"
processor = AutoImageProcessor.from_pretrained(MODEL_NAME)
model = AutoModelForImageClassification.from_pretrained(MODEL_NAME)

# เปิดกล้องเว็บแคม
cap = cv2.VideoCapture(0)

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    # แปลงภาพจาก BGR เป็น RGB แล้วส่งเข้าโมเดลโดยตรง
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    inputs = processor(images=rgb_frame, return_tensors="pt")

    with torch.no_grad():
        outputs = model(**inputs)
        probs = torch.nn.functional.softmax(outputs.logits, dim=-1)
        score, pred_idx = torch.max(probs, dim=-1)

    label_name = model.config.id2label[pred_idx.item()]
    score_text = f"Emotion: {label_name} ({score.item() * 100:.1f}%)"

    # แสดงผลข้อความบนหน้าจอ
    cv2.putText(
        frame,
        score_text,
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1.0,
        (0, 255, 0),
        2,
    )

    cv2.imshow("Facial Emotion Detection", frame)

    # กด 'q' เพื่อออกจากโปรแกรม
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()