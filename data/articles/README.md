# Data dictionary and provenance

## What these files contain

`bci_article_scores.csv` contains 60 candidate records from The Synapses' BCI project, joined one-to-one by the unique article IDs in the selected final snapshot. An earlier planning document warns that IDs were reused across collection batches; that is why this case study uses one pinned final snapshot and never merges different batches by ID.

`review_decisions.csv` supplies a transparent starting set of inclusion decisions. `optional_archived_scibert_scores.csv` contains the original 60-row transformer summary, unchanged. `provenance.json` records the source commit, file hashes, authors, dates, and scoring versions.

**Original team:** Coco Zhao, Ally O'Shea, Carter Grohe; DS 4002, UVA. The original README describes collection on September 14-24, 2026. The final CSV's `retrieved_at` values span September 23-25, 2026. These are different source records of timing; the case study preserves that discrepancy. Recorded nonmissing publication dates span January 30, 2024 to August 28, 2026. They are scraped metadata, not independently verified dates.

**Source repository:** https://github.com/allyoshea/DS4002_Project  
**Frozen commit:** `db60808120da95d5ceb7bd0241ada4fe5f49bbf6`  
**Case-study preparation:** December 7, 2026.

## Original team files included unchanged

| File or folder | Contents |
|---|---|
| `articles/` | All 60 original saved text extracts, including the documented problematic records |
| `articles.csv` | Original article IDs, publisher/source, date, title, author, URL, description, text path, and retrieval timestamp |
| `urls.txt` | Original source URL list |
| `article_length_results.csv` | Original length results and archived article-type labels |
| `vader_sentiment_data.csv` | Original VADER sentence counts and mean negative, neutral, positive, and compound scores |
| `sentiment_results.csv` | Original article-level SciBERT sentence-class proportions |
| `sentence_sentiment_results.csv` | Original sentence text, class predictions, and scores for 15,662 segments |

These files come directly from the supplied repository ZIP. They have not been cleaned, relabeled, or regenerated. `optional_archived_scibert_scores.csv` is a byte-identical convenience copy of `sentiment_results.csv` retained for compatibility with the first CS3 package.

The added `bci_article_scores.csv`, `review_decisions.csv`, and `provenance.json` support the teaching exercise. Read the [original data README](../supplemental_materials/original_project_documentation/data/README.md) for the team's original descriptions and the [manifest](../supplemental_materials/Original_Repository_Manifest.json) for file-level provenance.

## Dictionary for bci_article_scores.csv

| Variable | Type | Meaning and limitations |
|---|---|---|
| `article_id` | Integer | Unique ID 1-60 within the pinned final snapshot |
| `article_type` | Category | Original analysis rule: IDs 1-30 Scientific, 31-60 News/Media |
| `archived_metadata_type` | Category | Label preserved from the original length table; differs for IDs 37 and 45 |
| `title` | Text | Scraped title; may reveal a failed extraction |
| `source` | Text | Original website/domain |
| `url` | URL | Publisher source; IDs 15 and 16 have the same URL |
| `publication_date` | ISO date or blank | Parsed original date; missing for ID 6 |
| `retrieved_at` | Datetime text | Original retrieval timestamp; timezone was not recorded |
| `word_count` | Integer | Words in the archived extract, using `\b[\w'-]+\b`; may include non-article material |
| `sentence_count` | Integer | Number of English NLTK sentence segments in this case-study recomputation |
| `mean_compound` | Number, -1 to +1 | Unweighted mean of the VADER compound scores over an article's sentence segments; primary outcome |
| `mean_neg` | Number, 0 to 1 | Mean VADER negative lexical proportion over segments |
| `mean_neu` | Number, 0 to 1 | Mean VADER neutral lexical proportion over segments |
| `mean_pos` | Number, 0 to 1 | Mean VADER positive lexical proportion over segments; not the proportion of sentences classified positive |
| `archived_mean_compound` | Number | Original project's stored VADER mean, retained for comparison |
| `archived_sentence_count` | Integer | Original project's stored VADER sentence count |
| `raw_text_url` | URL | Link to the archived extract at the frozen Git commit |
| `raw_text_sha256` | Text | SHA-256 digest used to verify the original extract's exact bytes |

`mean_neg + mean_neu + mean_pos` is approximately 1. None of those components is interchangeable with the compound score. Values are model outputs, not human sentiment labels.

## Documented review decisions

The final saved extracts were inspected. Apply content-based exclusion rules before inspecting the direction of the group difference. A short article is not automatically invalid.

| ID | Initial group | Decision and evidence |
|---|---|---|
| 5 | Scientific | Exclude: an abstract, subscription information, and references, without the full article body |
| 6 | Scientific | Exclude: human-verification page; title says Radware Bot Manager Captcha |
| 16 | Scientific | Exclude: same URL and byte-identical extract as ID 15; keep the first record |
| 37 | News/Media | Exclude: saved content is access/subscription information, not the news article |
| 45 | News/Media | Exclude: access information, a supplement note, and a correction; the article body is absent |
| 46 | News/Media | Exclude: the extract explicitly ends at a STAT+ subscription boundary |

The primary sample is 27 Scientific and 27 News/Media articles. ID 59 is short but contains a coherent funding news story; it is retained. IDs 37 and 45 are labeled Scientific in the archived length table, while the original analysis scripts group them as News/Media. Their publisher is Nature, illustrating why a publisher name alone is not a reliable genre label. Their exclusions make this conflict irrelevant to the primary group comparison.

## What remains uncertain

The retained extracts have not been certified as clean full texts. References, menus, quoted speech, and other webpage material can affect scores. Articles were selected by the original team, not sampled randomly; topic, source, date, article length, and repeated coverage may all be confounded with genre. Equal article weighting prevents long articles from directly dominating the group mean, but it does not resolve these biases. A small sentence audit cannot validate every article.

The scripts keep the precomputed case-study scores fixed. If you make new text-cleaning decisions, recompute scores and record your preprocessing separately. Do not remove valid low- or high-scoring articles to obtain a preferred result.

## Optional archived SciBERT dictionary

| Variable | Meaning |
|---|---|
| `article_id` | Same snapshot ID |
| `sentences` | Sentence count from the original transformer's separate segmentation/filtering procedure |
| `positive_pct`, `negative_pct`, `neutral_pct` | Fractions on a 0-1 scale, despite the `_pct` suffix; fraction of analyzed segments assigned each class |
| `overall_sentiment` | Most frequent sentence class within the article |

The original code used `puzzz21/sci-sentiment-classify`, a sentiment-fine-tuned SciBERT model; it did not use bare SciBERT as an off-the-shelf sentiment classifier. Original segmentation removed spans shorter than 20 characters and truncated model inputs to 512 tokens. This differs from the VADER workflow and complicates direct model comparisons.
