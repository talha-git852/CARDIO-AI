"""Matplotlib charts used by the Streamlit tabs."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import streamlit as st
from streamlit_app.components.style import PRIMARY, INK, MUTED, LINE


def _clean_axes(ax):
    # Remove the top and right border and soften the rest
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_color(LINE)
    ax.tick_params(colors=MUTED, labelsize=9)
    ax.xaxis.label.set_color(MUTED)
    ax.yaxis.label.set_color(MUTED)


def _show(fig):
    fig.tight_layout()
    st.pyplot(fig, width="stretch")
    plt.close(fig)


def confusion_matrix_chart(matrix):
    matrix = np.array(matrix)
    fig, ax = plt.subplots(figsize=(5.2, 3.6))
    ax.imshow(matrix, cmap="Reds", alpha=0.85)
    for row in range(2):
        for col in range(2):
            color = "white" if matrix[row, col] > matrix.max() / 2 else INK
            ax.text(col, row, f"{matrix[row, col]:,}", ha="center", va="center",
                    fontsize=15, fontweight="bold", color=color)
    ax.set_xticks([0, 1], ["Predicted 0", "Predicted 1"])
    ax.set_yticks([0, 1], ["Actual 0", "Actual 1"])
    ax.tick_params(colors=MUTED)
    for side in ax.spines.values():
        side.set_visible(False)
    _show(fig)


def metrics_bar_chart(values):
    """Horizontal bars for a dict such as {'Accuracy': 0.73, ...} (values between 0 and 1)."""
    names = list(values)[::-1]
    numbers = [values[name] for name in names]
    fig, ax = plt.subplots(figsize=(5.2, 3.6))
    bars = ax.barh(names, numbers, color=PRIMARY, height=0.6)
    for bar, number in zip(bars, numbers):
        ax.text(number + 0.01, bar.get_y() + bar.get_height() / 2, f"{number:.3f}",
                va="center", fontsize=10, color=INK)
    ax.set_xlim(0, 1.1)
    ax.set_xlabel("Score on the test data")
    _clean_axes(ax)
    _show(fig)


def comparison_bar_chart(table, metric, selected):
    """One bar per model for the chosen metric. The selected model is highlighted."""
    table = table.sort_values(metric)
    colors = [PRIMARY if name == selected else "#C9CED8" for name in table["model"]]
    fig, ax = plt.subplots(figsize=(9.5, 3.8))
    bars = ax.barh(table["model"], table[metric], color=colors, height=0.62)
    low = max(0.0, table[metric].min() - 0.05)
    for bar, number in zip(bars, table[metric]):
        ax.text(number + 0.002, bar.get_y() + bar.get_height() / 2, f"{number:.4f}",
                va="center", fontsize=9, color=INK)
    ax.set_xlim(low, table[metric].max() + 0.035)
    ax.set_xlabel(f"{metric.upper()} on the validation data")
    _clean_axes(ax)
    _show(fig)


def importance_bar_chart(table):
    table = table.sort_values("importance_mean")
    fig, ax = plt.subplots(figsize=(7.5, 4.4))
    ax.barh(table["feature"], table["importance_mean"], xerr=table["importance_std"],
            color=PRIMARY, height=0.62, error_kw={"ecolor": MUTED, "capsize": 3, "elinewidth": 1})
    ax.set_xlabel("Drop in validation F1 when the feature is shuffled")
    _clean_axes(ax)
    _show(fig)


def split_bar_chart(split):
    """One stacked bar showing the train, validation and test sizes."""
    colors = [INK, "#7A5C99", PRIMARY]
    fig, ax = plt.subplots(figsize=(9.5, 1.2))
    left = 0
    for (name, size), color in zip(split.items(), colors):
        ax.barh(0, size, left=left, color=color, height=0.6)
        ax.text(left + size / 2, 0, f"{name}\n{size:,}", ha="center", va="center", color="white", fontsize=9)
        left += size
    ax.set_xlim(0, left)
    ax.axis("off")
    _show(fig)


def what_if_chart(xs, scores, current_x, current_score, xlabel):
    fig, ax = plt.subplots(figsize=(5.2, 3.2))
    ax.plot(xs, scores, color=PRIMARY, linewidth=2.2)
    ax.axhline(0.5, color=LINE, linestyle="--", linewidth=1)
    ax.scatter([current_x], [current_score], color=INK, zorder=5, s=40)
    ax.set_ylim(0, 1)
    ax.set_xlabel(xlabel, fontsize=9)
    ax.set_ylabel("Model score (class 1)", fontsize=9)
    _clean_axes(ax)
    _show(fig)
