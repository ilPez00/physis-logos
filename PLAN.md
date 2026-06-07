# Logos — Text/Linguistic Philosophical Machine

> A program that reads text, reduces what it reads to syntactic and rhetorical
> primitives, composes them into discourse graphs, elaborates them through
> recursive sentence generation across repeated encounters, and remembers every
> text it has understood — running entirely offline on a Debian terminal.

## Philosophical Grounding

The machine enacts three acts per cycle:

- **Comprehension** — directed reading: the machine reads text, finds syntactic
  structures (SVO triples, clause types, rhetorical figures), classifies them
  against memory
- **Action** — the found form is written as generated text + syntax tree SVG,
  deepened grammatically if already known
- **Intellection** — the machine reflects on its own output, stores the result,
  updates its model

Primitives are **syntactic forms**, not words. The machine begins with no
vocabulary. Forms emerge from dependency parsing. Gibberish is rejected — it
has no grammatical structure to elaborate.

## System Overview

```
text source (file/stdin)
    │
    ▼
perceive.py ──── read text, tokenize, sentence split
    │
    ▼
recognize.py ─── tokens → POS tags → dependency parse → syntactic forms + rhetorical figures
    │             (rejects gibberish, empty text, non-linguistic input)
    ▼
compose.py ────── forms → discourse graph (governs, coordinates, subordinates, anaphora)
    │
    ▼
memory.py ─────── look up known forms, retrieve generation number
    │
    ▼
elaborate.py ──── form/graph + generation → lexically varied, grammatically deepened text
    │
    ▼
plot.py ───────── write generated text + syntax tree SVG to output/
    │
    ▼
[contemplate — fixed pause]
    │
    ▼
perceive.py ───── re-parse own output (intellection)
    │
    ▼
memory.py ─────── store result, increment generation, append log
    │
    ▼
repeat
```

## Module Specs

### perceive.py
- **Input**: text file path or stdin
- **Output**: list of sentences (strings)
- Functions:
  - `read_text(source, config) → str`
  - `split_sentences(text, config) → list[str]`
  - `save_observation(text, observations_dir) → str`

### recognize.py

**Primitive dataclasses:**
```python
@dataclass
class SyntacticForm:
    type: str, subject_pos: str, verb_pos: str, object_pos: str | None
    clause_depth: int, has_subordination: bool, sentence_type: str
    tokens: list[str], hash: str

@dataclass
class RhetoricalFigure:
    figure: str, pattern: str, tokens: list[str], hash: str
```

**Functions:**
- `parse_sentence(sentence, config) → list[SyntacticForm]` — spaCy dependency parse → forms
- `detect_figures(tokens, deps, config) → list[RhetoricalFigure]` — chiasmus, anaphora, etc.
- `compute_hash(form) → str` — `f"{type}_{sentence_type}_{subject_pos}_{verb_pos}_{object_pos}_d{clause_depth}"`
- `reject_gibberish(text, config) → bool` — reject if no parseable structure

### compose.py
- `build_discourse_graph(forms, figures, config) → Graph`
- Relations: `governs`, `coordinates`, `subordinates`, `anaphora`, `parallel`, `elaborates`, `contrasts`
- Graph hash: sorted form hashes joined with `+`

### elaborate.py
- Generation 0: output sentence as-is + dependency tree SVG
- Generation 1: substitute content words, preserve frame, add one adjective
- Generation 2: embed relative clause, convert active↔passive
- Generation 3+: add subordination, parallel structure, multi-sentence discourse
- Max: exhaustion glyph (⊠)

### Config: logos/machine/config.toml
```toml
[perception]
min_sentence_length = 3
max_sentence_length = 200
encoding = "utf-8"

[recognition]
lemmatize = true
include_punctuation = false
max_dependency_depth = 10

[composition]
max_discourse_distance = 5
parallel_structure_tolerance = 0.8

[elaboration]
max_generation = 5
contemplate_secs = 30
output_format = "svg"
```

### Dependencies
```bash
pip install spacy svgwrite textual requests
python -m spacy download en_core_web_sm
```
Fallback: textblob if spaCy unavailable.
