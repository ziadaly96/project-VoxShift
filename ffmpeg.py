import subprocess
import os
import json

def extract_audio(video_path, audio_path):
    subprocess.run(["ffmpeg", "-y", "-i", video_path,
                     "-vn","-ac","1","-ar","16000",
                       "-acodec", "pcm_s16le", audio_path])
    
def path_duration(path):
    result = subprocess.run(["ffprobe", "-v", "error", "-show_entries", 
                             "format=duration", "-of", "json", path], 
                             stdout=subprocess.PIPE, stderr= subprocess.PIPE, text=True)
    duration = json.loads(result.stdout)["format"]["duration"]
    return float(duration)

    
    

def merge_audio(video_path,newaudio_clean_path , newaudio_path, filename):
    video_duration = path_duration(video_path)
    audio_duration = path_duration(newaudio_path)

    if (audio_duration / video_duration) > 2:
        speed = 2
    elif (audio_duration / video_duration) < 0.5:
        speed = 0.5
    else:
        speed = audio_duration / video_duration

    # clean the audio file and make suitable wav file 44.1khz mono
    subprocess.run(["ffmpeg", "-y", "-i", newaudio_path, 
                    "-ac", "1", "-ar", "44100", "-filter:a",
                     f"atempo={speed}", "-acodec"
                    , "pcm_s16le", newaudio_clean_path])


    final_path = os.path.join("static/output", f"{filename}_new.mp4")

    # merging video with clean audio
    subprocess.run(["ffmpeg", "-y", "-i", video_path,
                     "-i", newaudio_clean_path, "-map", 
                     "0:v", "-map", "1:a", "-c:v", "copy",
                       final_path])
    return final_path