# AI Voice Agent

- Uses OpenAI's whisper (Lightweight Base model) for speech to text
- Uses Kokoro for Text to Speech
- Uses gpt-oss via groq for response generation

## Setup

Python version = `3.12+`

1. Clone the Repository
2. Create Virtual Environment

    Windows: 
    ```bash
    python -m venv venv
    venv\Scripts\activate
    ```

    MacOS/Linux:
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ``` 

3. Install Dependencies using `pip install -r requirements.txt`

4. Install FFMPEG: 

    Windows

    Download FFmpeg:

    https://www.gyan.dev/ffmpeg/builds/

    Extract the folder

    Add ffmpeg/bin to PATH

    Verify:

    `ffmpeg -version`

    MacOS

    Using Homebrew:

    `brew install ffmpeg`

    Ubuntu / Debian

    ```bash 
    sudo apt update
    sudo apt install ffmpeg
    ```
5. Export API Key for Groq: 
    
    `export GROQ_API_KEY=<your-api-key>`
5. Run Application 

    ```
    streamlit run app.py

    ```
