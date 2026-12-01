
# Spotify To MP3

**A Python-based Spotify playlist audio downloader.**

Spotify To MP3 retrieves track information from Spotify playlists, searches YouTube for matching audio sources, and uses FFmpeg to convert audio into MP3 files.
For some reason one of the LIBs dont work on any machines other than mine

## Features

- Spotify playlist support
- Automatic YouTube audio searching
- MP3 audio conversion using FFmpeg
- Configurable audio quality
- Custom download directories
- Playlist track processing
- Customisable application settings

## Requirements

- Python 3.11 or newer
- FFmpeg
- Internet connection

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/jomam23/Spotify-To-MP3.git
```

### 2. Navigate to the project directory

```bash
cd Spotify-To-MP3
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure FFmpeg

Make sure FFmpeg is installed and accessible.

Configure its location in your configuration file if required.

## Usage

Start the application:

```bash
python Main.py
```

Paste your Spotify playlist URL when prompted.

Spotify to MP3 will retrieve the playlist tracks, search YouTube for matching audio sources, and process the available results.

## Configuration

Spotify to MP3 supports configurable settings to customise how the application operates.

Some configurable options include:

| Setting | Description |
|---|---|
| Audio format | Choose the output format |
| Audio quality | Set the audio bitrate |
| Output directory | Choose where files are saved |
| FFmpeg location | Specify your FFmpeg installation |
| Search suffix | Customise YouTube search terms |
| Search limit | Set the number of search results |

See `config.example.json` for an example configuration.

## Technologies Used

- [Python](https://www.python.org/)
- [Spotify Scraper](https://pypi.org/)
- [yt-dlp](https://github.com/yt-dlp/yt-dlp)
- [FFmpeg](https://ffmpeg.org/)
- [Requests](https://requests.readthedocs.io/)
- [Beautiful Soup](https://www.crummy.com/software/BeautifulSoup/)


## Disclaimer

Spotify to MP3 is an independent project and is not affiliated with, endorsed by, or associated with Spotify or YouTube.

This software is intended for educational purposes and lawful use only.

Users are responsible for ensuring their use of this software complies with applicable copyright laws and platform terms of service.

Do not download or distribute copyrighted material without the necessary permissions.

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for more information.

---

**Developed by Cameron Fensome**
