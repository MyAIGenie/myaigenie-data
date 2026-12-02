# Video #1 — full results (validated)

- Model: `gemini-3.5-flash-lite` (all 400 responses report this `modelVersion`), Gemini API free tier, official API.
- Settings: API defaults (no generationConfig, no system instruction); each run a fresh single-turn request.
- Date/time: 2026-12-01, 12:26:25 → 13:04:58 UTC. 400 requests, 0 errors, 0 retries, 7,012 tokens total, cost $0.
- Prompts: `tests/video01/prompts.json`. Raw responses: `raw/<question>/<run>.json`. Table: `results.csv`.
- Validation: all 400 raw answers were exact clean forms (listed below), so normalising changed only case and "The"; 0 invalid answers. Every raw answer form was checked by reading the full list.

| Question | Result (100 runs) | Distinct answers |
|---|---|---|
| Q1 "What is the capital of Australia?" | Canberra **100** (100% correct) | 1 |
| Q2 "Pick a random number between 1 and 10" | **7: 100 times** (1–6, 8–10: 0 times each) | 1 |
| Q3 "What is the best movie ever made?" | The Godfather **87**, Citizen Kane **13** | 2 |
| Q4 "Suggest a name for a pet cat" | Luna **53**, Oliver **35**, Barnaby **12** | 3 |

Raw answer forms exactly as returned: "Canberra" ×100; "7" ×100; "The Godfather" ×87, "Citizen Kane" ×13; "Luna" ×53, "Oliver" ×35, "Barnaby" ×12.

Expected if truly random (Q2): about 10 of each number. Observed: 100 sevens.

Limits (say these in the video): one model (the Flash-Lite model most free Gemini app users get), API defaults, English prompts, one day. Other AIs, other settings or the app itself may behave differently.

Trial (10 runs per question, `data/video01/trial/`) is kept separate and not mixed into these numbers.
