import sudachipy
import logging

logger = logging.getLogger(__name__)

class POSTagger():
    def __init__(self):
        self.pos_map = {
            '名詞': 'Noun', 
            '動詞': 'Verb', 
            '形容詞': 'Adjective (i-adjective)', 
            '形状詞': 'Adjectival noun (na-adjective stem)',
            '副詞': 'Adverb', 
            '助詞': 'Particle',
            '助動詞': 'Auxiliary verb',
            '接続詞': 'Conjunction',
            '感動詞': 'Interjection',
            '連体詞': 'Premnomial adjective',
            '接頭辞': 'Prefix',
            '接尾辞': 'Suffix',
            '代名詞': 'Pronoun',
            '補助記号': 'Symbol/Punctuation'
        }

    def get_pos(self, token: sudachipy.Morpheme):
        logger.info("POS tagging started")
        try:
            jp_pos_tuple = token.part_of_speech()
            en_pos = []
            for pos in jp_pos_tuple:
                if pos in self.pos_map.keys():
                    en_pos.append(self.pos_map[pos])
            if len(en_pos) > 0:
                return en_pos[0] 
            return ""
        except Exception:
            logger.exception("POS tagging failed")
            raise