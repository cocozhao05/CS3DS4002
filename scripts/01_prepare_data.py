"""Validate the supplied records and apply the documented review decisions."""
from pathlib import Path
import argparse
import json
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]


def prepare(data_dir, out_dir):
    data = pd.read_csv(data_dir / "bci_article_scores.csv")
    decisions = pd.read_csv(data_dir / "review_decisions.csv", keep_default_na=False)
    for name, frame in [("scores", data), ("decisions", decisions)]:
        if frame.article_id.isna().any() or frame.article_id.duplicated().any():
            raise ValueError(f"{name}: article IDs must be present and unique.")
    if set(data.article_id) != set(decisions.article_id):
        raise ValueError("Every article needs exactly one review decision.")
    if set(data.article_type) != {"Scientific", "News/Media"}:
        raise ValueError("Unexpected article type.")
    for col in ["mean_compound", "mean_neg", "mean_neu", "mean_pos", "word_count", "sentence_count"]:
        if not np.isfinite(pd.to_numeric(data[col], errors="coerce")).all():
            raise ValueError(f"Missing or nonnumeric {col}.")
    if not data.mean_compound.between(-1, 1).all():
        raise ValueError("Compound scores must lie in [-1, 1].")
    if not (data.sentence_count > 0).all():
        raise ValueError("Empty articles must not receive neutral scores.")
    for col in ["mean_neg", "mean_neu", "mean_pos"]:
        if not data[col].between(0, 1).all():
            raise ValueError(f"Invalid {col}.")
    if not np.allclose(data[["mean_neg", "mean_neu", "mean_pos"]].sum(axis=1), 1, atol=0.002):
        raise ValueError("VADER component proportions should sum to approximately one.")
    if not decisions.include_primary.isin([0, 1]).all():
        raise ValueError("include_primary must be 0 or 1.")
    if decisions.reason.str.strip().eq("").any():
        raise ValueError("Document a reason for every decision.")
    reviewed = data.merge(decisions, on="article_id", validate="one_to_one")
    retained = reviewed[reviewed.include_primary.eq(1)].copy()
    if retained.url.duplicated().any():
        raise ValueError("The primary sample still contains a duplicate URL.")
    if not (retained.groupby("article_type").size().reindex(["Scientific", "News/Media"], fill_value=0) >= 2).all():
        raise ValueError("At least two articles per group are needed.")
    out_dir.mkdir(parents=True, exist_ok=True)
    retained.to_csv(out_dir / "analysis_data.csv", index=False)
    reviewed[reviewed.include_primary.eq(0)].to_csv(out_dir / "excluded_records.csv", index=False)
    counts = pd.concat([
        data.groupby("article_type").size().rename("collected"),
        retained.groupby("article_type").size().rename("retained")
    ], axis=1).fillna(0).astype(int)
    counts["excluded"] = counts.collected - counts.retained
    counts.to_csv(out_dir / "sample_counts.csv")
    audit = {
        "candidate_records": len(data), "retained_records": len(retained),
        "duplicate_url_records_after_first": int(data.url.duplicated().sum()),
        "missing_publication_dates": int(data.publication_date.isna().sum()),
        "archived_label_conflicts": data.loc[data.article_type.ne(data.archived_metadata_type), "article_id"].tolist(),
        "excluded_ids": reviewed.loc[reviewed.include_primary.eq(0), "article_id"].tolist()
    }
    (out_dir / "data_audit.json").write_text(json.dumps(audit, indent=2) + "\n")
    print(counts.to_string())
    print(f"Saved validated data and audit to {out_dir}")
    return retained


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", type=Path, default=ROOT / "data")
    parser.add_argument("--out-dir", type=Path, default=ROOT / "outputs")
    args = parser.parse_args()
    prepare(args.data_dir, args.out_dir)
