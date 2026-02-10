import requests
import re
import os

# Get URL from user
url = input("Enter YouTube URL: ").strip()

# Extract video ID
video_id = re.search(r'(?:youtube\.com\/watch\?v=|youtu\.be\/)([^&?\n]+)', url).group(1)

# Get video page
response = requests.get(f'https://www.youtube.com/watch?v={video_id}')
html = response.text

# Find stream URL (simplified - may need updating)
match = re.search(r'"url":"(https://[^"]*googlevideo[^"]+)"', html)
if match:
    stream_url = match.group(1).replace('\\u0026', '&')
    
    # Download
    response = requests.get(stream_url, stream=True)
    with open(f'{video_id}.mp4', 'wb') as f:
        for chunk in response.iter_content(chunk_size=8192):
            f.write(chunk)
    print(f"Downloaded: {video_id}.mp4")
else:
    print("Could not find video stream")
