import re

with open('/home/armagedon/damasco-sinergy-mvp/frontend/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Regex for emojis
emoji_pattern = re.compile(
    '['
    '\U0001f600-\U0001f64f'  # emoticons
    '\U0001f300-\U0001f5ff'  # symbols & pictographs
    '\U0001f680-\U0001f6ff'  # transport & map symbols
    '\U0001f1e0-\U0001f1ff'  # flags
    '\U00002700-\U000027bf'  # dingbats
    '\U00002600-\U000026ff'  # miscellaneous symbols
    '\U0001f900-\U0001f9ff'  # supplemental symbols
    '\U0001fa00-\U0001faff'  # symbols and pictographs extended
    '\U00002b50-\U00002b50'  # star
    ']+', re.UNICODE
)

matches = emoji_pattern.findall(content)
unique_matches = set(matches)
print("Detected Emojis:", unique_matches)
for m in unique_matches:
    lines = [i+1 for i, line in enumerate(content.split('\n')) if m in line]
    print(f"Emoji: {m} on lines: {lines}")
