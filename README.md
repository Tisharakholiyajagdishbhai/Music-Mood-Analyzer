# 🎵 AI Music Mood Analyzer

<div align="center">

![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-App-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Groq](https://img.shields.io/badge/Groq-LLaMA_AI-F54D27?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Completed-success?style=for-the-badge)

**Paste song lyrics → AI detects your mood → Get personalized music recommendations!**

</div>

---

## 📌 About the Project

Ever wonder what mood your favorite song actually conveys? This AI-powered app analyzes song lyrics using **Groq's LLaMA model** to detect the emotional tone and suggests 5 similar songs that match that vibe — complete with direct Spotify search links.

> 🎭 From sad ballads to hype anthems — let AI read the emotion in the music!

---

## ✨ Features

- 🎭 **Mood Detection** — AI identifies emotional tone from raw lyrics
- 📊 **Emotion Radar Chart** — beautiful visualization of 6 emotion dimensions
- 🎯 **5 Song Recommendations** — personalized to your detected mood
- 🟢 **Spotify Integration** — one-click search for each recommended song
- 🌍 **Multi-language Support** — works with lyrics in any language

---

## 🎭 Supported Moods

| Mood | Description |
|------|-------------|
| 😊 Happy | Upbeat, joyful, energetic |
| 😢 Sad | Emotional, melancholic, reflective |
| 😠 Angry | Intense, frustrated, powerful |
| 😌 Calm | Peaceful, relaxed, soothing |
| 🥰 Romantic | Loving, tender, passionate |
| 😰 Anxious | Tense, nervous, unsettled |

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| 🐍 Python | Core language |
| 🎈 Streamlit | Web app interface |
| 🤖 Groq (LLaMA) | AI mood detection & recommendations |
| 📊 Matplotlib | Emotion radar chart |
| 🎵 Spotify API | Song search integration |
| 🌍 NLP | Natural language processing of lyrics |

---

## 📁 Project Structure

```
Music-Mood-Analyzer/
├── music.py        # Main Streamlit app
├── .gitignore      # Git ignore file
└── README.md
```

---

## 🚀 How to Run

### 1️⃣ Clone the repository
```bash
git clone https://github.com/tisha-rakholiya/Music-Mood-Analyzer
cd Music-Mood-Analyzer
```

### 2️⃣ Install dependencies
```bash
pip install streamlit requests python-dotenv matplotlib numpy
```

### 3️⃣ Set up your Groq API key
Create a `.env` file in the root folder:
```
GROQ_API_KEY=your_groq_api_key_here
```
Get your free API key at: [console.groq.com](https://console.groq.com)

### 4️⃣ Run the app
```bash
streamlit run music.py
```

---

## 🔍 How It Works

```
🎵 User pastes song lyrics
        ↓
🤖 Groq LLaMA model analyzes emotional content
        ↓
🎭 Mood detected + emotion scores calculated
        ↓
📊 Radar chart visualization rendered
        ↓
🎯 5 personalized song recommendations generated
        ↓
🟢 Direct Spotify search links provided
```

---

## 👩‍💻 Author

**Tisha Rakholiya**
BTech CSE (AI & Data Science) | ITM SLS Baroda University | Surat, Gujarat

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0077B5?style=flat&logo=linkedin)](https://www.linkedin.com/in/tisha-rakholiya)
[![GitHub](https://img.shields.io/badge/GitHub-Follow-181717?style=flat&logo=github)](https://github.com/tisha-rakholiya)

---

<div align="center">
⭐ If you liked this project, please star it!
</div>
