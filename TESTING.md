# Testing & Validation

## Test Environment
- Windows laptop, built-in webcam and microphone
- Python, OpenCV, sounddevice, pandas, Streamlit
- Each test ran `python agent.py` for about 25 seconds

## Test Results

| # | Test case | Expected result | Actual result | Status |
|---|-----------|-----------------|---------------|--------|
| 1 | Face visible and talking | High attention and participation, "continue" suggestion | 
Attention 98% | Participation 54% | Engagement 80% -> Great engagement: continue the current activity
Attention 100% | Participation 39% | Engagement 76% -> Great engagement: continue the current activity
| 2 | Face away from camera and silent | Low attention and low participation, break or poll 
Attention 17% | Participation 0% | Engagement 10% -> Low attention: ask a question or take a short break
Attention 52% | Participation 0% | Engagement 31% -> Low participation: start a quick poll or discussion
| 3 | Camera covered (edge case) | No crash, attention drops | 
Attention 0% | Participation 3% | Engagement 1% -> Low attention: ask a question or take a short break

## Known Limitations
- Face detection uses Haar cascade, so it works best with frontal faces and good lighting.
- Individual students are not identified; the system counts faces.
- Audio analysis measures volume, so loud background noise can be counted as speech.