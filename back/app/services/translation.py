from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
import logging

logger = logging.getLogger(__name__)

class Translator():
    def __init__(self):
        MODEL_NAME = "Helsinki-NLP/opus-mt-ja-en"

        self.tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
        self.model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_NAME)

    def translate(self, text: str):
        logger.info("Translation started")
        try:
            inputs = self.tokenizer(
                text,
                return_tensors="pt"
            )
            generated = self.model.generate(**inputs)
            translation = self.tokenizer.decode(
                generated[0],
                skip_special_tokens=True
            )
            return translation
        except Exception:
            logger.exception("Translation failed")
            raise