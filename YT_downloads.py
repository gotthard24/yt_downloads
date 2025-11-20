import yt_dlp

url = 'https://youtu.be/LS-bve7SBKs?si=wxXWsPDivPabrB48' # ссылка на видео
name = 'plaska_duraka.mp3' # название файла

ydl_opts = {
    'format': 'bestaudio/best',
    'outtmpl': name, 
    'postprocessors': [{
        'key': 'FFmpegExtractAudio',
        'preferredcodec': 'mp3',
        'preferredquality': '192', 
    }],
}

with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    ydl.download([url])

