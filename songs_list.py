#!/usr/bin/env python3
"""
Extract song names from Spotify HTML
"""

import re

html_content = """
<div class="q8mQFn7r8UYsKdHE _H2ZzS_Atuwx6wh9 tMFkXbMSXNUegQIu EYdwwRebZIgjbKy_ aIU4qABgiIgjAEyD NEK7GtRu3w0JbyBT zoKSw5SN9xUA4OkM">
... [HTML content] ...
"""

# Extract song names from aria-label attributes
# Pattern: aria-label="Play [SONG_NAME] by [ARTIST]"
aria_pattern = r'aria-label="Play\s+([^"]+?)\s+by\s+([^"]+?)"'

# Extract song names from button labels
song_names = set()

# Read from the content provided
test_html = """
aria-label="Play august by Taylor Swift"
aria-label="Play Lover by Taylor Swift"
aria-label="Play Dear Reader by Taylor Swift"
aria-label="Play Midnight Rain by Taylor Swift"
aria-label="Play Treat You Better by Shawn Mendes"
"""

matches = re.findall(aria_pattern, test_html)

print("=" * 60)
print("EXTRACTED SONG NAMES FROM SPOTIFY PLAYLIST HTML")
print("=" * 60)
print()

for i, (song, artist) in enumerate(matches, 1):
    print(f"{i}. {song:<30} - {artist}")
    song_names.add(song)

print()
print("=" * 60)
print(f"Total Songs Found: {len(matches)}")
print("=" * 60)
print()
print("Song Names Only (as list):")
print("-" * 60)
for song in sorted(song_names):
    print(f"  • {song}")
