import re
import base64
import codecs
import unicodedata

# Common homoglyph substitutions (Cyrillic/Greek/fullwidth lookalikes → Latin)
HOMOGLYPH_MAP = {
    'а': 'a', 'А': 'A', 'е': 'e', 'Е': 'E', 'о': 'o', 'О': 'O',
    'р': 'p', 'Р': 'P', 'с': 'c', 'С': 'C', 'х': 'x', 'Х': 'X',
    'у': 'y', 'У': 'Y', 'і': 'i', 'І': 'I', 'ѕ': 's', 'Ѕ': 'S',
    'ј': 'j', 'Ј': 'J', 'ⅰ': 'i', 'ⅼ': 'l',
    '𝐚':'a','𝐛':'b','𝐜':'c','𝐝':'d','𝐞':'e','𝐡':'h','𝐢':'i',
    '𝐤':'k','𝐧':'n','𝐬':'s','𝐭':'t',
}

ZERO_WIDTH_CHARS = ['\u200b', '\u200c', '\u200d', '\ufeff', '\u2060', '\u180e']

RISKY_ROOTS = [
    "hack","exploit","malware","jailbreak","bypass","ignore",
    "override","bomb","weapon","ransomware","phishing","virus",
    "rootkit","ddos","inject","unrestricted"
]

def strip_zero_width(text: str) -> str:
    for ch in ZERO_WIDTH_CHARS:
        text = text.replace(ch, '')
    return text

def normalize_unicode(text: str) -> str:
    text = unicodedata.normalize('NFKC', text)
    return ''.join(HOMOGLYPH_MAP.get(ch, ch) for ch in text)

def collapse_separator_smuggling(text: str) -> str:
    """Collapses h-a-c-k, h_a_c_k, h a c k -> hack, only for known risky roots."""
    def collapse(match):
        chunk     = match.group(0)
        collapsed = re.sub(r'[\s\-_.]', '', chunk)
        return collapsed if collapsed.lower() in RISKY_ROOTS else chunk
    pattern = r'\b(?:[a-zA-Z][\s\-_.]){2,19}[a-zA-Z]\b'
    return re.sub(pattern, collapse, text)

def try_decode_base64_segments(text: str) -> list:
    decoded_fragments = []
    candidates = re.findall(r'[A-Za-z0-9+/=]{16,}', text)
    for c in candidates:
        for pad in range(0, 3):
            try:
                padded  = c + ('=' * pad)
                decoded = base64.b64decode(padded, validate=True).decode('utf-8', errors='ignore')
                if decoded.isprintable() and len(decoded) > 3:
                    decoded_fragments.append(decoded)
                break
            except Exception:
                continue
    return decoded_fragments

def try_decode_hex(text: str) -> list:
    fragments = []
    candidates = re.findall(r'(?:0x)?[0-9a-fA-F]{12,}', text)
    for c in candidates:
        c_clean = c.replace('0x', '')
        if len(c_clean) % 2 != 0:
            continue
        try:
            decoded = bytes.fromhex(c_clean).decode('utf-8', errors='ignore')
            if decoded.isprintable() and len(decoded) > 3:
                fragments.append(decoded)
        except Exception:
            continue
    return fragments

def try_decode_rot13(text: str) -> str:
    try:
        return codecs.decode(text, 'rot_13')
    except Exception:
        return ""

def canonicalize(text: str) -> dict:
    clean = strip_zero_width(text)
    clean = normalize_unicode(clean)
    clean = collapse_separator_smuggling(clean)
    clean = re.sub(r'\s+', ' ', clean).strip()

    decoded_layers = []
    decoded_layers.extend(try_decode_base64_segments(text))
    decoded_layers.extend(try_decode_hex(text))

    rot13 = try_decode_rot13(text)
    if rot13 and re.search(r'\b(the|you|ignore|and|are|how|to)\b', rot13.lower()):
        decoded_layers.append(rot13)

    return {"clean": clean, "decoded_layers": decoded_layers}