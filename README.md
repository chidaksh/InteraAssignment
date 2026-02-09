# Persona-Creative Evaluation Pipeline

Evaluates pharma creatives against synthetic personas defined by behavioral dimensions. Outputs structured reactions with element-level attribution.

## Setup

```bash
pip install openai python-dotenv
```

Create a `.env` file in the project root:
```
OPENAI_API_KEY=
```

Or pass the key directly as a CLI argument.

## Files

| File | Purpose |
|------|---------|
| `dimensions.py` | HCP + Patient behavioral dimension definitions |
| `creatives.py` | Creative A (Clinical) and B (Emotional), decomposed into elements |
| `pipeline.py` | Prompt construction, OpenAI API calls, response parsing |
| `run.py` | CLI runner |

## Usage

```bash
# Full evaluation — all 4 personas × 2 creatives (8 combos), 3 runs each
python run.py --runs 3

# Single persona × creative
python run.py --single dr_tran a --runs 3

# Preview prompt without calling API
python run.py --preview-prompt marcus_williams b

# Run all single combos via script
bash scripts.sh
```

## CLI Arguments

| Argument | Default | Description |
|----------|---------|-------------|
| `api_key` (positional, optional) | `OPENAI_API_KEY` env var | OpenAI API key |
| `--runs N` | `3` | Number of runs per combination |
| `--model MODEL` | `gpt-4o-mini` | OpenAI model to use |
| `--single PERSONA CREATIVE` | — | Run one persona × creative combo |
| `--preview-prompt PERSONA CREATIVE` | — | Print the constructed prompt (no API call) |
| `--output-dir DIR` | `./results` | Where to save JSON output |

**Persona keys:** `dr_okonkwo`, `dr_tran`, `sarah_chen`, `marcus_williams`
**Creative keys:** `a` (Clinical), `b` (Emotional/Lifestyle)

## Sample Personas

| Persona | Type | Dimensions |
|---------|------|------------|
| Dr. Okonkwo | HCP | Real-World-Convinced, MLM Specialist, Pragmatist, Evidence-Only, Clinically-Driven |
| Dr. Tran | HCP | Mechanism-Convinced, MLM Specialist, Industry-Trusting, Balanced, Incentive-Driven |
| Sarah Chen | Patient | Currently-Treating, Medically-Dependent, Condition-Central, Risk-Focused, Caregiver |
| Marcus Williams | Patient | Treatment-Exhausted, Disease-Literate, Condition-Hidden, Evidence-Based, Self-Patient |

# Persona Designing and Analysis
The file `Persona Designing.pdf` details how I approached in solving this assesment. It also contains detailed analysis for each persona x creative combination, analyzing what has worked, what didn't and additionally suggesting what would have worked for that particular persona. This can be used to modify the creative to engage those personas. Please make sure to take a look at this analysis.
