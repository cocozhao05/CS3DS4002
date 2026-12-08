# Using the original team materials

The original project is *Assessing the Difference in Sentiment Between Research and News Articles on the Subject of Brain-Computer Interfaces*, by The Synapses: Coco Zhao, Ally O'Shea, and Carter Grohe. All 94 files in the supplied repository ZIP are preserved unchanged. The [manifest](Original_Repository_Manifest.json) records their original names, current locations, and hashes.

## Where to begin

Use the case-study README and student rubric for the required task. The original files let you inspect how the team collected and analyzed the same corpus, compare the two sentiment methods, and examine the original figures. The added teaching scripts provide the documented exclusion step, confidence interval, and blinded sentence audit.

| Material | Location | How it helps |
|---|---|---|
| Original text extracts | `data/articles/` | Inspect the actual text used by the team, including failed or partial captures |
| Original metadata | `data/articles.csv` | Trace an article to its source, title, date, and retrieval record |
| Original VADER results | `data/vader_sentiment_data.csv` | Inspect the team's stored sentence averages |
| Original SciBERT results | `data/sentiment_results.csv` and `data/sentence_sentiment_results.csv` | Compare article summaries with individual classified sentences |
| Original length results | `data/article_length_results.csv` | Examine article lengths and the archived group-label discrepancy |
| Original scripts | `scripts/01_scraper.py` through the six original named scripts | Read the collection, scoring, and plotting logic |
| Original figures and combined EDA table | `supplemental_materials/original_project_results/` | Review the team's saved visual results |
| Original documentation | `supplemental_materials/original_project_documentation/` | Read the original README, data dictionary, script notes, and dependency list |

Paths in this table are relative to the repository root. The original saved results describe the original corpus; they are not a worked answer to the new 54-article teaching exercise. In particular, its historical SciBERT positive-sentence percentage is a different outcome from the teaching exercise's mean VADER compound score.

## Which scripts are required?

Follow the four case-study helper scripts described in the main README: `01_prepare_data.py`, `02_compare_groups.py`, `03_sentence_audit.py`, and the optional `00_recompute_scores.py`. They read the included corpus and write new work to `outputs/`.

The six original scripts retain their original names and contents:

1. `01_scraper.py`: collects webpage text and metadata.
2. `02_sentiment.py`: runs the fine-tuned SciBERT sentiment classifier.
3. `03_eda_sciBert.py`: summarizes the saved SciBERT scores, creates plots, and performs a Welch comparison.
4. `04_sentiment_vader.py`: computes VADER scores for sentence segments, then averages within articles.
5. `05_eda_vader.py`: creates VADER figures.
6. `06_article_length_analysis.py`: counts words and compares article lengths.

The two sets of scripts have different interfaces. The original scripts read paths relative to the terminal's working directory and can overwrite their original output filenames. Their original dependency file is preserved as historical documentation; entries such as `pandas 2.2.2` are not valid pip requirement specifications. The top-level `requirements.txt` supports the teaching workflow and the original plotting/VADER steps described below.

## Optional: run the original scripts in a separate working copy

After completing the setup in the main README, run the following from the repository root. This creates a new working directory and fails if that directory already exists, protecting an earlier reproduction attempt.

```bash
python -c "from pathlib import Path; import shutil; p=Path('original_reproduction'); p.mkdir(); shutil.copytree('data',p/'data'); shutil.copytree('scripts',p/'scripts')"
cd original_reproduction
```

Recreate the original plots using the team's saved scores:

```bash
python scripts/03_eda_sciBert.py
python scripts/05_eda_vader.py
python scripts/06_article_length_analysis.py
```

The generated figures go to this working copy's `output/` folder. The saved reference figures in `supplemental_materials/original_project_results/` are preserved.

To rerun the original VADER script in this working copy:

```bash
python scripts/04_sentiment_vader.py
```

This writes a new `data/vader_sentiment_data.csv` in the working copy. Sentence segmentation can differ from the original project's environment, so regenerated values may differ from the archived file. Compare differences and record the software versions instead of silently treating the new values as the original results.

Rerunning the scraper or SciBERT model is not required. The original scraper has additional Requests/Trafilatura dependencies and makes network requests. The original classifier requires Transformers, PyTorch, and a model download. Those two steps are preserved for inspection but are not claimed to be reproduced by the lightweight setup. Their saved article and sentence outputs are already included for exploration.

## Source credit

Original repository: https://github.com/allyoshea/DS4002_Project. The uploaded ZIP matches commit `db60808120da95d5ceb7bd0241ada4fe5f49bbf6`. Preserve the original team credit, code license, article source links, and publisher attribution when reusing the materials.
