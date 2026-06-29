import random
from history_manager import load_history, add_to_history, reset_history

def pick_album(albums):
    history = load_history()
    already_seen = set(history)
    remaining = [a for a in albums if a["Album"] not in already_seen]
    if not remaining:
        print("All albums seen! Resetting...")
        history = reset_history()
        remaining = albums
    chosen = random.choice(remaining)
    add_to_history(history, chosen)
    return chosen