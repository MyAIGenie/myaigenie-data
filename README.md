# My AI Genie — test data

Raw data and code behind the videos on **My AI Genie** — *AI, tested and explained.*
YouTube: https://www.youtube.com/@MyAIGenie

Every result shown in a video comes from the files here. Nothing is simulated or edited:
each folder keeps every request we sent and every full answer the AI gave back.

## Videos

| Video | Question | Method and results |
|---|---|---|
| #1 I Asked AI to Pick a Random Number 100 Times | If you ask an AI the same question 100 times, do you get the same answer? | [data/video01](data/video01/README.md) |

## Layout

- `tests/videoNN/` — the questions and settings, fixed **before** the test ran.
- `scripts/videoNN_run.py` — the program that ran the test and counted the answers (the exact file we used).
- `data/videoNN/` — every raw API response, a results table (`results.csv`) and a summary.

## Run it yourself

You need Python 3 (no extra packages) and your own API key for the AI being tested.
Create a file `.env` in this folder with your key (for video #1: `GEMINI_API_KEY=...`), then follow the
"Reproduce" steps in the video's README. New runs go into a new folder (choose your own `--tag`),
so the original data is never overwritten. Results can differ over time as AI companies update their models.

## License

- Code (`scripts/`): MIT License (see `LICENSE`).
- Data and text (`data/`, `tests/`, this README): [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) — free to use and share with credit to "My AI Genie".
- AI answers are reproduced for research and commentary; the AI model belongs to its provider.

Questions or corrections: myaigenie.official@gmail.com
