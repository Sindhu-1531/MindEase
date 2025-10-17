import streamlit as st
from nltk.sentiment.vader import SentimentIntensityAnalyzer
import nltk
import random

nltk.download('vader_lexicon')
analyzer = SentimentIntensityAnalyzer()

st.set_page_config(page_title="MindEase - Emotional Insight Coach", page_icon="🧠", layout="centered")
st.markdown("<h1 style='text-align:center; color:#ff75c3;'>🧠 MindEase - Emotional Insight Coach</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center;'>Understand what went wrong, why it happened, and how to handle it better next time.</p>", unsafe_allow_html=True)

st.write("### How was your day? Write a few lines below 👇")
user_input = st.text_area("Describe your day", height=120)

# Updated trigger mapping (includes emotional language)
triggers = {
    "work": ["boss", "office", "work", "meeting", "project", "deadline"],
    "relationship": ["friend", "partner", "love", "fight", "argue", "family", "ignored", "avoid"],
    "self-esteem": ["failed", "useless", "dumb", "not good", "mistake", "insecure", "cry", "cried", "worthless"],
    "health": ["tired", "sleep", "sick", "weak", "headache", "pain"],
    "motivation": ["lazy", "bored", "stuck", "unproductive", "burnout", "drained"],
    "success": ["achieved", "promotion", "won", "completed", "happy"],
    "emotional-overload": ["cry", "cried", "hurt", "angry", "sad", "disappointed", "ignored", "alone", "dumping", "stressed"]
}

# Reflection and action prompts
reflection_prompts = {
    "work": [
        "What made work feel stressful today — the task itself or the people around you?",
        "Was there something you could control or communicate differently?",
    ],
    "relationship": [
        "Did the issue come from misunderstanding or unmet expectations?",
        "Is there something you wanted to express but didn’t?",
    ],
    "self-esteem": [
        "Are you being too harsh on yourself compared to how you treat others?",
        "What’s one thing you handled better than before?",
    ],
    "health": [
        "Have you given your body enough rest lately?",
        "Is there a small habit that could make tomorrow easier — like better sleep or hydration?",
    ],
    "motivation": [
        "Do you think the lack of motivation comes from fatigue or lack of clarity?",
        "What’s one tiny thing you can complete right now to feel better?",
    ],
    "success": [
        "What part of this success makes you most proud?",
        "How can you sustain this momentum tomorrow?",
    ],
    "emotional-overload": [
        "Did you take on too much emotional weight from others today?",
        "What can you do to set boundaries or protect your peace next time?",
        "Is there someone who listens to you the way you listen to others?",
    ]
}

actions = {
    "work": [
        "Step away for a few minutes — take a walk or do deep breathing.",
        "Write down one thing you learned today, even from a tough situation.",
    ],
    "relationship": [
        "Try to express how you felt calmly — don’t hold it in.",
        "Do something kind for that person or for yourself.",
    ],
    "self-esteem": [
        "Write down three things you did right this week.",
        "Talk to a friend who uplifts you — get an outside view.",
    ],
    "health": [
        "Stretch, hydrate, and give your body a break — it’s been asking for it.",
        "Try to sleep 30 minutes earlier today.",
    ],
    "motivation": [
        "Start with a 5-minute task — momentum builds motivation.",
        "Revisit your goals; maybe they need re-aligning with what excites you.",
    ],
    "success": [
        "Celebrate your effort, not just the outcome.",
        "Share your joy with someone — positivity grows when shared.",
    ],
    "emotional-overload": [
        "Step back — you don’t have to fix everyone’s problems. Protect your own space.",
        "Journal what upset you — it helps your mind release the burden.",
        "Spend 15 minutes doing something that’s only for *you*.",
    ]
}

if st.button("Analyze My Mood"):
    if user_input.strip():
        sentiment = analyzer.polarity_scores(user_input)
        compound = sentiment["compound"]

        if compound >= 0.6:
            mood = "Very Good"
        elif 0.2 <= compound < 0.6:
            mood = "Good"
        elif -0.2 <= compound < 0.2:
            mood = "Average"
        elif -0.6 <= compound < -0.2:
            mood = "Bad"
        else:
            mood = "Very Bad"

        st.subheader(f"Detected Mood: {mood}")

        detected_triggers = []
        for key, words in triggers.items():
            if any(w in user_input.lower() for w in words):
                detected_triggers.append(key)

        # Improved fallback: based on mood type, not random
        if detected_triggers:
            main_trigger = detected_triggers[0]
            st.write(f"**Possible Triggers:** {', '.join(detected_triggers).title()}")
        else:
            if mood in ["Bad", "Very Bad"]:
                main_trigger = "emotional-overload"
            elif mood == "Average":
                main_trigger = "motivation"
            else:
                main_trigger = "success"
            st.write(f"**Possible Triggers:** (Not clear, inferred as {main_trigger})")

        reflection = random.choice(reflection_prompts[main_trigger])
        action = random.choice(actions[main_trigger])

        st.markdown("---")
        st.write(f"🪞 **Reflection Question:** {reflection}")
        st.write(f"🎯 **Real-world Action:** {action}")
        st.success("Thanks for reflecting. Growth starts with awareness 💙")
    else:
        st.warning("Please write something about your day first!")
