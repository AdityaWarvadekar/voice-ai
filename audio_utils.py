import speech_recognition as sr
import tempfile

def record_until_silence(
    silence_duration: float = 3.0,
    sample_rate: int = 16000,
    energy_threshold: int = 300,
) -> str:
    """
    Records audio from the microphone and stops after `silence_duration`
    seconds of silence. Returns the path to a temporary WAV file.

    Prints whatever the user said (via Google's free API) alongside saving
    the raw audio for Whisper to process properly.
    """
    recognizer = sr.Recognizer()

    recognizer.pause_threshold = silence_duration

    # Threshold tuned for noisy environmnet
    recognizer.energy_threshold = energy_threshold

    recognizer.dynamic_energy_threshold = True

    with sr.Microphone(sample_rate=sample_rate) as source:
        print("Calibrating for ambient noise... (1 second)")
        recognizer.adjust_for_ambient_noise(source, duration=1)

        print(f"Listening... (will stop after {silence_duration}s of silence)")
        audio = recognizer.listen(source)   # blocks until silence is detected

    try:
        # Comparing stt quality with google api
        quick_text = recognizer.recognize_google(audio)
        print(f"[Heard]: {quick_text}")
    except sr.UnknownValueError:
        print("[Heard]: (could not understand audio)")
    except sr.RequestError:
        print("[Heard]: (Google Speech unavailable, skipping quick-print)")

    raw_data = audio.get_wav_data(
        convert_rate=sample_rate,   
        convert_width=2,           
    )

    temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".wav")
    temp_file.write(raw_data)
    temp_file.close()

    return temp_file.name