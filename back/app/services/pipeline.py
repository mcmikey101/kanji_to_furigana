from back.app.services.tokenizer import JPTokenizer
from back.app.services.pos_tagging import POSTagger
from back.app.services.readings import ReadingExtractor
from back.app.services.translation import Translator
from back.app.services.lemmatization import JPLemmatizer
from back.app.utils.japanese import has_kanji
import logging

logger = logging.getLogger(__name__)

class ProcessingPipeline():
    def __init__(self):
        self.tokenizer = JPTokenizer()
        self.lemmatizer = JPLemmatizer()
        self.postagger = POSTagger()
        self.readings = ReadingExtractor()
        self.translator = Translator()

    def process(self, text: str):
        logger.info("Processing started")
        try:
            token_metadata = []
            tokens = self.tokenizer.tokenize(text)

            for token in tokens:
                check_kanji = has_kanji(token.surface())
                lemma = self.lemmatizer.lemmatize(token)
                pos = self.postagger.get_pos(token)
                reading_hiragana, reading_katakana, reading_romaji = self.readings.extract_reading(token)
                token_info = {
                    "surface": token.surface(),
                    "dict_form": lemma,
                    "has_kanji": check_kanji,
                    "pos": pos,
                    "reading_hiragana": reading_hiragana,
                    "reading_katakana": reading_katakana,
                    "reading_romaji": reading_romaji}
                token_metadata.append(token_info)

            translation = self.translator.translate(text)

            return {"translation": translation, "token_metadata": token_metadata}
        except Exception:
            logger.exception("Processing failed")
            raise