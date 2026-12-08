# Who Sounds More Optimistic?
## A case study of brain-computer interfaces in news and science

**Case-study author:** Coco Zhao, University of Virginia, DS 4002  
**Original project:** The Synapses - Coco Zhao, Ally O'Shea, and Carter Grohe  
**Audience:** Second-year UVA students with introductory Python and statistics  
**Case-study repository:** https://github.com/cocozhao05/CS3DS4002

Imagine you are a data reporter for a UVA student science publication. Your editor wants to know whether news coverage of brain-computer interfaces (BCIs) sounds more optimistic than scientific writing about the same technology. Use article-level sentiment scores, inspect the underlying text, and decide what the evidence can support.

Start with [Hook.pdf](Hook.pdf), then read [Rubric.pdf](Rubric.pdf). The assignment asks for an evidence-based editorial briefing, not a predetermined finding. You do not need to train a neural network or scrape publishers' websites.

## What is included?

| Location | Purpose |
|---|---|
| `Hook.pdf` | One-page scenario and mission |
| `Rubric.pdf` | Two-page purpose, task, deliverables, and success criteria |
| `data/` | Original 60 article text files, metadata, VADER and SciBERT results, plus the case-study analysis table and review decisions |
| `scripts/` | The team's six original scripts, plus four case-study helper scripts |
| `supplemental_materials/` | Two printable readings, the team's original figures and documentation, method notes, references, and editable documents |
| `requirements.txt` | Python dependencies for the student workflow |
| `outputs/` | Destination for your generated tables, figures, and local sentence audit |

## Materials reused from the original project

All **94 files** from the supplied original repository are retained byte-for-byte. A [source manifest](supplemental_materials/Original_Repository_Manifest.json) records every original path, destination, and file hash.

| Original project material | Location in this case study |
|---|---|
| 60 collected article extracts | `data/articles/001.txt` through `060.txt` |
| Article metadata, URLs, length table, and saved VADER/SciBERT results | Original filenames directly in `data/` |
| Six collection, sentiment-analysis, and EDA scripts | Original filenames directly in `scripts/` |
| 15 original figures and the EDA table | `supplemental_materials/original_project_results/` |
| Original README, data dictionary, script notes, and environment list | `supplemental_materials/original_project_documentation/` |
| Original project license | `LICENSE` |

The hook, student rubric, readings, review decisions, and four helper scripts adapt those materials for CS3. The added analysis table contains recomputed VADER scores; the team's saved VADER and SciBERT results remain available in their original files. Start with the teaching workflow below. For the original scripts and optional reproduction, see the [original-project guide](supplemental_materials/Original_Project_Guide.md).

## Dataset and scope

The original team collected 60 candidate BCI articles. Its analysis scripts grouped IDs 1-30 as Scientific and IDs 31-60 as News/Media. This case study preserves that grouping and keeps the inconsistent archived metadata labels in a separate column. The attached presentation described a 30/30 sample; the archived length table instead labels two Nature news items as Scientific. Both have unusable extracts and are excluded from the primary teaching sample.

The supplied review decisions remove six records: one duplicate, one CAPTCHA response, two access-only pages, and two partial articles. This leaves **54 articles, 27 in each group**. Equal group sizes are incidental; do not discard valid observations just to balance the groups. These exclusions address observed problems but do not guarantee that all remaining extracts are clean or that the sample is representative.

VADER scores were **recomputed for this case study** with VADER 3.3.2 and NLTK 3.9.2 from the original repository's frozen text snapshot. The original scores and sentence counts are retained as comparison columns. Tokenizer differences mean the new values need not match the original presentation. The underlying text may contain references or webpage material. Inspect examples and qualify your conclusion.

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

### 1. Inspect and prepare the data

Read `data/review_decisions.csv` and the linked evidence in `data/README.md`. Document any justified changes to the inclusion decisions. Then run:

```bash
python scripts/01_prepare_data.py
```

This validates IDs, score ranges, and decisions, checks that no duplicate URLs remain, and saves the retained data, exclusions, and sample counts. It does not silently fill missing metadata or assign zero sentiment to empty text.

### 2. Compare the groups

```bash
python scripts/02_compare_groups.py
```

Read `outputs/group_summary.csv` and `outputs/welch_comparison.csv`. The difference is **News/Media minus Scientific**. The test is two-sided Welch's t-test with a 95% confidence interval. Every observation is one article. The script also saves two figures and a comparison using all 60 candidates to show the consequences of retaining known data problems.

The two figures show (1) article sentiment distributions and (2) article length versus sentiment. Write your own captions and interpretation. Do not call standard deviation a confidence interval, or treat each sentence as an independent article.

### 3. Audit the model on 12 sentences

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

## Optional extensions

- Recompute all supplied scores with `python scripts/00_recompute_scores.py`. This reads the 60 bundled original extracts and saves a separate comparison file. Use `--article-dir /path/to/data/articles` to point to another verified local copy.
- Explore `data/optional_archived_scibert_scores.csv` after reading `supplemental_materials/Methods_and_Original_Project.md`. Its `positive_pct` is a fraction of sentences given a positive class, not VADER's `mean_pos` or compound score. No SciBERT model download is required for the core task.
- Review reference sections or repeated coverage of the same event and propose a more careful sampling or text-cleaning strategy.

## Readings and references

1. https://www.nih.gov/news-events/nih-research-matters/device-helps-people-paralysis-communicate
2. https://github.com/cjhutto/vaderSentiment#about-the-scoring

Printable copies for the hard-copy submission are included as the [NIH explainer](supplemental_materials/Reading_1_NIH_BCI_Explainer.pdf) and [VADER scoring documentation](supplemental_materials/Reading_2_VADER_Scoring.pdf).

The full annotated [reference list](supplemental_materials/References.md) provides starting points, method documentation, and original-project attribution.

## Credit and reuse

This is an individual case-study adaptation of the team's DS 4002 project, *Assessing the Difference in Sentiment Between Research and News Articles on the Subject of Brain-Computer Interfaces*. The original materials are at https://github.com/allyoshea/DS4002_Project. Thanks to Dr. Loreto Alonzi and Naman Patel for guidance on the original project.

See [RIGHTS_AND_ATTRIBUTION.md](RIGHTS_AND_ATTRIBUTION.md). Article copyright remains with the original rights holders. The original project's MIT license does not transfer ownership of publisher articles. The NIH reading excludes its third-party photograph and logos. VADER documentation retains its own license.
