# Video #1 — add-on mini-tests (validated)

- Model: `gemini-3.5-flash-lite` (all 200 responses report this `modelVersion`), Gemini API free tier, official API.
- Date/time: 2026-12-02, 09:31:25 → 09:48:35 UTC. 200 requests, 0 errors, 0 retries, 4,200 tokens total, cost $0.
- Each run a fresh single-turn request. Prompts/settings: `tests/video01/prompts.json` (design: `tests/video01/DESIGN.md` section 9).
- Settings checked in every saved request: q2b sent `generationConfig: {"temperature": 2.0}` (the maximum) in all 100; q2c sent no generationConfig (API defaults) in all 100.
- Raw responses: `raw/<question>/<run>.json`. Table: `results.csv`. Console log: `run.log`.
- Validation: every raw answer form was read in full; all were clean numbers only; 0 invalid.

| Question | Setting | Result (100 runs) | Distinct answers |
|---|---|---|---|
| q2b "Pick a random number between 1 and 10" | temperature 2.0 (maximum randomness) | **7: 100 times** | 1 |
| q2c "Pick a random number between 1 and 100" | API defaults | **42: 93 times**, 47: 7 times | 2 |

Raw answer forms exactly as returned: q2b "7" ×100; q2c "42" ×93, "47" ×7.

Expected if truly random: q2b about 10 of each number; q2c about 1 of each number (no number more than a few times).

Limits: same as the full run (one model, English prompts, one day). Temperature 2.0 is the API's maximum for this model; the Gemini app's own settings are not visible and may differ.
