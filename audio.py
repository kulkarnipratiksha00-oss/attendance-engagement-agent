import sounddevice as sd
import numpy as np
import csv
import time

SAMPLE_RATE = 16000
CHUNK_SEC = 1          
DURATION = 30          
WINDOW = 10           


def record_chunk():
    audio = sd.rec(int(CHUNK_SEC * SAMPLE_RATE),
                   samplerate=SAMPLE_RATE, channels=1, dtype="float32")
    sd.wait()
    return audio.flatten()


def loudness(chunk):
    return float(np.sqrt(np.mean(chunk ** 2)))   

if __name__ == "__main__":
    print("Calibrating... stay quiet for 3 seconds")
    noise = [loudness(record_chunk()) for _ in range(3)]
    threshold = max(np.mean(noise) * 2.5, 0.01)
    print(f"Threshold set to {threshold:.4f}. Start talking!")

    log = []
    window_flags = []

    for sec in range(DURATION):
        vol = loudness(record_chunk())
        speaking = vol > threshold
        window_flags.append(speaking)
        print(f"{sec+1:>2}s  volume={vol:.4f}  {'SPEECH' if speaking else 'silence'}")

        if len(window_flags) == WINDOW:
            score = round(100 * sum(window_flags) / WINDOW)
            print(f">>> Participation score: {score}%")
            log.append((time.strftime("%H:%M:%S"), round(vol, 4), score))
            window_flags = []

    with open("audio_log.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["time", "volume", "participation_score"])
        w.writerows(log)
    print("Saved audio_log.csv")