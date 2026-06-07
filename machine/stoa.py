import json
import os

class Stoa:
    def __init__(self, path, config):
        self.path = path
        self.propositions = []
        self.load()

    def load(self):
        if os.path.exists(self.path):
            with open(self.path) as f:
                self.propositions = json.load(f)

    def save(self):
        os.makedirs(os.path.dirname(self.path), exist_ok=True)
        with open(self.path, 'w') as f:
            json.dump(self.propositions, f, indent=2)

    def add(self, text, source, score):
        entry = {'text': text, 'source': source, 'score': score}
        self.propositions.append(entry)
        self.save()

    def query(self, max_results=10, min_score=0.0):
        scored = [(p['score'], i) for i, p in enumerate(self.propositions) if p['score'] >= min_score]
        scored.sort(reverse=True)
        return [self.propositions[i] for _, i in scored[:max_results]]
