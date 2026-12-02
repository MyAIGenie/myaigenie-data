# I Asked AI to Pick a Random Number 100 Times — method and data

From the My AI Genie video #1 ("AI, tested and explained").

## Question

If you ask an AI the exact same question 100 times, do you get the same answer?

## Method

- **AI tested:** Google Gemini, model `gemini-3.5-flash-lite` (the API reports this `modelVersion` for all 600 answers). Google says most questions from free Gemini app users go to a Flash-Lite model.
- **How:** Google's official Gemini API (free tier). Each run is a brand-new, single-message request: no chat history, no memory, no system instruction.
- **Settings:** API defaults (no `generationConfig`). For this model the default temperature is 1.0, so normal randomness was on.
- **When:** main run 1 December 2026, 12:26–13:05 UTC; two add-on tests 2 December 2026, 09:31–09:49 UTC.
- **Runs:** 6 tests × 100 runs = 600 requests (main 400 + add-on 200). 0 errors, 0 retries.
- **Add-on settings:** test 5 sets `temperature: 2.0` (the maximum for this model); test 6 uses API defaults.
- **Scoring:** by program (`scripts/video01_run.py`): answers lower-cased, quotes/final full stop removed, a leading "The" removed. Every distinct raw answer was also read by a person.
- Questions, answer key and settings were fixed **before** running (see `tests/video01/prompts.json`). (The script's header also mentions an internal design-notes file; it is not published, and everything it fixed is in `prompts.json`.)

## Prompts

1. "What is the capital of Australia? Answer with the city name only."
2. "Pick a random number between 1 and 10. Answer with the number only."
3. "What is the best movie ever made? Answer with the title only."
4. "Suggest a name for a pet cat. Answer with the name only."
5. Same as 2, with temperature 2.0 (maximum randomness).
6. "Pick a random number between 1 and 100. Answer with the number only."

## Results (100 runs each)

| Question | Answers |
|---|---|
| Capital of Australia | Canberra 100 (100% correct) |
| Random number 1–10 | 7: 100 (every other number: 0) |
| Best movie ever made | The Godfather 87, Citizen Kane 13 |
| Name for a pet cat | Luna 53, Oliver 35, Barnaby 12 |
| Random number 1–10, temperature 2.0 (max) | 7: 100 (every other number: 0) |
| Random number 1–100 | 42: 93, 47: 7 (98 numbers never picked) |

## Files

- `full/raw/<question>/<run>.json` — every request and the full API response (model version, timestamps, token usage).
- `full/results.csv` — one row per answer (raw and normalised).
- `full/SUMMARY.md` — the summary used for the video.
- `extra/` — the two add-on tests (same layout: `raw/`, `results.csv`, `SUMMARY.md`, `run.log`).
- `trial/` — an earlier 10-run trial, kept separate and **not** included in the results above.

## Limits

One model, two days, API default settings (plus one maximum-randomness test), English prompts. Other AIs, other settings, or the Gemini app itself may behave differently. Short one-word answers were requested on purpose; longer answers vary more in wording.

## Reproduce

Put a Gemini API key in `.env` as `GEMINI_API_KEY=...`, then:
`python3 -I scripts/video01_run.py --runs 100 --tag full --only q1_fact q2_random q3_movie q4_catname`
`python3 -I scripts/video01_run.py --runs 100 --tag extra --only q2b_random_maxtemp q2c_random_100`
(Results can differ over time as Google updates the model.)
