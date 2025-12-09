# 🔐 Face Unlock System

![Banner](assets/banner.png)

<div align="center">

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-Computer%20Vision-green?style=for-the-badge&logo=opencv&logoColor=white)
![Status](https://img.shields.io/badge/Status-Active-success?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)

**A secure, efficient, and real-time Face Recognition authentication system.**

[Features](#-features) • [Installation](#-installation) • [Usage](#-usage) • [Roadmap](#-roadmap)

</div>

---

## 🚀 Overview

The **Face Unlock System** is a cutting-edge biometric authentication application designed to replace traditional passwords. Leveraging the power of **OpenCV** and **Machine Learning (LBPH)**, it detects and recognizes faces in real-time to grant access to a secure dashboard.

Whether for personal security or a prototype for larger systems, this project demonstrates the practical application of Computer Vision in cybersecurity.

## ✨ Features

- **⚡ Real-Time Recognition**: Instant face detection and recognition using Haar Cascades and LBPH.
- **🔒 Secure Dashboard**: A hidden, Tkinter-based GUI that only launches upon successful authentication.
- **📊 Performance Metrics**: Real-time **FPS (Frames Per Second)** display to monitor system efficiency.
- **🛡️ Anti-Spoofing Measures**: Requires 15 consecutive successful frames to unlock, preventing accidental triggers.
- **👥 Multi-User Support**: Easily train and recognize multiple distinct users.
- **🖥️ Centralized Manager**: A unified `main.py` CLI to handle capturing, training, and unlocking.

## 🛠️ Tech Stack

- **Core**: Python 3.x
- **Computer Vision**: OpenCV (`cv2`)
- **Algorithm**: Local Binary Patterns Histograms (LBPH) Face Recognizer
- **GUI**: Tkinter (for the Dashboard)
- **Data Handling**: NumPy

## 📦 Installation

1.  **Clone the Repository**
    ```bash
    git clone https://github.com/yourusername/face-unlock-system.git
    cd face-unlock-system
    ```

2.  **Install Dependencies**
    ```bash
    pip install -r requirements.txt
    ```
    *Note: Ensure you have a working webcam.*

## 🎮 Usage

We have streamlined the workflow into a single management script.

1.  **Run the Manager**
    ```bash
    python main.py
    ```

2.  **Follow the Menu Options**:
    - **Option 1: Capture User Face** - Enter a unique ID (e.g., `1`) and look at the camera. The system captures 50 samples.
    - **Option 2: Train Model** - Processes the captured images and updates the recognition engine.
    - **Option 3: Run Face Unlock** - Starts the security camera. If recognized, the **Secret Dashboard** opens.

## 🔮 Roadmap

- [ ] **Liveness Detection**: Implement blink detection to prevent photo spoofing.
- [ ] **Database Integration**: Store user logs and access times in SQLite.
- [ ] **Email Alerts**: Send an email with a photo when an intruder is detected.
- [ ] **Web Interface**: Port the dashboard to a Flask/Django web app.

## 🤝 Contributing

Contributions are welcome! Please fork the repository and submit a Pull Request.

1.  Fork the Project
2.  Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3.  Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4.  Push to the Branch (`git push origin feature/AmazingFeature`)
5.  Open a Pull Request

## 📄 License

Distributed under the MIT License. See `LICENSE` for more information.

---

<div align="center">
  <sub>Built with ❤️ by [Your Name]</sub>
</div>
