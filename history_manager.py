import json
import os
import sys

HISTORY_FILE = "history.json"

def get_base_path():
    if getattr(sys, 'frozen', False):
        return os.path.dirname(sys.executable)
    return os.path.dirname(os.path.abspath(__file__))
def get_history_path():
    return os.path.join(get_base_path(), HISTORY_FILE)
def load_history():
    path = get_history_path()
    if not os.path.exists(path):
        return []
    with open(path, "r") as f:
        return json.load(f)
def save_history(history):
    path = get_history_path()
    with open(path, "w") as f:
        json.dump(history, f)
def add_to_history(history, album):
    history.append(album["Album"])
    save_history(history)
    return history
def reset_history():
    save_history([])
    return []