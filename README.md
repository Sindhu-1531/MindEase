# MindEase - Emotional Insight Coach

MindEase is an AI-powered emotional insight coach that helps users reflect on their day, understand what went wrong, and identify how to handle similar situations better next time.

## Features
- Detects your mood (Very Good → Very Bad)
- Identifies possible emotional triggers (work, relationships, self-esteem, etc.)
- Generates reflection questions to encourage self-awareness
- Suggests practical, real-world actions for improvement

## Tech Stack
- **Streamlit** – for the interactive web app
- **NLTK (VADER)** – for sentiment analysis
- **Python** – for logic and processing

## Installation & Usage
1. Clone this repository:
   ```bash
   git clone https://github.com/Sindhu-1531/MindEase.git
   cd MindEase

2. Install dependencies:

    pip install -r requirements.txt


3. Run the app:

streamlit run mindease_app.py

 Example Outputs

Input: “I cried a lot today because everyone dumped their stuff on me.”
Output:

Mood: Bad 

Trigger: Emotional-overload

Reflection: “Did you take on too much emotional weight from others today?”

Action: “Step back — you don’t have to fix everyone’s problems. Protect your own space.”

Vision: Unlike typical chatbots that comfort users, MindEase focuses on coaching.
It helps users build awareness, not dependence, encouraging real emotional growth.