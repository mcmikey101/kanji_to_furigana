def has_kanji(text: str):
    for char in text:
        code = ord(char)
        if (
            0x4E00 <= code <= 0x9FFF or      # CJK Unified Ideographs
            0x3400 <= code <= 0x4DBF or      # CJK Extension A
            0xF900 <= code <= 0xFAFF         # CJK Compatibility Ideographs
        ):
            return True
    return False