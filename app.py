import os

from deep_translator import GoogleTranslator

from gtts import gTTS

from flask import Flask, render_template, request
from helpers import lookup, validate, apology, names


from ffmpeg import extract_audio, merge_audio
import whisper

model = whisper.load_model("small")


app = Flask(__name__)

# home page

@app.route("/", methods=["GET"])
def index():
        return render_template("index.html", languages = names)


@app.route("/analyze", methods=["POST"])
def analyze():
    language = request.form.get("language")
    file = request.files.get("file")

    # validate file
    if not file or file.filename == "":
        return apology("Please select file", 400)
    if not validate(file.filename):
        return apology("please upload a video or audio file!", 400)
    

    # validate language
    if not language:
        return apology("please type in language", 400)
    
    language_code = lookup(language)
    if not language_code:
         return apology("language is not supported", 400)

    # making the save path
    filepath=os.path.join("static/originals", file.filename)
    
    #saving the file in that path
    file.save(filepath)

    filename = file.filename.rsplit(".", 1)[0] 
    audio_path = os.path.join("static/temp", f"{filename}.wav")

    # extracting audio and saving it to a temporary file 
    extract_audio(filepath, audio_path)

    # transcripting audio
    transcription = model.transcribe(audio_path)
    TEXT = transcription["text"]

    # translating text to desired language
    translated_text = GoogleTranslator(source='auto', target=language_code).translate(TEXT)
    
    # generating speech
    text_to_speech = gTTS(text=translated_text, lang=language_code)
    newaudio_path = os.path.join("static/temp", f"{filename}_new.mp3")

    text_to_speech.save(newaudio_path)

    newaudio_clean_path = os.path.join("static/temp", f"{filename}_clean.wav")

    new_video_path = merge_audio(filepath, newaudio_clean_path, newaudio_path, filename)

    os.remove(audio_path)
    os.remove(newaudio_path)
    os.remove(newaudio_clean_path)
    
    return render_template("analyze.html", new_video = new_video_path, filename = f"{filename}_new.mp4")







    
    