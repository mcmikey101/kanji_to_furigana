from sudachipy import dictionary
import sudachipy

import logging

logger = logging.getLogger(__name__)

class JPTokenizer():
    def __init__(self):
        self.tokenizer = dictionary.Dictionary().create()

    def tokenize(self, text: str) -> sudachipy.MorphemeList:
        logger.info("Starting tokenization")
        try:
            tokens = self.tokenizer.tokenize(text)
            logger.debug("Produced %d tokens", len(tokens))
            return tokens
        except Exception:
            logger.exception("Tokenization Failed")
            raise