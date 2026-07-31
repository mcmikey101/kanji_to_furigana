import sudachipy

import logging

logger = logging.getLogger(__name__)

class JPLemmatizer():
    def lemmatize(self, token: sudachipy.Morpheme) -> str:
        logger.info("Starting lemmatization")
        try:
            lemma = token.dictionary_form()
            return lemma
        except Exception:
            logger.exception("Lemmatization Failed")
            raise