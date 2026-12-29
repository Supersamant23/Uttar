# Uttar
A project that deals with the consistency and reliability of answers given by AI agents.

It checks 50 AI answers about Document360 against the help articles they cite. The dataset comes from an evaluation task set by Kovai.co, the makers of Document360.

| File | What it is |
|---|---|
| `scores.csv` | Four scores, a pass or fail verdict and a reason for each answer |
| `report.pdf` | The main error types, a comparison with human ratings, and what DeepEval gets wrong |
| `deepeval_evaluation.ipynb` | Scores the answers with DeepEval |
| `hallucination_check.ipynb` | A separate check, built from number rules and a language model that compares each claim with the articles |
| `articles/` | Scripts that download the 50 help articles and turn them into text |

DeepEval's judge was Claude Opus 5.6. Its replies were recorded and replayed, so the DeepEval notebook needs no API key. Claude also set the pass or fail verdicts, so the scores and verdicts are not independent. The report covers how they compare with two human raters.

## Running it
The dataset isn't in this repository, because it belongs to Kovai.co. Neither are the recorded judgements and the second set of human ratings, because they quote the answers. The notebooks can be read without them, but not run in full.

With those files in `AI_Evaluation_Dataset/`:

```
pip install -r requirements.txt
python articles/fetch_articles.py
python articles/extract_articles.py
```

Then open a notebook and choose Run All. Use Python 3.11 or later. `hallucination_check.ipynb` also needs a `GEMINI_API_KEY` in a file named `.env`, and downloads a model of about 740 MB on its first run.
