import requests
from PIL import Image, ImageTk
from io import BytesIO

def fetch_album_art(artist, album, size=300):
    try:
        query = f"{artist} {album}".replace(" ", "+")
        url = f"https://itunes.apple.com/search?term={query}&media=music&entity=album&limit=1"
        
        response = requests.get(url, timeout=5)
        data = response.json()

        if not data["results"]:
            return None

        art_url = data["results"][0]["artworkUrl100"]
        art_url = art_url.replace("100x100", f"{size}x{size}")

        img_response = requests.get(art_url, timeout=5)
        img = Image.open(BytesIO(img_response.content))
        img = img.resize((size, size), Image.LANCZOS)

        return img

    except Exception:
        return None