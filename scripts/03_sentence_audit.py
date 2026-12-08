"""Prepare a blinded 12-sentence audit, then compare completed human labels with VADER."""
from pathlib import Path
import argparse
import hashlib
import json
import urllib.request
import pandas as pd
import numpy as np
import nltk
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

ROOT = Path(__file__).resolve().parents[1]


def read_article(row, article_dir=None):
    if article_dir is not None:
        payload = (article_dir / f"{int(row.article_id):03d}.txt").read_bytes()
    elif (ROOT / "data" / "articles").is_dir():
        payload = (ROOT / "data" / "articles" / f"{int(row.article_id):03d}.txt").read_bytes()
    else:
        request = urllib.request.Request(row.raw_text_url, headers={"User-Agent": "BCI-Case-Study/1.0"})
        with urllib.request.urlopen(request, timeout=30) as response:
            payload = response.read()
    if hashlib.sha256(payload).hexdigest() != row.raw_text_sha256:
        raise ValueError(f"Article {row.article_id}: the text differs from the pinned snapshot.")
    return payload.decode("utf-8")


def prepare(out_dir, article_dir=None):
    data = pd.read_csv(out_dir / "analysis_data.csv")
    rng = np.random.default_rng(4002)
    rows = []
    for group in ["Scientific", "News/Media"]:
        candidates = data[data.article_type.eq(group)].sort_values("article_id")
        # Three articles per group, two eligible sentences per article.
        selected = rng.choice(candidates.article_id.to_numpy(), size=3, replace=False)
        for article_id in selected:
            row = candidates[candidates.article_id.eq(article_id)].iloc[0]
            sentences = nltk.sent_tokenize(read_article(row, article_dir))
            eligible = [(n, s) for n, s in enumerate(sentences, 1) if 8 <= len(s.split()) <= 50]
            if len(eligible) < 2:
                raise ValueError(f"Article {article_id} has too few eligible sentences. Record a replacement before proceeding.")
            for index in rng.choice(len(eligible), size=2, replace=False):
                number, sentence = eligible[index]
                rows.append({"article_id": int(article_id), "article_type": group, "sentence_number": number,
                             "source_url": row.url, "sentence": sentence, "human_label": "", "notes": ""})
    target = out_dir / "sentence_audit.csv"
    if target.exists():
        raise FileExistsError(f"{target} already exists; move it aside to preserve your labels.")
    pd.DataFrame(rows).to_csv(target, index=False)
    print(f"Saved {len(rows)} sentences to {target} without model predictions.")
    print("Read the sentence and its context, label positive/neutral/negative, and note ambiguous or non-article text.")
    print("Then run this script with the score command. These 12 examples are a diagnostic, not a validation dataset.")


def score(out_dir):
    data = pd.read_csv(out_dir / "sentence_audit.csv", keep_default_na=False)
    data["human_label"] = data.human_label.str.lower().str.strip()
    if len(data) != 12 or not data.human_label.isin(["positive", "neutral", "negative"]).all():
        raise ValueError("Complete all 12 human labels before revealing the model predictions.")
    analyzer = SentimentIntensityAnalyzer()
    data["compound"] = data.sentence.map(lambda s: analyzer.polarity_scores(s)["compound"])
    data["vader_label"] = np.select([data.compound.ge(0.05), data.compound.le(-0.05)], ["positive", "negative"], default="neutral")
    data["agreement"] = data.human_label.eq(data.vader_label)
    data.to_csv(out_dir / "sentence_audit_scored.csv", index=False)
    summary = {"n_sentences": len(data), "n_agree": int(data.agreement.sum()), "agreement_fraction": float(data.agreement.mean()),
               "warning": "One reader and 12 sampled sentences do not establish model accuracy on BCI writing."}
    (out_dir / "audit_summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["prepare", "score"])
    parser.add_argument("--out-dir", type=Path, default=ROOT / "outputs")
    parser.add_argument("--article-dir", type=Path, help="Override the bundled data/articles directory. If no local directory exists, fetch pinned text URLs.")
    args = parser.parse_args()
    if args.action == "prepare":
        prepare(args.out_dir, args.article_dir)
    else:
        score(args.out_dir)
