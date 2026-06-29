from data_loader import load_albums
from ui import create_window

albums = load_albums("Essential Albums.xlsx")
create_window(albums)