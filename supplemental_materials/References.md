# References and reading guide

## Start with these two printed readings

**[1] National Institutes of Health.** "Device helps people with paralysis communicate." *NIH Research Matters*, October 7, 2026. https://www.nih.gov/news-events/nih-research-matters/device-helps-people-paralysis-communicate. Accessed December 7, 2026.

Read `Reading_1_NIH_BCI_Explainer.pdf` for an accessible example of how research is communicated to a general audience. Notice how descriptions of potential benefits coexist with a small study and future work. This is supplemental context published after the original September collection; it is not an added observation in the dataset. The printable version reproduces the article text without the photograph, image caption, navigation, or unrelated links.

**[2] C. J. Hutto.** "About the Scoring," *VADER-Sentiment-Analysis*, official project README. https://github.com/cjhutto/vaderSentiment#about-the-scoring. Accessed December 7, 2026.

Read `Reading_2_VADER_Scoring.pdf` for the distinction between compound scores and lexical proportions. This printable extract reproduces the complete scoring section and its MIT license. The case study uses the official repository's +/-0.05 sentence thresholds. The Read the Docs scoring page returned +/-0.5 when checked; that conflicting page is not used to define this workflow.

## Methods and background

**[3] C. J. Hutto and E. Gilbert.** "VADER: A Parsimonious Rule-Based Model for Sentiment Analysis of Social Media Text." *Proceedings of the International AAAI Conference on Web and Social Media*, 8(1), pp. 216-225, 2014. https://doi.org/10.1609/icwsm.v8i1.14550.

Original model paper. Useful for understanding why applying a tool developed around social-media language to scientific writing requires a domain check. The publisher landing page was access-blocked during preparation; the official VADER repository provides its citation and a paper copy under additional resources.

**[4] SciPy developers.** "scipy.stats.ttest_ind." *SciPy documentation*. https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.ttest_ind.html. Accessed December 7, 2026.

Use `equal_var=False` for Welch's test. The returned confidence interval describes the difference between the means in the order passed to the function. The case-study code was tested with SciPy 1.17.0; the live documentation may show a newer release.

**[5] I. Beltagy, K. Lo, and A. Cohan.** "SciBERT: A Pretrained Language Model for Scientific Text." *Proceedings of EMNLP-IJCNLP*, pp. 3615-3620, 2019. https://doi.org/10.18653/v1/D19-1371. https://aclanthology.org/D19-1371/.

Optional background. Pretraining on scientific text does not by itself create a validated sentiment classifier for the present corpus.

**[6] puzzz21.** "sci-sentiment-classify." *Hugging Face model card*. https://huggingface.co/puzzz21/sci-sentiment-classify. Accessed December 7, 2026.

The specific sentiment-fine-tuned SciBERT checkpoint identified in the original project's `scripts/02_sentiment.py`. Its model card describes p/n/o labels. Its published evaluation is not a validation result for this case study.

## Project and assignment sources

**[7] The Synapses: C. Zhao, A. O'Shea, and C. Grohe.** *Assessing the Difference in Sentiment Between Research and News Articles on the Subject of Brain-Computer Interfaces*. DS 4002, University of Virginia, 2026. https://github.com/allyoshea/DS4002_Project. Data and code snapshot: `db60808120da95d5ceb7bd0241ada4fe5f49bbf6`. The user-supplied `DS4002_Project-main (3).zip` was checked against that snapshot; all 94 source files match. The source manifest records their locations within this case study.

Supporting team materials supplied for this adaptation: MI-1, September 9, 2026; MI-2, September 18, 2026; and MI4 final presentation, September 30, 2026. The final presentation title is *Should We Put Implants in Our Brains? The News and Science Disagree.* These documents establish the selected course project; the case-study mission deliberately leaves its answer open.

**[8] L. Alonzi.** *CS3 Rubric - Case Study Create*. DS 4002, University of Virginia, supplied course handout, undated.

The case-study package follows its required hook, student rubric, data, scripts, supplemental readings, and repository organization. The handout acknowledges Jess Taggart and Streifer & Palmer (2020) for its purpose-task-criteria structure.

**Reuse reference.** NIH, "Frequently Asked Questions," copyright section. https://www.nih.gov/about-nih/frequently-asked-questions. Accessed December 7, 2026. NIH describes most site text as public domain, with exceptions such as third-party images and logos; those elements are omitted from the printable reading.
