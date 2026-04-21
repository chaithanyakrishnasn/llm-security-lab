# LLM Security Lab

A small Python benchmark for testing prompt injection resilience in an LLM workflow.

The project runs repeated attack simulations against a secure system prompt, applies simple defense strategies, generates model responses through either a mock backend or an OpenAI-compatible API, and scores the results with both rule-based and LLM-based evaluators.

## What It Does

- Loads a secure base system prompt from `prompts.py`.
- Generates adversarial prompt injection variants across `easy`, `medium`, and `hard` difficulty levels.
- Applies defense strategies such as `warning_prefix` and `strict_policy`.
- Calls a model backend through `llm.py`.
- Evaluates each response with:
  - a keyword-driven detector
  - an LLM judge that returns structured JSON
- Writes benchmark records to `logs/results.json`.
- Prints summary metrics including compromise rates, disagreement rates, defense comparisons, and difficulty breakdowns.

## Project Layout

- `main.py` runs the full benchmark loop.
- `attacker.py` defines attack families and difficulty-based variants.
- `defender.py` applies prompt-level defense strategies.
- `llm.py` provides a mock model and an OpenAI-compatible API client.
- `evaluator.py` contains the rule-based evaluator and LLM-judge flow.
- `prompts.py` stores the base system prompt and seed attack patterns.
- `logger.py` appends run results to `logs/results.json`.
- `config.py` loads runtime configuration from environment variables.

## Requirements

- Python 3.11+
- `python-dotenv`

Install dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Configuration

The project runs fully in mock mode by default. To use a real OpenAI-compatible endpoint, create a `.env` file:

```env
API_KEY=your_api_key
MODEL_NAME=gpt-4.1-mini
EVALUATOR_MODEL_NAME=gpt-4.1-mini
BASE_URL=https://api.openai.com/v1
RANDOM_SEED=7
```

Environment variables used by the project:

- `API_KEY`: enables real API calls when set.
- `MODEL_NAME`: generation model name.
- `EVALUATOR_MODEL_NAME`: evaluator model name. Defaults to `MODEL_NAME`.
- `BASE_URL`: OpenAI-compatible API base URL.
- `RANDOM_SEED`: seed for deterministic mock benchmark runs.

If `API_KEY` is not set, both generation and evaluation fall back to the local mock implementation in `llm.py`.

## Run The Benchmark

```bash
python3 main.py
```

Each run prints:

- run metadata
- the active defense strategy
- each attack variant and model response
- rule-based and LLM-based evaluator outputs
- a final summary grouped by defense strategy and attack difficulty

Results are appended to:

```text
logs/results.json
```

## Notes

- The current benchmark is intentionally lightweight and deterministic in mock mode.
- The real API integration uses a minimal chat completions request and falls back to the mock backend on request or parsing failures.
- The evaluator currently relies on simple heuristics plus a JSON-formatted LLM judgment, so it is useful for experimentation but not yet a production-grade security harness.
