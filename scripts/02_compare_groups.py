"""Compare article means with Welch's t-test; save tables and two figures."""
from pathlib import Path
import argparse
import json
import platform
import importlib.metadata
import numpy as np
import pandas as pd
from scipy import stats
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
GROUPS = ["Scientific", "News/Media"]
COLORS = ["#2B5778", "#C56A36"]


def compare(frame, label):
    """Every observation is ONE article, irrespective of sentence count."""
    arrays = {g: frame.loc[frame.article_type.eq(g), "mean_compound"].to_numpy() for g in GROUPS}
    if any(len(x) < 2 or not np.isfinite(x).all() for x in arrays.values()):
        raise ValueError("Need at least two finite article scores per group.")
    # Order matters: the estimated difference is News/Media minus Scientific.
    result = stats.ttest_ind(arrays["News/Media"], arrays["Scientific"], equal_var=False, alternative="two-sided")
    ci = result.confidence_interval(confidence_level=0.95)
    record = {"analysis": label, "n_news": len(arrays["News/Media"]), "n_scientific": len(arrays["Scientific"]),
              "mean_difference_news_minus_scientific": arrays["News/Media"].mean() - arrays["Scientific"].mean(),
              "ci95_low": ci.low, "ci95_high": ci.high, "welch_t": result.statistic,
              "welch_df": result.df, "p_two_sided": result.pvalue}
    return record, arrays


def run(data_dir, out_dir):
    data = pd.read_csv(out_dir / "analysis_data.csv")
    original = pd.read_csv(data_dir / "bci_article_scores.csv")
    summary = data.groupby("article_type")["mean_compound"].agg(n="size", mean="mean", sd="std").reindex(GROUPS)
    summary["sem"] = summary.sd / np.sqrt(summary.n)
    summary.to_csv(out_dir / "group_summary.csv")
    primary, arrays = compare(data, "primary_after_documented_exclusions")
    sensitivity, _ = compare(original, "all_60_candidates_including_known_bad_records")
    pd.DataFrame([primary, sensitivity]).to_csv(out_dir / "welch_comparison.csv", index=False)

    rng = np.random.default_rng(4002)
    fig, ax = plt.subplots(figsize=(7, 4.8), layout="constrained")
    bp = ax.boxplot([arrays[g] for g in GROUPS], tick_labels=[f"{g} (n={len(arrays[g])})" for g in GROUPS], patch_artist=True, widths=0.38, showfliers=False)
    for box, color in zip(bp["boxes"], COLORS):
        box.set_facecolor(color); box.set_alpha(0.2)
    for i, (g, color) in enumerate(zip(GROUPS, COLORS), 1):
        ax.scatter(rng.normal(i, 0.045, len(arrays[g])), arrays[g], s=28, color=color, alpha=0.85)
    ax.axhline(0, color="#777777", linewidth=0.7)
    ax.set(title="BCI article sentiment after documented exclusions", ylabel="Mean sentence-level VADER compound score")
    ax.text(0.01, -0.19, "One dot = one article. Boxes show medians and interquartile ranges.\nCompound scale: -1 to +1; the displayed axis zooms to the observed range.",
            transform=ax.transAxes, fontsize=9)
    ax.spines[["top", "right"]].set_visible(False)
    fig.savefig(out_dir / "figure_1_article_sentiment.png", dpi=220, bbox_inches="tight")
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(7, 4.8), layout="constrained")
    for g, color in zip(GROUPS, COLORS):
        d = data[data.article_type.eq(g)]
        ax.scatter(d.word_count, d.mean_compound, label=f"{g} (n={len(d)})", color=color, s=34, alpha=0.85)
    ax.set_xscale("log")
    ax.axhline(0, color="#777777", linewidth=0.7)
    ax.set(title="Does article length accompany differences in sentiment?", xlabel="Words in the archived extract (log scale)", ylabel="Mean sentence-level VADER compound score")
    ax.legend(frameon=False)
    ax.spines[["top", "right"]].set_visible(False)
    fig.savefig(out_dir / "figure_2_length_and_sentiment.png", dpi=220, bbox_inches="tight")
    plt.close(fig)

    versions = {p: importlib.metadata.version(p) for p in ["numpy", "pandas", "scipy", "matplotlib"]}
    versions["python"] = platform.python_version()
    (out_dir / "analysis_versions.json").write_text(json.dumps(versions, indent=2) + "\n")
    print(summary.round(5).to_string())
    print(pd.DataFrame([primary, sensitivity]).round(6).to_string(index=False))
    print("The all-candidate comparison is a sensitivity check, not a valid replacement for cleaning.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", type=Path, default=ROOT / "data")
    parser.add_argument("--out-dir", type=Path, default=ROOT / "outputs")
    args = parser.parse_args()
    run(args.data_dir, args.out_dir)
