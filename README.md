# Finger Control Volume - AI Powered Hand Gesture System

[![Python](https://img.shields.io/badge/Python-3.9+-blue)]()
[![OpenCV](https://img.shields.io/badge/OpenCV-Enabled-green)]()
[![MediaPipe](https://img.shields.io/badge/MediaPipe-HandTracking-orange)]()
[![License](https://img.shields.io/badge/License-MIT-yellow)]()

> **Developer:** Peeyush Tiwari
> **GitHub Username:** Peeyush1-lab

---

## 🚀 Overview

Finger Control Volume enables touchless, real-time control of system audio using **hand gestures**.
The system tracks finger movement and adjusts volume based on the distance between your thumb and index finger.

---

## 📁 Project Structure

```
FingerControl-Audio/
│
├── GeatureVolumeControl.py       # Main Gesture Volume Control Script
│
├── Module/
│   └── HandDetectionModule.py    # Custom MediaPipe Hand Tracking Logic
│
├── README.md
├── requirements.txt
├── LICENSE
└── .gitignore
```

---

## 🛠️ Tech Stack

| Technology | Purpose |
|-----------|----------|
| **Python 3.9+** | Base programming language |
| **OpenCV** | Webcam processing & drawing |
| **MediaPipe Hands** | AI-based 21-point hand detection |
| **NumPy** | Value interpolation for smoothness |
| **PyCaw** | System audio control (Windows) |

---

## ▶️ How to Run

### 1️⃣ Install dependencies
```
pip install -r requirements.txt
```

### 2️⃣ Start the gesture volume controller
```
python GeatureVolumeControl.py
```

---

## 🎮 Gesture Controls

| Gesture | Action |
|---------|--------|
| Increase distance between thumb & index finger | Volume increases |
| Decrease distance | Volume decreases |
| Fingers touch (<25px) | Green circle indicator |

---

## 📜 License
This project is licensed under **MIT License**.
© 2025 Peeyush Tiwari

---

## ⭐ Support
If this project helped you, consider giving it a ⭐ star on GitHub!