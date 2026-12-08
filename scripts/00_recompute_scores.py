"""Optional: reproduce case-study scores from the pinned original article extracts."""
from pathlib import Path
import argparse
import importlib.util
import pandas as pd
import nltk
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("audit", Path(__file__).with_name("03_sentence_audit.py"))
audit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(audit)


def recompute(data_dir, out_dir, article_dir=None):
    metadata = pd.read_csv(data_dir / "bci_article_scores.csv")
    analyzer = SentimentIntensityAnalyzer()
    results = []
    for row in metadata.itertuples():
        sentences = nltk.sent_tokenize(audit.read_article(row, article_dir))
        if not sentences:
            raise ValueError(f"Article {row.article_id} contains no sentences.")
        scores = pd.DataFrame([analyzer.polarity_scores(s) for s in sentences])
        result = {"article_id": row.article_id, "sentence_count": len(sentences)}
        result.update({f"mean_{key}": scores[key].mean() for key in ["neg", "neu", "pos", "compound"]})
        results.append(result)
    out_dir.mkdir(parents=True, exist_ok=True)
    output = pd.DataFrame(results)
    output.to_csv(out_dir / "recomputed_scores.csv", index=False)
    merged = metadata.merge(output, on="article_id", suffixes=("_supplied", "_recomputed"), validate="one_to_one")
    diff = merged.mean_compound_recomputed - merged.mean_compound_supplied
    print(f"Recomputed {len(output)} articles. Largest absolute compound difference: {diff.abs().max():.12f}")
    print("Differences can indicate tokenizer/version changes. Do not silently replace the supplied scores.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", type=Path, default=ROOT / "data")
    parser.add_argument("--out-dir", type=Path, default=ROOT / "outputs")
    parser.add_argument("--article-dir", type=Path, help="Override bundled data/articles.")
    args = parser.parse_args()
    recompute(args.data_dir, args.out_dir, args.article_dir)
