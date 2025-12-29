# AI Face Recognition Attendance System

## Overview
This project is an **AI-powered face recognition attendance system**. It automatically detects and identifies faces from a camera feed and marks attendance in a CSV file (one per day).  

It is designed for **educational purposes, college projects, and small-scale office/classroom attendance automation**.  

**Key Features:**
- Detects and recognizes faces using DeepFace (ArcFace/Facenet backend)
- Marks attendance only for recognized individuals
- Handles unknown faces safely (labels them as `Unknown`)
- Maintains a daily attendance CSV log
- Easy to set up with a structured dataset

---
## Dataset Structure

The dataset must follow this structure:

dataset/
├── person1/
│ ├── img1.jpg
│ ├── img2.jpg
│ ├── img3.jpg
│ ├── img4.jpg
│ ├── img5.jpg
├── person2/
│ ├── img1.jpg
│ ├── img2.jpg
│ ├── img3.jpg
│ ├── img4.jpg
│ ├── img5.jpg


**Rules:**
- Minimum **5 front-facing images per person**
- **Good lighting** and **no filters**
- **No group photos**
- DeepFace handles resizing automatically

---

## Installation

**1. Clone the repository:**
```bash
git clone <your_repo_url>
cd <repo_name>


2. Set up a virtual environment (recommended):

python -m venv venv
# Windows
venv\Scripts\activate
# Linux / macOS
source venv/bin/activate


3. Install dependencies:

pip install --upgrade pip
pip install numpy==1.26.4 --prefer-binary
pip install opencv-python tensorflow==2.13.0 deepface pandas gspread oauth2client


⚠️ Important: Do not install other packages or upgrade TensorFlow.

Usage

Prepare your dataset as described above.

Run the recognition script:

python recognition.py


A webcam window will open:

Recognized faces will have a green bounding box with the name

Unknown faces will be labeled as Unknown

Attendance is automatically recorded in attendance/YYYY-MM-DD.csv

Press Q to quit.

Attendance CSV Example
Name,Time
Mrunmayee,10:35:12
Pravin,10:36:05

Notes

Recognition uses DeepFace embeddings, so accuracy depends on dataset quality.

The system does not include liveness/blink detection in this version.

Daily attendance files are stored in the attendance/ folder automatically.
