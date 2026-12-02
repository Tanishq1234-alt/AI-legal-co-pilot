import re

with open("data/Corpus-TXT/00782839aac5f3edc5ddeaf9642d454b.txt", "r") as f:
    text = f.read()

print("Original length:", len(text))
print("Original newlines:", text.count('\n'))

pattern = re.compile(
    r'\s+(?='
    r'(?:Section|SECTION|Article|ARTICLE)\s+\d+'
    r'|(?:\d{1,2}\.)\s+[A-Z]'
    r'|\([a-z]\)\s+'
    r')'
)

segments = pattern.split(text)

valid_segments = []
for s in segments:
    s = s.strip()
    if len(s) > 50:
        valid_segments.append(s)

print(f"Number of segments: {len(valid_segments)}")
for i, s in enumerate(valid_segments[:5]):
    print(f"\n--- Segment {i+1} ({len(s)} chars) ---")
    print(s[:200] + "...")
