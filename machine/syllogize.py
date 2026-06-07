from dataclasses import dataclass

@dataclass
class Syllogism:
    major: str
    minor: str
    conclusion: str
    validity: float

class SyllogisticEngine:
    def __init__(self, config):
        self.thesaurus = {}
        pairs = [
            ('άνθρωπος', 'θνητός'), ('θεός', 'αθάνατος'),
            ('ζώο', 'θνητός'), ('φυτό', 'ζωντανός'),
        ]
    def validate(self, major_prem, minor_prem, terms_major, terms_minor):
        common = set(t.lemma for t in terms_minor) & set(t.lemma for t in terms_major)
        if not common:
            return Syllogism(major=major_prem, minor=minor_prem, conclusion='', validity=0.3)
        subject = list(set(t.lemma for t in terms_minor) - common)
        predicate = list(set(t.lemma for t in terms_major) - common)
        conclusion = f"{' '.join(subject)} είναι {' '.join(predicate)}" if subject and predicate else ''
        validity = min(1.0, 0.5 + len(common) * 0.15)
        return Syllogism(major=major_prem, minor=minor_prem, conclusion=conclusion, validity=validity)
