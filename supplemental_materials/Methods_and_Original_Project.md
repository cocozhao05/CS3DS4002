# Method notes and connection to the original project

## The question and the unit of analysis

Ask whether the sampled news/media articles have a different **mean VADER compound score** than the sampled scientific articles. A BCI translates measured brain activity into signals for an external device. Neither a positive score nor a positive news story establishes that a device is safe or effective.

VADER scores each sentence segment from -1 to +1. Average those scores within an article. Then compare article averages, giving each article equal weight. Do not pool all sentences into one independent-samples test: sentences from the same article are related, and long articles would contribute more observations.

## Welch's t-test in plain language

The null hypothesis is that the two groups have equal population mean scores; the alternative is that they differ. Welch's test allows the group variances to differ. The script calculates `ttest_ind(news, scientific, equal_var=False, alternative="two-sided")` and its 95% confidence interval. Use alpha = 0.05, chosen before interpreting results.

The effect is `mean(news) - mean(scientific)`. Report group sample sizes, means, and standard deviations, followed by the difference, its confidence interval, and the p-value. SD describes variation among article scores; it is not an uncertainty interval for the mean. A p-value is not the probability that the null hypothesis is true, nor a measure of practical importance.

Inspect the plots for unusual observations and non-comparable distributions. Welch's test still depends on approximately independent observations and an adequate approximation for the sampling distribution of the means. Convenience sampling and repeated stories can weaken interpretation. Treat inference as exploratory and conditional on this corpus; do not generalize automatically to all journalism or all scientific research.

## How to audit a sentence

Read its context before assigning positive, neutral, or negative tone. Do not classify a sentence as negative merely because it mentions paralysis, or as positive merely because a method is statistically significant. Those examples illustrate possible ambiguity, not fixed labeling rules. Write a short note explaining your interpretation.

VADER's conventional sentence labels use compound >= 0.05 for positive, <= -0.05 for negative, and the interval between for neutral. These thresholds classify sentences; they are not the significance threshold used by the t-test. Keep the primary article outcome continuous. A 12-sentence comparison with one reader is a classroom diagnostic, not validated ground truth.

## What this adaptation changes

The original MI-1 and MI-2 documents proposed comparing scientific and news sentiment. The final MI4 presentation described 60 articles and reported a 13.1-percentage-point difference in the proportion of sentences classified positive by its SciBERT-based classifier. That historical result is distinct from a difference in average VADER compound scores.

This case study narrows the required task to VADER, adds explicit data-quality review, and recomputes scores from a fixed snapshot using documented versions. Original stored VADER scores and counts are preserved because tokenization changes can alter the mean. The original article texts, all six team scripts, VADER and SciBERT result files, and original figures are included unchanged. The SciBERT files and original figures are optional historical context. Students are not asked to reproduce the presentation's numerical claim, and a different result is not a failure.

Bare SciBERT is a pretrained scientific-language model. The original script actually used `puzzz21/sci-sentiment-classify`, a fine-tuned classifier with labels p/n/o. Comparing its sentence-class fractions with VADER's compound score requires attention to different scales, segmentation rules, and training domains. Avoid treating the outputs as identical measurements or the model's reported training-domain performance as validation on this BCI corpus.

## A reasonable recommendation

The editorial briefing should explain what changes after removing documented invalid records and what the small sentence audit adds. Recommend a practical next step, such as a larger source-balanced sample, paired coverage of the same studies, manual coding by two readers, or removing reference sections consistently. Tie that recommendation to a limitation you actually observed.

Sources: the [VADER README](https://github.com/cjhutto/vaderSentiment#about-the-scoring), [SciPy t-test documentation](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.ttest_ind.html), [SciBERT paper](https://aclanthology.org/D19-1371/), [fine-tuned model card](https://huggingface.co/puzzz21/sci-sentiment-classify), and original team files. Full citations appear in References.md.
