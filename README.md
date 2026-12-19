# Home Physiotherapy Exercise Coach

## Project Overview
The Home Physiotherapy Exercise Coach is a Python-based application that helps patients perform prescribed physiotherapy exercises at home using webcam-based movement tracking.

It uses MediaPipe Pose Landmarker to detect body landmarks, OpenCV to process video frames, and joint-angle calculations to monitor exercise movements and count repetitions.

## Features
- Patient registration and management.
- Exercise prescriptions created by a physiotherapist.
- Real-time webcam-based pose detection.
- Exercise repetition counting.
- Joint-angle monitoring and movement feedback.
- Optional voice feedback.
- Exercise session storage using SQLite.
- Session history for patients.

## Exercises Supported
1. Squats
2. Shoulder Raises
3. Seated Knee Extensions

## Technologies Used
- Python
- Streamlit
- OpenCV
- MediaPipe
- NumPy
- Streamlit-WebRTC
- SQLite
- Web Speech API

## Project Structure
```text
Home_Physiotherapy_Coach/
├── assets/
│   └── pose_landmarker_lite.task
├── database/
├── app.py
├── backend.py
├── database.py
├── exercise_logic.py
├── video_processor.py
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository
```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the project folder
```bash
cd Home_Physiotherapy_Coach
```

### 3. Create a virtual environment
```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows:
```bash
venv\Scripts\activate
```

### 5. Install dependencies
```bash
pip install -r requirements.txt
```

### 6. Run the application
```bash
streamlit run app.py
```

## How It Works
1. The physiotherapist registers a patient.
2. An exercise prescription is created for the patient.
3. The patient selects the prescribed exercise.
4. The webcam captures movement through Streamlit-WebRTC.
5. MediaPipe detects body landmarks.
6. Joint angles are calculated to track exercise movements.
7. The application counts repetitions and provides feedback.
8. Completed exercise sessions are stored in SQLite.

## Note
This project is an educational prototype. Its exercise thresholds and feedback are demonstration values, not a substitute for professional physiotherapy assessment or medical advice.
