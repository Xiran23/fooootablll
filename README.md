🏟️ FOOTECH
⚽ Football Highlights Generator via Commentary Analysis

📌 Overview

<img width="463" height="427" alt="image" src="https://github.com/user-attachments/assets/19b55924-431f-4ca4-8e37-74441142ad6c" />



FOOTECH is an AI-powered system that automatically generates football highlight reels by analyzing match commentary audio.

By combining audio pitch spikes with semantic understanding of commentary, FOOTECH detects key match events like goals and converts full match footage into concise highlight videos 🎬

<img width="513" height="242" alt="image" src="https://github.com/user-attachments/assets/4c62c0c2-d70c-43e7-aea5-51edd19defbc" />
<img width="657" height="602" alt="image" src="https://github.com/user-attachments/assets/b19c2ad8-2a6f-4b2c-a27e-844cce6400e5" />

🚀 Features
🎥 Upload full football match videos
🧠 AI-powered speech-to-text analysis
🔊 Detect excitement via pitch spikes
⚽ Automatic goal detection
✂️ Smart video clipping
🎬 Highlight reel generation
🧠 System Architecture

🔄 Workflow Pipeline

Step-by-Step Process
Upload Video
Extract Audio (FFmpeg)
Convert Speech to Text (Whisper AI)
Analyze Pitch (Librosa)
Detect Keywords (SBERT)
Correlate Events
Extract Clips (FFmpeg)
Generate Highlight Reel
Return Output Video
🖼️ Application Preview
🎬 User Interface

🎯 Highlight Output

📁 Project Structure
📦 FOOTECH
├── 📁 uploaded/        # Uploaded match videos
├── 📁 OUTPUT/          # Final highlight reels
├── 📁 TRANSCRIPTIONS/  # Speech-to-text outputs
├── 📁 Goal_Clips/      # Extracted goal clips
├── app.py              # Flask backend
├── main.py             # Core processing logic
├── utils/              # Helper functions
└── requirements.txt
⚙️ Prerequisites

Make sure you have:

🐍 Python 3.8+
⚡ CUDA (for Whisper GPU acceleration)
🎬 FFmpeg installed
📦 Required Python libraries
🚀 Installation
1️⃣ Clone Repository

cd FOOTECH
2️⃣ Install Dependencies
pip install -r requirements.txt
📂 Required Directories

Create these folders in the root directory before running:

uploaded/
OUTPUT/
TRANSCRIPTIONS/
Goal_Clips/
docs/images/
▶️ Running the Application
python app.py
🛠️ Tech Stack
Frontend
Tkinter
Backend
Flask
AI & Processing
Whisper AI — Speech-to-text
Librosa — Pitch detection
SBERT — Semantic analysis
Video Processing
FFmpeg
🎯 Project Objective

FOOTECH aims to automate sports video editing by intelligently detecting key match moments and generating highlight reels without human intervention.

📈 Future Enhancements
⚽ Detect fouls, cards, penalties
🌍 Multi-language commentary support
🌐 Web-based UI
⚡ Real-time processing
📸 Image Assets You Should Add




FOOTECH
AI-Powered Football Highlight Generator ⚽

Background ideas:

Football stadium
Match moment (goal celebration)
Dark gradient + neon green accents
🤝 Contributing

Pull requests are welcome! Feel free to fork and improve the project.
