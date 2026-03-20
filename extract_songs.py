#!/usr/bin/env python3

from html.parser import HTMLParser
import re

# Read the HTML file
with open('untitled:Untitled-1'.split(':')[1] if ':' in 'untitled:Untitled-1' else 'Untitled-1', 'r') as f:
    html_content = f.read()

# Extract song names using regex pattern
# Pattern looks for song titles in the specific divs
pattern = r'<div class="e-91000-text encore-text-body-medium encore-internal-color-text-base lkqOvzjBxm0err2b standalone-ellipsis-one-line" data-encore-id="text" dir="auto">([^<]+)</div>'

matches = re.findall(pattern, html_content)

# Also extract from aria-label which contains song name and artist
aria_pattern = r'aria-label="Play ([^"]+) by'
aria_matches = re.findall(aria_pattern, html_content)

print("Songs extracted from aria-label attributes:")
print("-" * 50)
for i, song in enumerate(aria_matches, 1):
    print(f"{i}. {song}")

print("\n\nSongs extracted from div content:")
print("-" * 50)
for i, song in enumerate(matches, 1):
    print(f"{i}. {song}")
