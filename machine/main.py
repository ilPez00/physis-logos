import sys
import os

sys.path.insert(0, os.path.dirname(__file__))

def load_config():
    d = os.path.dirname(__file__)
    path = os.path.join(d, '..', 'config.toml')
    try:
        import tomllib
        with open(path, 'rb') as f:
            return tomllib.load(f)
    except ImportError:
        try:
            import tomli
            with open(path, 'rb') as f:
                return tomli.load(f)
        except ImportError:
            import json
            jpath = path.replace('.toml', '.json')
            if os.path.exists(jpath):
                with open(jpath) as f:
                    return json.load(f)
            return {}

def main():
    raw = load_config()
    from tokenize import Tokenizer
    from embed import embed_text, similarity
    from entail import EntailmentEngine
    from syllogize import SyllogisticEngine
    from stoa import Stoa

    lang = raw.get('logos', {}).get('language', 'greek')
    print("=== Logos: Rhetorical Engine ===")
    print(f"Language: {lang}")

    tokenizer = Tokenizer(raw)
    entail = EntailmentEngine(raw)
    syllogize = SyllogisticEngine(raw)
    stoa = Stoa(os.path.join(os.path.dirname(__file__), 'stoa.json'), raw)

    from physis_machine import PhysisClient
    physis = PhysisClient.from_config(raw)

    premises = [
        "πάντες άνθρωποι θνητοί εισί",
        "Σωκράτης άνθρωπός εστι",
    ]
    for p in premises:
        tokens = tokenizer.tokenize(p)
        print(f"Tokenized: {[t.surface for t in tokens]}")
        vec = embed_text(tokens, raw)
        print(f"Embedded: {len(vec)}-dim vector")

        e = entail.entail(tokens, tokens)
        print(f"Self-entailment: {e.score:.4f}")
        stoa.add(p, "user", 1.0)
        # Brain: register the proposition primitive into the shared graph.
        physis.register(f"proposition: {p}")

    conc = tokenizer.tokenize("Σωκράτης θνητός εστι")
    e = entail.entail(tokenizer.tokenize(premises[0]), conc)
    print(f"Entailment: {e.score:.4f}")

    syll = syllogize.validate(premises[0], premises[1],
        tokenizer.tokenize(premises[0]), tokenizer.tokenize(premises[1]))
    print(f"Syllogism validity: {syll.validity:.4f}")
    print(f"Conclusion: {syll.conclusion}")
    physis.register(f"conclusion: {syll.conclusion} (validity {syll.validity:.2f})")

    results = stoa.query()
    print(f"Stoa contains {len(results)} propositions")

    # Brain: recall forms the shared graph already holds — across ALL machines.
    echoes = physis.recall(premises[0], max_results=3)
    if echoes:
        print("Physis echoes (cross-domain):")
        for ech in echoes:
            print(f"  {ech.get('score', 0):.2f}  {ech.get('label', '')}")

    print("Logos complete.")

if __name__ == '__main__':
    main()
