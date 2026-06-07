from dataclasses import dataclass

@dataclass
class Entailment:
    premise: str
    conclusion: str
    score: float

class EntailmentEngine:
    def __init__(self, config):
        self.thesaurus = {}
        self._build_thesaurus()

    def _build_thesaurus(self):
        pairs = [
            ('άνθρωπος', 'ζώο'), ('ζώο', 'οργανισμός'), ('οργανισμός', 'ύλη'),
            ('τρέχω', 'κινώ'), ('κινώ', 'μεταβάλλω'),
            ('σκέφτομαι', 'υπάρχω'), ('λέγω', 'επικοινωνώ'),
            ('ζω', 'υπάρχω'), ('πεθαίνω', 'σταματώ'),
        ]
        for hypo, hyper in pairs:
            self.thesaurus[hypo] = hyper

    def entail(self, premise_tokens, conclusion_tokens):
        conj = set(t.lemma for t in conclusion_tokens)
        prem = set(t.lemma for t in premise_tokens)
        covered = 0
        total = len(conj)
        for c in conj:
            if c in prem:
                covered += 1
            else:
                chain = c
                seen = set()
                while chain in self.thesaurus and chain not in seen:
                    seen.add(chain)
                    chain = self.thesaurus[chain]
                    if chain in prem:
                        covered += 1
                        break
        score = covered / total if total > 0 else 0
        return Entailment(
            premise=' '.join(t.surface for t in premise_tokens),
            conclusion=' '.join(t.surface for t in conclusion_tokens),
            score=score
        )

    def contradiction(self, a_tokens, b_tokens):
        a = set(t.lemma for t in a_tokens)
        b = set(t.lemma for t in b_tokens)
        common = a & b
        if not common:
            return 0.0
        score = 1.0 - (len(common) / max(len(a | b), 1))
        return min(1.0, score * 2)
