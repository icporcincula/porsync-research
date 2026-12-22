from pathlib import Path
import json
import re


def deliver(folder, event_log, files):
    """Preserve a file from pi or materialize a complete final Markdown brief verbatim."""
    path = folder / "BRIEF.md"
    if path.is_symlink():
        return None
    if path.exists():
        if not path.is_file():
            return None
        text = path.read_text(encoding="utf8")
        return "file" if 0 < len(text.split()) < 400 else None
    final = None
    with event_log.open(encoding="utf8") as stream:
        for line in stream:
            event = json.loads(line)
            if event.get("type") == "message_end" and event["message"].get("role") == "assistant":
                final = event["message"]
    if not final or final.get("stopReason") != "stop" or final.get("errorMessage"):
        return None
    blocks = [b["text"] for b in final["content"] if b.get("type") == "text"]
    if len(blocks) != 1:
        return None
    text = blocks[0]
    if not re.match(r"(?i)^\s*#{1,3}\s+(?:implementation\s+)?brief\b", text):
        return None
    if not 0 < len(text.split()) < 400 or not all(f in text for f in files):
        return None
    if not all(re.search(pattern, text, re.I) for pattern in
               (r"\bplan\b", r"pitfall|edge case|risk", r"verif|testing|tests")):
        return None
    if not 3 <= len(re.findall(r"(?m)^\s*\d+[.)]\s+", text)) <= 6:
        return None
    with path.open("xb") as out:
        out.write(text.encode("utf8"))
    return "final_message"
