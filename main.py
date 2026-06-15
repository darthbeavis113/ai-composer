print("====================================")
print("        AI COMPOSER v0.2")
print("====================================\n")

# -------------------------
# SONG MEMORY (our "brain")
# -------------------------
music_bible = {
    "artist": "Untitled Artist",
    "genre": "Electronic",
    "mood": "Atmospheric",
    "tempo_range": "120-128",
    "signature_sound": "Warm analog synths and deep bass"
}
song = {
    "name": "Untitled",
    "tempo": 120,
    "key": "C Major",
    "tracks": ["Kick", "Bass", "Pad"],
    "mood": "Neutral"
}

# -------------------------
# FUNCTIONS (tools the AI uses)
# -------------------------

def show_song():
    
    
    print("\n--- CURRENT SONG STATE ---")
    print("Name:", song["name"])
    print("Tempo:", str(song["tempo"]) + " BPM")
    print("Key:", song["key"])
    print("Mood:", song["mood"])
    print("Tracks:")
    for t in song["tracks"]:
        print("-", t)
    print("--------------------------\n")

def show_bible():

    print("\n===== MUSIC BIBLE =====")

    for key, value in music_bible.items():
        print(f"{key}: {value}")

    print("=======================\n")

def add_track(track_name):
    if track_name in song["tracks"]:
        print("Track already exists:", track_name)
    else:
        song["tracks"].append(track_name)
        print("Added track:", track_name)


def remove_track(track_name):
    if track_name in song["tracks"]:
        song["tracks"].remove(track_name)
        print("Removed track:", track_name)
    else:
        print("Track not found:", track_name)


def set_tempo(value):
    try:
        song["tempo"] = int(value)
        print("Tempo set to:", value)
    except:
        print("Invalid tempo value")


# -------------------------
# COMMAND LOOP (this is the magic)
# -------------------------

print("Type commands like:")
print("  add hi-hat")
print("  remove pad")
print("  set tempo 140")
print("  show")
print("  exit\n")

while True:
    command = input("> ").strip().lower()

    command = command.replace("please ", "")
    command = command.replace("can you ", "")
    command = command.replace("could you ", "")
    command = command.replace("would you ", "")

    if command == "exit":
        print("Exiting AI Composer...")
        break

    elif command == "show":
        show_song()

    elif command == "bible":
        show_bible()

    elif command.startswith("add "):
        track = command.replace("add ", "")
        add_track(track)

    elif command.startswith("remove "):
        track = command.replace("remove ", "")
        remove_track(track)

    elif command.startswith("set tempo "):
        value = command.replace("set tempo ", "")
        set_tempo(value)

    else:
        print("Unknown command:", command)
