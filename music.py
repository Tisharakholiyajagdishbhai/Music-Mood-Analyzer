import streamlit as st
import requests
import os
from dotenv import load_dotenv
import matplotlib.pyplot as plt
import numpy as np

load_dotenv()
API_KEY = os.getenv("GROQ_API_KEY")

st.set_page_config(page_title="AI Music Mood Analyzer", page_icon="🎵", layout="wide")

st.markdown("""
<style>
    .stButton>button {
        background-color: #9b59b6;
        color: white;
        font-size: 18px;
        padding: 10px 30px;
        border-radius: 10px;
        width: 100%;
    }
</style>
""", unsafe_allow_html=True)

st.markdown("<h1 style='text-align:center; color:#9b59b6;'>🎵 AI Music Mood Analyzer</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center; color:gray;'>Paste lyrics → AI detects mood → Get song recommendations</p>", unsafe_allow_html=True)
st.markdown("---")

# Sidebar
st.sidebar.title("🎵 About")
st.sidebar.info("""
**AI Music Mood Analyzer**
- Paste any song lyrics
- AI detects the mood
- Get personalized recommendations
- Emotion analysis visualization
""")
st.sidebar.markdown("**👩‍💻 Developer:** Tisha Rakholiya")
st.sidebar.markdown("**🎓 BTech CSE (AI & DS)**")

# Input
col1, col2 = st.columns(2)

with col1:
    st.markdown("### 📝 Paste Your Lyrics")
    lyrics = st.text_area("Enter song lyrics here...", height=200, 
                          placeholder="Paste any song lyrics here...")
    
    language = st.selectbox("🌍 Language", ["English", "Hindi", "Both"])
    genre = st.selectbox("🎸 Preferred Genre", 
                         ["Any", "Pop", "Rock", "Hip-Hop", "Classical", 
                          "Bollywood", "Jazz", "EDM"])

with col2:
    st.markdown("### 🎭 Or Describe Your Mood")
    mood_desc = st.text_area("How are you feeling?", height=100,
                              placeholder="e.g. I feel happy and energetic today...")
    
    st.markdown("### 🎯 What do you want?")
    purpose = st.selectbox("Purpose", [
        "Just analyzing mood",
        "Need motivational songs",
        "Need relaxing songs", 
        "Need party songs",
        "Need sad songs to cry",
        "Need focus/study songs"
    ])

st.markdown("---")

if st.button("🎵 Analyze Mood & Get Recommendations"):
    if not lyrics and not mood_desc:
        st.warning("⚠️ Please paste lyrics or describe your mood!")
    else:
        with st.spinner("🎵 AI is analyzing your mood..."):
            input_text = lyrics if lyrics else mood_desc
            
            prompt = f"""
            You are an expert music mood analyzer and recommendation system.
            
            Analyze this input: "{input_text}"
            Language preference: {language}
            Genre preference: {genre}
            Purpose: {purpose}
            
            Provide response in this EXACT format:
            
            MOOD: [One word - Happy/Sad/Energetic/Calm/Angry/Romantic/Melancholic/Motivated]
            
            MOOD_SCORE: [Scores out of 10 for each emotion]
            Happy: X/10
            Sad: X/10
            Energetic: X/10
            Calm: X/10
            Romantic: X/10
            
            ANALYSIS: [2-3 lines explaining the mood]
            
            RECOMMENDATIONS:
            1. Song name - Artist (reason why)
            2. Song name - Artist (reason why)
            3. Song name - Artist (reason why)
            4. Song name - Artist (reason why)
            5. Song name - Artist (reason why)
            
            SPOTIFY_SEARCH: [One search query for Spotify]
            
            COLOR: [One hex color that represents this mood]
            """
            
            try:
                response = requests.post(
                    "https://api.groq.com/openai/v1/chat/completions",
                    headers={"Authorization": f"Bearer {API_KEY}",
                             "Content-Type": "application/json"},
                    json={"model": "llama-3.3-70b-versatile",
                          "messages": [{"role": "user", "content": prompt}]}
                )
                result = response.json()['choices'][0]['message']['content']
                
                # Parse results
                lines = result.split('\n')
                mood = ""
                color = "#9b59b6"
                analysis = ""
                recommendations = []
                scores = {"Happy": 5, "Sad": 5, "Energetic": 5, "Calm": 5, "Romantic": 5}
                
                for i, line in enumerate(lines):
                    if line.startswith("MOOD:"):
                        mood = line.replace("MOOD:", "").strip()
                    elif line.startswith("COLOR:"):
                        color = line.replace("COLOR:", "").strip()
                    elif line.startswith("ANALYSIS:"):
                        analysis = line.replace("ANALYSIS:", "").strip()
                    elif any(f"{e}:" in line for e in scores.keys()):
                        for emotion in scores.keys():
                            if f"{emotion}:" in line:
                                try:
                                    score = int(line.split(":")[1].strip().split("/")[0])
                                    scores[emotion] = score
                                except:
                                    pass
                    elif line.strip().startswith(("1.", "2.", "3.", "4.", "5.")):
                        recommendations.append(line.strip())

                # Display Results
                st.markdown("---")
                
                # Mood Display
                col_r1, col_r2, col_r3 = st.columns(3)
                
                with col_r1:
                    st.markdown(f"""
                    <div style='background-color:{color}; padding:20px; border-radius:15px; text-align:center;'>
                        <h1 style='color:white; font-size:50px;'>🎭</h1>
                        <h2 style='color:white;'>Detected Mood</h2>
                        <h1 style='color:white;'>{mood}</h1>
                    </div>
                    """, unsafe_allow_html=True)
                
                with col_r2:
                    # Emotion Radar Chart
                    emotions = list(scores.keys())
                    values = list(scores.values())
                    
                    angles = np.linspace(0, 2*np.pi, len(emotions), endpoint=False).tolist()
                    values_plot = values + [values[0]]
                    angles += angles[:1]
                    
                    fig, ax = plt.subplots(figsize=(4, 4), subplot_kw=dict(polar=True))
                    ax.fill(angles, values_plot, color=color, alpha=0.25)
                    ax.plot(angles, values_plot, color=color, linewidth=2)
                    ax.set_xticks(angles[:-1])
                    ax.set_xticklabels(emotions, color='white', size=10)
                    ax.set_facecolor('#0e1117')
                    fig.patch.set_facecolor('#0e1117')
                    ax.tick_params(colors='white')
                    ax.set_ylim(0, 10)
                    st.pyplot(fig)
                
                with col_r3:
                    st.markdown("### 📊 Emotion Scores")
                    for emotion, score in scores.items():
                        st.write(f"{emotion}")
                        st.progress(score/10)

                # Analysis
                st.markdown("---")
                st.markdown("### 🔍 Mood Analysis")
                st.info(analysis)
                
                # Recommendations
                st.markdown("### 🎯 Recommended Songs")
                for rec in recommendations:
                    st.success(f"🎵 {rec}")
                
                # Spotify Link
                st.markdown("### 🟢 Listen on Spotify")
                spotify_query = mood + " " + genre
                spotify_url = f"https://open.spotify.com/search/{spotify_query.replace(' ', '%20')}"
                st.markdown(f"[🎵 Search '{mood} {genre}' on Spotify]({spotify_url})")
                    
            except Exception as e:
                st.error(f"Error: {e}")