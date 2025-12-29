# 🎥 AI-Based Face Recognition Attendance System

An **offline, high-accuracy facial recognition attendance system** built using **Deep Learning face embeddings**.  
The system detects faces via webcam, matches them against a registered dataset, and marks attendance **only once per 24 hours** with duplicate prevention.

This project focuses on **accuracy first**, making it suitable for real-world use cases such as classrooms, offices, labs, and secure environments.

---

## 🚀 Features

✅ High-accuracy face recognition using **DeepFace (VGG-Face embeddings)**  
✅ Offline operation (no internet required after setup)  
✅ Duplicate attendance prevention (24-hour cooldown)  
✅ Automatic face detection using **RetinaFace**  
✅ Unknown face detection alerts  
✅ Fast recognition after initial embedding generation  
✅ Modular and scalable architecture  
✅ CSV-based attendance logging  
✅ Google Sheets sync ready (optional extension)

---

## 🧠 How It Works

1. **Face Registration**
   - Capture multiple images per person using `face_capture.py`
   - Images are stored as:
     ```
     dataset/
       ├── person_1/
       ├── person_2/
       └── person_n/
     ```

2. **Embedding Generation**
   - On first run, DeepFace generates face embeddings and caches them
   - Subsequent runs are much faster

3. **Live Recognition**
   - Webcam feed is captured
   - Face detected using RetinaFace
   - Face matched against embeddings using cosine similarity

4. **Attendance Logic**
   - Attendance is marked only once per person every 24 hours
   - Duplicate entries are skipped with terminal feedback

---

## 🧰 Tech Stack

- **Language**: Python 3.10
- **Computer Vision**: OpenCV
- **Face Recognition**: DeepFace (VGG-Face)
- **Face Detection**: RetinaFace
- **Deep Learning**: TensorFlow / Keras
- **Data Storage**: CSV
- **Optional Cloud Sync**: Google Sheets API
- **Environment**: Virtual Environment (venv)

---



## 🛠 Installation & Setup

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/yourusername/ai-face-attendance.git
cd ai-face-attendance
2️⃣ Create Virtual Environment
bash
Copy code
python -m venv venv
Activate:

Windows

powershell
Copy code
.\venv\Scripts\Activate.ps1
Linux / macOS

bash
Copy code
source venv/bin/activate
3️⃣ Install Dependencies
bash
Copy code
pip install -r requirements.txt
▶️ Usage
Capture Face Images
bash
Copy code
python face_capture.py
Start Attendance System
bash
Copy code
python recognition.py
Press q to exit

Attendance is logged in attendance.csv

