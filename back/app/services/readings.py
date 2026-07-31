import sudachipy
import pykakasi
import logging

logger = logging.getLogger(__name__)

class ReadingExtractor():
    def __init__(self):
        self.kks = pykakasi.kakasi()

    def extract_reading(self, token: sudachipy.Morpheme):
        logger.info("Reading extraction started")
        try:
            if token.surface() == "は" and '助詞' in token.part_of_speech():
                hiragana_reading = "わ"
                katakana_reading = "ワ"
                romaji_reading = "wa"
            else:
                katakana_reading = token.reading_form()
                hiragana_reading = self.kks.convert(token.surface())[0]['hira']
                romaji_reading = self.kks.convert(token.surface())[0]['hepburn']
            return hiragana_reading, katakana_reading, romaji_reading
        except Exception:
            logger.exception("Reading extraction failed")
            raise