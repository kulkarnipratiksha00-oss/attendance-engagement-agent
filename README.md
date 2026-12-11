# Multimodal Attendance & Engagement Agent

An offline, privacy-preserving classroom intelligence system. It tracks attendance with computer vision, measures participation with audio processing, and uses rule-based agent logic to generate teaching suggestions.

## Features
- Face-based attendance (marked present only after 5 seconds of continuous detection)
- Audio participation score from speech vs silence
- Engagement score: 60% attention + 40% participation
- Agent that suggests teaching actions (poll, break, continue)
- Session analytics, trend detection, and chart
- Streamlit dashboard
- Runs fully offline, with no video or audio uploaded anywhere

## Tech Stack
Python, OpenCV, sounddevice, NumPy, pandas, matplotlib, Streamlit

## Project Structure
- `vision.py`: face detection and attendance log
- `audio.py`: mic-based participation score
- `agent.py`: combines vision and audio, gives suggestions
- `analytics.py`: session report and chart
- `app.py`: Streamlit dashboard

## How to Run
```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python vision.py
python agent.py
python analytics.py
streamlit run app.py
```
Press `q` on the video window to stop.

## How It Works
1. The camera detects faces; attention is the percentage of time a face is visible.
2. The mic is calibrated to room noise; participation is the percentage of time speech is detected.
3. Engagement = 0.6 x attention + 0.4 x participation, calculated every 10 seconds.
4. Rules choose a suggestion, e.g. low attention leads to "ask a question or take a break".
5. Analytics summarizes averages, best and weakest moments, and the trend.

## Future Improvements
- Head pose and eye tracking with MediaPipe
- Recognizing individual students
- Speech-to-text for discussion topics
- LLM-generated teaching feedback