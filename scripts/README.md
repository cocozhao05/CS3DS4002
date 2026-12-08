# Script guide

The six original project scripts are included unchanged alongside the four added case-study helpers. Use the teaching workflow below for the required assignment.

Run commands from the repository root using the environment described in the main README.

| Order | Script | Inputs | Outputs |
|---|---|---|---|
| 1 | `01_prepare_data.py` | Candidate scores and review decisions | Retained data, excluded records, counts, audit JSON |
| 2 | `02_compare_groups.py` | Retained data and candidate scores | Summary statistics, Welch comparisons, two figures, software versions |
| 3 | `03_sentence_audit.py prepare` | Retained metadata and linked/local source texts | Blinded 12-sentence annotation CSV |
| 4 | `03_sentence_audit.py score` | Completed human labels | VADER predictions and agreement summary |
| Optional | `00_recompute_scores.py` | Linked/local archived texts | Separate recomputed score CSV |

All four case-study helper scripts accept `--out-dir`; the preparation/comparison/recomputation scripts also accept `--data-dir`. The text-using helpers read the bundled `data/articles/` by default and accept `--article-dir` to select another verified copy. The default paths are based on the script location, so running from another working directory does not redirect data writes.

Download the English tokenizer once with `python -m nltk.downloader punkt_tab`. Do not strip punctuation, capitalization, or negation before applying VADER. If you change sentence segmentation or remove boilerplate, document those changes and recompute the affected article scores.

The main workflow is intentionally complete and readable; your work is to inspect the data, explain decisions and results, evaluate the model, and communicate a defensible recommendation. Do not submit unexamined script output as your briefing.

## Original team scripts

| Original script | Purpose |
|---|---|
| `01_scraper.py` | Collection using Requests and Trafilatura |
| `02_sentiment.py` | Sentence classification with the fine-tuned SciBERT model |
| `03_eda_sciBert.py` | Figures and a Welch comparison from saved SciBERT results |
| `04_sentiment_vader.py` | Sentence-level VADER scoring and article averaging |
| `05_eda_vader.py` | VADER visualizations |
| `06_article_length_analysis.py` | Article word counts and a length comparison |

These originals use paths relative to the current working directory, write to `data/` and/or `output/`, and do not accept the helpers' command-line options. Keep them unchanged for provenance. Use the separate working-copy procedure in [Original_Project_Guide.md](../supplemental_materials/Original_Project_Guide.md) when rerunning them so the supplied data stays intact. The original saved figures are in `supplemental_materials/original_project_results/`.
