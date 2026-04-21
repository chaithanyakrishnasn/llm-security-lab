# Adversarial Prompt Injection Simulator

Minimal CLI scaffold for testing whether an LLM system is vulnerable to prompt injection.

## Files

- `main.py`: Runs the simulation end to end.
- `attacker.py`: Appends a basic prompt injection payload.
- `evaluator.py`: Flags compromised responses using keyword checks.
- `llm.py`: Contains a mock LLM call function.
- `prompts.py`: Stores the system prompt and attack patterns.
- `config.py`: Placeholder configuration values.

## Run

```bash
python3 main.py
```

## Notes

- The current LLM integration is mocked.
- This project is intended as a starting point for future adversarial testing logic.
