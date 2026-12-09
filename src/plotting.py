"""Generate basic reproducible plots from derived tabular results."""
from pathlib import Path
import matplotlib.pyplot as plt

def plot_condition_counts(summary, output):
    ax=summary.plot(kind="bar", stacked=True, figsize=(9,5))
    ax.set_xlabel("Evidence condition"); ax.set_ylabel("Number of variants")
    ax.set_title("Judge labels by evidence condition")
    plt.tight_layout()
    Path(output).parent.mkdir(parents=True,exist_ok=True)
    plt.savefig(output,dpi=300)
    plt.close()
