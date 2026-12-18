
# Facial Emotion Detection with Hugging Face & OpenCV

## ข้อมูลนักศึกษา

- **ชื่อ-นามสกุล:** [นายอัคคเดช มากพงศ์]
- **รหัสนักศึกษา:** [6814951018]

## โมเดล AI ที่ใช้

- **ชื่อโมเดล:** `dima806/facial_emotions_image_detection`
- **ที่มา:** [https://huggingface.co/dima806/facial_emotions_image_detection](https://huggingface.co/dima806/facial_emotions_image_detection)

## รายละเอียดการทำงาน

แอปพลิเคชันนี้พัฒนาต่อยอดจากแบบฝึกหัดที่ 3 โดยใช้ OpenCV (`haarcascade_frontalface_default.xml`) ตรวจจับตำแหน่งใบหน้าจากกล้องเว็บแคมแบบเรียลไทม์ จากนั้นตัดภาพเฉพาะใบหน้าส่งให้โมเดล Vision Transformer (`facial_emotions_image_detection`) ทำนายอารมณ์ (เช่น happy, sad, angry, neutral, surprise) และแสดงผลกรอบพร้อมเปอร์เซ็นต์ความมั่นใจบนหน้าจอ

## วิธีติดตั้งและรันโปรแกรม (Setup Instructions)

1. Clone repository นี้ลงเครื่อง
   ```bash
   git clone [URL ของ GitHub Repo ของคุณ]
   cd Chapter6
   ```
