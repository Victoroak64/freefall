from freefall.commands import parse_line
from freefall.providers.gemini_computer_use import action_to_lines
def show(src, line): print(f"{src:34} {line!r:18} {parse_line(line)}")
for l in ("press cmd+`", "press `", "hold `", "release `"): show("model line", l)
for a, args in (("key_combination", {"keys": "command+grave"}), ("press_key", {"key": "grave"}), ("key_down", {"key": "grave"}), ("key_up", {"key": "grave"})):
    try:
        for l in action_to_lines(a, args, width=1280, height=800): show(f"gemini {a}", l)
    except Exception as e: print(a, repr(e))
