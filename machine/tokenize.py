from dataclasses import dataclass
import re

GREEK_STOPWORDS = {'και', 'δεν', 'το', 'τα', 'τη', 'ο', 'η', 'οι', 'του', 'της',
    'των', 'στο', 'στα', 'με', 'σε', 'τον', 'την', 'αλλά', 'για', 'να',
    'θα', 'από', 'πως', 'ή', 'που', 'ως', 'είναι', 'ένα', 'μια', 'μου',
    'σου', 'μας', 'σας', 'τους', 'τις', 'στον', 'στην', 'στους', 'στις'}

@dataclass
class Token:
    surface: str
    lemma: str
    pos: str
    index: int

class Tokenizer:
    def __init__(self, config):
        self.language = config.get('language', 'greek')
        self.stopwords = GREEK_STOPWORDS
        self.vocab = {}

    def tokenize(self, text):
        cleaned = re.sub(r'[^\w\s\'άέήίόύώΆΈΉΊΌΎΏϊϋΐΰ]', ' ', text)
        tokens = cleaned.split()
        result = []
        for i, t in enumerate(tokens):
            if t.lower() in self.stopwords:
                continue
            token = Token(surface=t, lemma=t.lower(), pos='word', index=i)
            self.vocab[t.lower()] = self.vocab.get(t.lower(), 0) + 1
            result.append(token)
        return result
