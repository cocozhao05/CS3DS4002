# Who Sounds More Optimistic?
## A case study of brain-computer interfaces in news and science


Imagine you are writing for a UVA student science publication. Your editor wants to find out whether news articles about brain-computer interfaces (BCIs) tend to sound more optimistic than scientific articles on the same topic. Compare article-level sentiment scores, examine examples from the original articles, and determine what conclusions can reasonably be drawn from the data.
Start with [Hook.pdf](Hook.pdf), then read [Rubric.pdf](Rubric.pdf). The assignment asks for an evidence-based editorial briefing, not a predetermined finding. You do not need to train a neural network or scrape publishers' websites!

## What is included

| Location | Purpose |
|---|---|
| `Hook.pdf` | One-page hook |
| `Rubric.pdf` | Two-page goal |
| `data/` | Original 60 article text files, metadata, VADER and SciBERT results, plus the case-study analysis table and review decisions |
| `scripts/` | Our original scripts and helper script|
| `supplemental_materials/` | Two printable readings, the team's original figures and documentation|

## Materials reused from the original project

Our saved VADER and SciBERT results remain available in their original files.

## Dataset and scope

The original team collected 60 BCI article candidates. In the original analysis scripts, articles with IDs 1–30 were classified as Scientific, while IDs 31–60 were classified as News/Media. This case study follows the original grouping and records any conflicting metadata labels in a separate column. Although the original presentation reported 30 articles in each group, the archived article length table classified two Nature news articles as Scientific. Both articles contained unusable text extracts and were excluded from the primary analysis.

Six records were excluded during the initial review: one duplicate, one CAPTCHA response, two access-only pages, and two incomplete articles. This leaves **54 articles, with 27 in each group**. The equal group sizes are coincidental, so there is no need to remove valid articles simply to maintain balanced groups. While these exclusions address identified data quality issues, some problems may remain, and the sample may not be representative of BCI literature and news coverage more broadly.

VADER sentiment scores were **recalculated for this case study** using VADER 3.3.2 and NLTK 3.9.2 with the original repository's frozen text data. The original sentiment scores and sentence counts are also provided for comparison. Because of differences in sentence tokenization, the recalculated values may differ from those reported in the original presentation. Some text extracts may still include references or unrelated webpage content. Examine examples from the dataset and consider these limitations when interpreting your results.

Read [data/README.md](data/README.md) before analyzing the data. All raw text URLs are pinned to commit `db60808120da95d5ceb7bd0241ada4fe5f49bbf6`; hashes detect changed files. The original saved extracts are included in `data/articles/` exactly as supplied in the team repository ZIP, including failed or partial extracts. Their original publisher rights and attribution remain unchanged.

## Quick start

Use Python 3.12. Download the repository using **Code > Download ZIP**, unzip it, and open the resulting folder in VS Code. Open a terminal in that folder.

Create and activate an environment:

```bash
python -m venv .venv
```

macOS/Linux:

```bash
source .venv/bin/activate
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Install the packages and English sentence tokenizer:

```bash
python -m pip install -r requirements.txt
python -m nltk.downloader punkt_tab
```

If your computer uses `python3` instead of `python`, substitute that command consistently. A notebook is optional; the supplied scripts run in the terminal.

### 1. Inspect 

Read `data/review_decisions.csv` and the linked evidence in `data/README.md`. Document any justified changes to the inclusion decisions. Then run:

```bash
python scripts/01_prepare_data.py
```

This validates IDs, score ranges, and decisions, checks that no duplicate URLs remain, and saves the retained data, exclusions, and sample counts. It does not silently fill missing metadata or assign zero sentiment to empty text.

### 2. Compare
```bash
python scripts/02_compare_groups.py
```

Read `outputs/group_summary.csv` and `outputs/welch_comparison.csv`. The difference is **News/Media minus Scientific**. The test is two-sided Welch's t-test with a 95% confidence interval. Every observation is one article. The script also saves two figures and a comparison using all 60 candidates to show the consequences of retaining known data problems.

The two figures show (1) article sentiment distributions and (2) article length versus sentiment. Write your own captions and interpretation. Do not call standard deviation a confidence interval, or treat each sentence as an independent article.

### 3. Audit the model

```bash
python scripts/03_sentence_audit.py prepare
```

This reads six original extracts from the bundled `data/articles/` folder and randomly selects two eligible sentences per article, using seed 4002. Eligibility is 8-50 whitespace-delimited words; this convenience filter can affect what is sampled. Three articles come from each group. The script saves `outputs/sentence_audit.csv` without model predictions.

Open that CSV, read each sentence in context, and enter `positive`, `neutral`, or `negative` in every `human_label` cell. Use `notes` for ambiguity, technical wording, references, or webpage material. Judge the expressed tone, not whether you personally support BCIs. Save the CSV, then run:

```bash
python scripts/03_sentence_audit.py score
```

Explain at least two examples where the automated label seems misleading or uncertain; if all labels agree, discuss two difficult cases. The agreement rate is a small diagnostic based on one reader, not an estimate of performance across all BCI writing.

After the packages and tokenizer are installed, the audit runs locally using the included original extracts. To use another verified local copy, add `--article-dir /path/to/data/articles`. File hashes are checked before scoring. Re-running `prepare` will not overwrite an existing annotation file.

### 4. Write the editorial briefing

Follow the rubric. Report the primary comparison, describe what changes when the six excluded records are restored, and explain why that sensitivity comparison contains known invalid records. A statistically significant score difference does not establish misinformation, clinical benefit, or public opinion.


## Readings

1. https://www.nih.gov/news-events/nih-research-matters/device-helps-people-paralysis-communicate
2. https://github.com/cjhutto/vaderSentiment#about-the-scoring

Printable copies for the hard-copy submission are included as the [NIH explainer](supplemental_materials/Reading_1_NIH_BCI_Explainer.pdf) and [VADER scoring documentation](supplemental_materials/Reading_2_VADER_Scoring.pdf).

The full annotated [reference list](supplemental_materials/References.md) provides starting points, method documentation, and original-project attribution.

## Credit 
This is an individual case-study adaptation of the team's DS 4002 project, *Assessing the Difference in Sentiment Between Research and News Articles on the Subject of Brain-Computer Interfaces*. The original materials are at https://github.com/allyoshea/DS4002_Project. Thanks to Dr. Loreto Alonzi and Naman Patel for guidance on the original project.

See [RIGHTS_AND_ATTRIBUTION.md](RIGHTS_AND_ATTRIBUTION.md). Article copyright remains with the original rights holders. The original project's MIT license does not transfer ownership of publisher articles. The NIH reading excludes its third-party photograph and logos. VADER documentation retains its own license.
