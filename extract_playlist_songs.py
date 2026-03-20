import re
import json
import html as html_lib

# Read the HTML file
html_file = "/Users/rojamogili/Downloads/English - playlist by Roja Mogili _ Spotify.html"

with open(html_file, 'r', encoding='utf-8') as f:
    html_content = f.read()

songs = []

# Extract from aria-label - format is "Play SONG_NAME by ARTIST"
# Pattern: aria-label="Play ... by ..."
aria_label_pattern = r'aria-label="Play ([^"]+) by ([^"]+)"'
matches = re.findall(aria_label_pattern, html_content)

# Convert to set to remove duplicates (in case same song appears multiple times)
seen_songs = set()
for song_name, artist_name in matches:
    # Decode HTML entities
    song_name = html_lib.unescape(song_name)
    artist_name = html_lib.unescape(artist_name)
    
    song_key = (song_name, artist_name)
    if song_key not in seen_songs:
        songs.append({
            'title': song_name,
            'artist': artist_name
        })
        seen_songs.add(song_key)

# Sort by song title
songs.sort(key=lambda x: x['title'].lower())

# Display results
print(f"Total songs found: {len(songs)}\n")
print("Songs list:")
print("-" * 100)

for i, song in enumerate(songs, 1):
    print(f"{i:3d}. {song['title']:<50} - {song['artist']}")

# Create a simple Python list format
print("\n" + "=" * 100)
print("Python List Format:")
print("=" * 100)

songs_list_simple = [f"{song['title']} by {song['artist']}" for song in songs]
print("songs = [")
for song in songs_list_simple:
    print(f"    '{song}',")
print("]")

# Also save as JSON
with open('/Users/rojamogili/my-work/apps/music_app/playlist_songs.json', 'w', encoding='utf-8') as f:
    json.dump(songs, f, indent=2, ensure_ascii=False)

print("\n✓ Songs saved to playlist_songs.json")

# Save as Python file
with open('/Users/rojamogili/my-work/apps/music_app/playlist_songs.py', 'w', encoding='utf-8') as f:
    f.write("# Spotify Playlist Songs\n")
    f.write("# Extracted from: English - playlist by Roja Mogili\n\n")
    f.write("songs = [\n")
    for song in songs:
        f.write(f"    {{\n")
        f.write(f"        'title': '{song['title'].replace(chr(39), chr(92) + chr(39))}',\n")
        f.write(f"        'artist': '{song['artist'].replace(chr(39), chr(92) + chr(39))}'\n")
        f.write(f"    }},\n")
    f.write("]\n")

print("✓ Songs saved to playlist_songs.py")

# Display results
print(f"Total songs found: {len(songs)}\n")
print("Songs list:")
print("-" * 80)

for i, song in enumerate(songs, 1):
    print(f"{i}. {song['title']} - {song['artist']}")

# Create a simple Python list format
print("\n" + "=" * 80)
print("Python List Format:")
print("=" * 80)

songs_list_simple = [f"{song['title']} by {song['artist']}" for song in songs]
print("songs = [")
for song in songs_list_simple:
    print(f"    '{song}',")
print("]")

# Also save as JSON
import json
with open('/Users/rojamogili/my-work/apps/music_app/playlist_songs.json', 'w', encoding='utf-8') as f:
    json.dump(songs, f, indent=2, ensure_ascii=False)

print("\n✓ Songs saved to playlist_songs.json")
