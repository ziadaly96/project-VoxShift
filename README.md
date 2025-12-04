# YOUR PROJECT TITLE
#### Video Demo:  <[URL HERE](https://youtu.be/ch7_gCBnP1w)>
#### Description:
VoxShift is a web application that allows users to translate the audio of any uploaded video into a different language while keeping the output synchronized and clean. Although I originally planned to use ElevenLabs to mimic each speaker’s voice, the service was beyond my budget, so I replaced it with a combination of open-source and free tools.

The system begins by extracting the audio track from the uploaded video using FFmpeg and converting it into a format suitable for analysis. This audio is then processed with Whisper, which converts speech to text and returns a JSON file from which the transcribed text is extracted. The text is translated into the user’s chosen language using Deep Translator, and then Google Text-to-Speech is used to regenerate spoken audio in that language.

Because translation often changes the duration of the audio, I use FFprobe to measure the length of both the original video and the generated speech. This allows the program to adjust the speed of the new audio so that it matches the original video duration. Finally, FFmpeg merges the synchronized translated audio back into the video, producing a clean, time-aligned, multilingual output.

The project is organized into three Python files: app.py, helpers.py, and ffmpeg.py.

app.py
This is the main application file that handles routes, user input, and the flow of the translation process.

helpers.py
This file contains several support functions:

A languages.csv file that stores all supported languages and their codes, since Google TTS relies on code-based language identification.

A lookup(language) function that verifies whether the chosen language is supported by Whisper and Deep Translator, and returns its corresponding code.

A validate(filename) function that ensures the uploaded file has an acceptable format.

An apology() function that displays error messages when something goes wrong.

ffmpeg.py
This file handles all audio extraction, formatting, and merging tasks:

extract_audio(path) extracts audio from the input video and converts it to a format suitable for Whisper.

path_duration(path) uses FFprobe to calculate the duration of any audio or video file, which is essential for synchronization.

merge_audio() cleans the generated audio from Google TTS, adjusts its duration to match the video, and merges it back into the final output video.

I USED AI AT THE END SO THAT README.MD WOULD BE MORE RAPPED AND CLEARER IF THIS COULD MAKE A PROBLEM I STILL HAVE MY OWN EXPLANATION ITS THE SAME BUT WITH GRAMMATICAL AND PUNCTUATIONAL MISTAKES.
