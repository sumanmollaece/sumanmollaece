from datetime import datetime
from zoneinfo import ZoneInfo
from pathlib import Path

readme = Path("README.md")
content = readme.read_text(encoding="utf-8")

now = datetime.now(ZoneInfo("Asia/Kolkata"))
hour = now.hour

if 5 <= hour < 12:
    greeting = "Good morning"
elif 12 <= hour < 17:
    greeting = "Good afternoon"
else:
    greeting = "Good evening"

line = f"## {greeting}! 👋 Welcome to my GitHub profile."
start = "<!-- TIME_GREETING_START -->"
end = "<!-- TIME_GREETING_END -->"

before, remainder = content.split(start, 1)
_, after = remainder.split(end, 1)
updated = before + start + "\\n" + line + "\\n" + end + after

if updated != content:
    readme.write_text(updated, encoding="utf-8")
