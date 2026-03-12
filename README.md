# math_cot_generator

Generates math chain-of-thought examples formatted as natural expository prose,
suitable for use as LLM pre-training data. Each example reads like a paragraph
from a mathematics textbook — no Q/A labels, no bullet points, no numbered
steps. Examples are separated by `<|endoftext|>` tokens.

## Quick start

```bash
python math_cot_generator.py --num-examples 100000 --output math_corpus.txt --seed 42
```

## Example output

```
4554 divided by 33: 33 times 100 is 3300; 33 times 38 is 1254. Together these
sum to 3300 plus 1254 = 4554, confirming the quotient is 138.
<|endoftext|>
Applying a 75 percent increase to 429 is equivalent to scaling by a factor of
175/100. Computing 429 times 175/100 gives 750.75.
<|endoftext|>
Having found that 581 - 285 equals 296, we add 32 to arrive at 328.
<|endoftext|>
```

---

## CLI reference

```
python math_cot_generator.py \
  --num-examples  N          # required — number of verified examples to produce
  --output        FILE       # required — destination .txt file
  --seed          INT        # optional — RNG seed for reproducibility
  --tier-weights  W1,W2,W3  # default "0.3,0.5,0.2" — unnormalised weights for tiers 1/2/3
  --min-length    INT        # default 30  — discard examples shorter than this (chars)
  --max-length    INT        # default 800 — discard examples longer than this (chars)
  --progress-every INT       # default 10000 — print progress line every N examples
```

---

## Architecture

```
math_cot_generator.py     ← CLI entry point and generation loop
operations/
  base.py                 ← Abstract Operation base class
  tier1.py                ← 5 single-step operations
  tier2.py                ← 7 two-step operations
  tier3.py                ← 8 multi-step operations
  __init__.py             ← exports TIER1_CLASSES, TIER2_CLASSES, TIER3_CLASSES
templates/
  phrases.py              ← phrase banks + helper functions
  __init__.py
```

### Operation classes

Every class inherits from `Operation` (`operations/base.py`) and implements:

| Method | Returns | Purpose |
|--------|---------|---------|
| `generate()` | `dict` with `text`, `answer`, `params` | Produce one prose example |
| `verify(result)` | `bool` | Independently recompute answer from `params` |
| `difficulty` | `int` (1/2/3) | Tier this class belongs to |

**Tier 1** — single-step reasoning (weight 30% by default):

| Class | What it generates |
|-------|-------------------|
| `BasicAddition` | Sum of two 2–4 digit numbers |
| `BasicSubtraction` | Difference of two 2–4 digit numbers |
| `BasicMultiplication` | Product using partial-product reasoning for multi-digit multipliers |
| `BasicDivision` | Integer division with quotient decomposition reasoning; both exact and remainder cases |
| `SimpleComparison` | Identifies the greater of two numbers |

**Tier 2** — two-step reasoning (weight 50% by default):

| Class | What it generates |
|-------|-------------------|
| `MultiOpArithmetic` | Two sequential arithmetic operations (e.g. subtract then multiply) |
| `PercentageCalc` | "P% of N", "N increased by P%", or "N decreased by P%" |
| `FractionArithmetic` | Add, subtract, or multiply simple fractions using exact `Fraction` arithmetic |
| `TimeArithmetic` | Add or subtract two hours-and-minutes durations |
| `RatioProportion` | Direct proportion word problems (e.g. unit rate then scale up) |
| `GCDAndLCM` | Greatest common divisor or least common multiple via the Euclidean algorithm |
| `ExponentiationRoots` | Integer powers (2–4) or perfect-square roots |

**Tier 3** — multi-step reasoning (weight 20% by default):

| Class | What it generates |
|-------|-------------------|
| `MultiStepWordProblem` | 3+-step prose word problems (shopping, travel, production, collection, savings) |
| `AlgebraicReasoning` | Simple linear equations solved by working backwards |
| `SequenceCompletion` | Arithmetic or geometric sequences — identify the pattern and give the next term |
| `CompoundPercentage` | Two successive percentage changes applied to a starting value |
| `Combinatorics` | Permutations (ordered) and combinations (unordered) |
| `SimpleProbability` | Simple probability from equally-likely outcomes (marbles, cards, dice) |
| `EstimationChain` | Multi-step rounding followed by arithmetic on the rounded values |
| `GeometricCalc` | Area, perimeter, or volume of rectangles, triangles, circles, cubes, prisms |

### Template phrase banks (`templates/phrases.py`)

Provides 15–20 variants in each category, drawn randomly per example:

- **OPENINGS_GENERAL** — generic problem openers (22 variants)
- **STEP_STARTERS** — first-step phrases (18 variants)
- **CONNECTORS** — mid-chain result connectors (20 variants)
- **NEXT_STEP_CONNECTORS** — between-step transitions (20 variants)
- **CONCLUSIONS** — final-answer phrases (22 variants)
- **VERIFICATION_PHRASES** — optional check sentences (17 variants)

Helper functions: `random_opening()`, `random_step_starter()`, `random_connector()`,
`random_conclusion()`, `random_next_step()`, `random_verification()`,
`should_verify()` (30% probability), `should_use_paragraph_break()` (30% probability).

---

## Generation loop

`generate_corpus()` in `math_cot_generator.py`:

1. Build a weighted pool of operation classes (proportional to tier weights).
2. Instantiate one object per distinct class (reused across all calls).
3. Loop until `num_examples` accepted examples are collected:
   a. Sample an operation class from the pool at random.
   b. Call `op.generate()` — catch any exception and count as failure.
   c. Call `op.verify(result)` — discard and count if False.
   d. Discard if `len(text) < min_length` or `len(text) > max_length`.
   e. Extract the first 4 words as an opening fingerprint; discard if the same
      fingerprint appeared in the last 10 accepted examples (enforces variety).
   f. Write `text + "\n<|endoftext|>\n"` to the output file.
4. Print statistics on completion.

---

## Quality constraints built into the generators

| Constraint | Where enforced |
|-----------|----------------|
| All numbers stay under 6 digits | Input ranges in every `generate()` method |
| Physical-quantity results are exact integers | `_production()`: rate constrained so `produced × pct / 100` is integral. `_travel()`: speed constrained so `speed × minutes / 60` is integral. |
| Second operand in multi-step problems is at least 10% of intermediate result | `MultiOpArithmetic.generate()` |
| No "Step 1 / Step 2" or "two-step problem" meta-language | All prose in `MultiOpArithmetic._prose()` |
| Division shows reasoning (partial-product decomposition), not just the answer | `BasicDivision._prose()` — quotient split into round part + residual |
| Opening phrase not repeated within the last 10 examples | `deque(maxlen=10)` in `generate_corpus()` |
| No LaTeX notation | Plain English throughout (e.g. "x squared", "pi times radius squared") |
| Fractions use exact arithmetic | `fractions.Fraction` in `FractionArithmetic` and `RatioProportion` |
| Percentages use exact decimal arithmetic | `decimal.Decimal` in `PercentageCalc` and `CompoundPercentage` |
| Every example verified before writing | `op.verify(result)` called on every candidate |
| Failure rate reported at end | `total_failed_verify / total_attempts` |

---

## Prose variety

Each operation class implements **5 or more structurally distinct prose styles**,
not merely phrase-level swaps. Examples of genuine structural variation:

```
# Style A — concise chain
581 - 285 gives 296; adding 32 then gives 328.

# Style B — "we compute … then …" narrative
We compute 581 - 285 to obtain 296. Next, add 32 to reach 328.

# Style C — passive voice
581 and 285 are subtracted, yielding 296. This result is then increased by 32, giving 328.

# Style D — participial
Having found that 581 - 285 equals 296, we add 32 to arrive at 328.

# Style E — declarative pair
581 - 285 is 296. 296 plus 32 gives 328.
```

Structural variation is applied similarly to percentage calculations,
division reasoning, fraction arithmetic, time arithmetic, ratio problems,
GCD/LCM, and all tier 3 operations.

---

## Performance

On a single CPU core (Windows 11, Python 3.12):

- ~80,000–110,000 examples/second
- 0% verification failure rate under normal operation
- ~5 skipped per 1,000 due to the opening-phrase deduplication rule

---

## Dependencies

Standard library only — no pip packages required.

- Python 3.10+
- `random`, `math`, `fractions`, `decimal`, `argparse`, `pathlib`, `collections`
