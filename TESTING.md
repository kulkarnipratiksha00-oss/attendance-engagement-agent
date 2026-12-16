# Testing & Validation

## Test Environment

- Windows laptop, built-in webcam and microphone
- Python, OpenCV, sounddevice, pandas, Streamlit
- Each test ran `python agent.py` for about 25 seconds

## Test Results

| # | Test case | Expected result | Actual result | Status |
|---|-----------|-----------------|---------------|--------|
| 1 | Face visible and talking | High attention and participation, "continue" suggestion | Attention 100%, Participation 39%, engagement about 76%, suggestion: continue | Pass |
| 2 | Face away from camera and silent | Low attention and low participation, break or poll suggestion | Attention 52%, Participation 0%, suggestion: start a quick poll | Pass |
| 3 | Camera covered (edge case) | No crash, attention drops | Attention 0%, Participation 3%, no crash | Pass |

## Known Limitations

- Face detection uses Haar cascade, so it works best with frontal faces and good lighting.
- Individual students are not identified; the system counts faces.
- Audio analysis measures volume, so loud background noise can be counted as speech.