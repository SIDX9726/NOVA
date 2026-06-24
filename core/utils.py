import re

def clean_text(text):
    if not text:
        return ""
    # Remove markdown symbols
    text = re.sub(r"[*#>`_]", "", text)
    # Replace bullets
    text = text.replace("■", "-")
    # Normalize spacing
    text = re.sub(r"\n{2,}", "\n", text)
    return text.strip()
