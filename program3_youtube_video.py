from pytubefix import YouTube
from pytubefix.exceptions import VideoUnavailable, RegexMatchError
youtube_url = input("Enter the YouTube video URL: ")
try:
    yt = YouTube(youtube_url)
    yt.check_availability()
    print("The video is available for download.")
    location = input("Enter the location to save the video (leave blank for current directory): ")
    if not location:
        location = "."
    stream=yt.streams.get_highest_resolution()
    stream.download(output_path=location)
    print("Video downloaded successfully.")
except VideoUnavailable:
    print("The video is unavailable for download.")
except RegexMatchError:
    print("Invalid YouTube video URL.")
except Exception as e:
    print(f"An error occurred: {e}")    
    
