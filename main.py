import requests
from bs4 import BeautifulSoup
from urllib.parse import quote_plus
from spotify_scraper import SpotifyClient
import yt_dlp
import json
import time

#Cameron Fensome Started 2026-10-25 Ended 2026-11-29
#For converting spotify playlists to mp3s


def load_config():
    with open("config.json", "r") as file:
        return json.load(file) #Config file for it
    

config = load_config()



def GetSpotifyPlaylist():
    playlist_url = input("Paste your playlist URL: ").strip()

    with SpotifyClient() as client:
        playlist = client.get_playlist(playlist_url, max_tracks=None)

        # A diconary 
        songs = [
        {
            "name": item.track.name,
            "artist": ", ".join(a.name for a in item.track.artists)
        }
        for item in playlist.tracks
        if item.track is not None
    ]

    return songs


video_links = []

def getYT(song):

    query = (
        song["name"] + " " +
        song["artist"] + " " +
        config["youtube"]["search_suffix"]
    )

    ydl_opts = {
        "quiet": config["youtube"]["quiet"],
        "extract_flat": True
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(
            f"ytsearch{config['youtube']['search_limit']}:{query}",
            download=False
        )

        entries = info.get("entries", [])

        if entries:
            return entries[0].get("url")

    return None
    
video_links = []

Lis = GetSpotifyPlaylist()

for i in Lis:
    link = getYT(i)

    if link:
        video_links.append(link)

print(video_links)

def yyt_dlp(link):

    ydl_opts = {
        "format": "bestaudio/best",

        "outtmpl": (
            config["download"]["output_folder"]
            + "/%(title)s.%(ext)s"
        ),

        "ffmpeg_location": config["ffmpeg"]["location"],

        "overwrites": config["download"]["overwrite"],

        "postprocessors": [{
            "key": "FFmpegExtractAudio",
            "preferredcodec": config["download"]["format"],
            "preferredquality": config["download"]["quality"]
        }]
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([link])
        
        
for i in video_links:
    time.sleep(1)
    yyt_dlp(i)
    