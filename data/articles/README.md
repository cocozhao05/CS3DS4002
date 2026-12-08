# Data dictionary and provenance

**Original team:** Coco Zhao, Ally O'Shea, Carter Grohe; DS 4002, UVA. The original README describes collection on September 14-24, 2026. The final CSV's `retrieved_at` values span September 23-25, 2026. These are different source records of timing; the case study preserves that discrepancy. Recorded nonmissing publication dates span January 30, 2024 to August 28, 2026. They are scraped metadata, not independently verified dates.

## Original team files included unchanged

| File or folder | Contents |
|---|---|
| `data/articles` | All 60 original saved text extracts, including the documented problematic records |
| `articles.csv` | Original article IDs, publisher/source, date, title, author, URL, description, text path, and retrieval timestamp |
| `urls.txt` | Original source URL list |
| `article_length_results.csv` | Original length results and archived article-type labels |
| `vader_sentiment_data.csv` | Original VADER sentence counts and mean negative, neutral, positive, and compound scores |
| `sentiment_results.csv` | Original article-level SciBERT sentence-class proportions |
| `sentence_sentiment_results.csv` | Original sentence text, class predictions, and scores for 15,662 segments |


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


