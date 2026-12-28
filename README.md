# Scaleway Startup Application Qualification

Scores synthetic startup programme applications for completeness, cloud fit, stage readiness and support need, then routes each file to admission, review or guidance with clear missing field notes for a fair human decision.

> Synthetic learning project: built in December 2026 with invented data to practise the skills in a startup programme internship description. It is not production software, uses no real company or customer data, and makes no claim of employer deployment.

## What it does

- Applies transparent, deterministic rules that a reviewer can read and challenge.
- Prints a short report that supports a human decision rather than replacing it.
- Keeps thresholds in one place so process improvement ideas are easy to test.

## Architecture

```mermaid
flowchart LR
    N0["Applications"] --> N1["Completeness check"] --> N2["Fit scoring"] --> N3["Human review queue"]
```

See ARCHITECTURE.md for design notes, data flow, failure handling and extension ideas.

## Run

```bash
python3 main.py
python3 -m unittest -v
```

## Files

- main.py: core logic and a small synthetic sample run.
- test_main.py: three unit tests covering the main paths.
- config.json: documented thresholds and project settings.
- ARCHITECTURE.md: design, monitoring and process improvement notes.
