"""
Nama: Fairuza Luthfiana
NIM: F1D02310111
"""

import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from PySide6.QtWidgets import QWidget, QVBoxLayout, QSizePolicy

PALETTE = ["#4E79A7", "#F28E2B", "#E15759", "#76B7B2",
           "#59A14F", "#EDC948", "#B07AA1", "#FF9DA7"]
BG_COLOR = "#F7F9FC"
AXES_BG = "#FFFFFF"
GRID_COLOR = "#E0E6EF"
TEXT_COLOR = "#2C3E50"


class ChartCanvas(FigureCanvas):
    def __init__(self, parent=None, width=6, height=4, dpi=100):
        self.fig = Figure(figsize=(width, height), dpi=dpi, facecolor=BG_COLOR)
        super().__init__(self.fig)
        self.setParent(parent)
        self.setSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        self.updateGeometry()
        self._style_defaults()

    def _style_defaults(self):
        plt.rcParams.update({
            "font.family": "DejaVu Sans",
            "axes.facecolor": AXES_BG,
            "axes.edgecolor": GRID_COLOR,
            "axes.labelcolor": TEXT_COLOR,
            "xtick.color": TEXT_COLOR,
            "ytick.color": TEXT_COLOR,
            "text.color": TEXT_COLOR,
            "grid.color": GRID_COLOR,
        })

    def clear_fig(self):
        self.fig.clear()
        self.fig.set_facecolor(BG_COLOR)

    def draw_safe(self):
        self.fig.tight_layout(pad=1.8)
        self.draw()


def draw_sales_by_product_line(canvas: ChartCanvas, df: pd.DataFrame):
    canvas.clear_fig()
    ax = canvas.fig.add_subplot(111)

    data = df.groupby("Product line")["Sales"].sum().sort_values(ascending=False)
    colors = PALETTE[:len(data)]
    bars = ax.bar(data.index, data.values, color=colors, edgecolor="white", linewidth=0.8)

    ax.set_title("Total Penjualan per Kategori Produk", fontsize=13, fontweight="bold",
                 color=TEXT_COLOR, pad=12)
    ax.set_xlabel("Kategori Produk", fontsize=10)
    ax.set_ylabel("Total Penjualan (USD)", fontsize=10)
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{x:,.0f}"))
    ax.set_xticklabels(data.index, rotation=20, ha="right", fontsize=8)
    ax.grid(axis="y", linestyle="--", alpha=0.6)
    ax.set_axisbelow(True)

    for bar in bars:
        h = bar.get_height()
        ax.text(bar.get_x() + bar.get_width() / 2, h + h * 0.01,
                f"{h:,.0f}", ha="center", va="bottom", fontsize=7.5, color=TEXT_COLOR)

    canvas.draw_safe()


def draw_payment_distribution(canvas: ChartCanvas, df: pd.DataFrame):
    canvas.clear_fig()
    ax = canvas.fig.add_subplot(111)

    data = df["Payment"].value_counts()
    wedges, texts, autotexts = ax.pie(
        data.values, labels=data.index,
        colors=PALETTE[:len(data)],
        autopct="%1.1f%%", startangle=140,
        wedgeprops={"edgecolor": "white", "linewidth": 2},
        textprops={"fontsize": 10, "color": TEXT_COLOR}
    )
    for at in autotexts:
        at.set_fontsize(9)
        at.set_color("white")
        at.set_fontweight("bold")

    ax.set_title("Distribusi Metode Pembayaran", fontsize=13, fontweight="bold",
                 color=TEXT_COLOR, pad=12)
    canvas.draw_safe()


def draw_daily_revenue_trend(canvas: ChartCanvas, df: pd.DataFrame):
    canvas.clear_fig()
    ax = canvas.fig.add_subplot(111)

    df2 = df.dropna(subset=["Date"])
    daily = df2.groupby("Date")["Sales"].sum().reset_index()
    daily = daily.sort_values("Date")

    ax.plot(daily["Date"], daily["Sales"], color=PALETTE[0], linewidth=2,
            marker="o", markersize=3, markerfacecolor=PALETTE[1])
    ax.fill_between(daily["Date"], daily["Sales"], alpha=0.15, color=PALETTE[0])

    ax.set_title("Tren Pendapatan Harian", fontsize=13, fontweight="bold",
                 color=TEXT_COLOR, pad=12)
    ax.set_xlabel("Tanggal", fontsize=10)
    ax.set_ylabel("Total Penjualan (USD)", fontsize=10)
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{x:,.0f}"))
    ax.tick_params(axis="x", rotation=25, labelsize=8)
    ax.grid(linestyle="--", alpha=0.5)
    ax.set_axisbelow(True)

    canvas.draw_safe()

def draw_avg_rating_by_product(canvas: ChartCanvas, df: pd.DataFrame):
    canvas.clear_fig()
    ax = canvas.fig.add_subplot(111)

    data = df.groupby("Product line")["Rating"].mean().sort_values()
    colors = PALETTE[:len(data)]
    bars = ax.barh(data.index, data.values, color=colors, edgecolor="white")

    ax.set_title("Rata-rata Rating per Kategori Produk", fontsize=13, fontweight="bold",
                 color=TEXT_COLOR, pad=12)
    ax.set_xlabel("Rating (1–10)", fontsize=10)
    ax.set_xlim(0, 10)
    ax.grid(axis="x", linestyle="--", alpha=0.5)
    ax.set_axisbelow(True)

    for bar in bars:
        w = bar.get_width()
        ax.text(w + 0.05, bar.get_y() + bar.get_height() / 2,
                f"{w:.2f}", va="center", fontsize=9, color=TEXT_COLOR)

    canvas.draw_safe()

def draw_gender_by_branch(canvas: ChartCanvas, df: pd.DataFrame):
    canvas.clear_fig()
    ax = canvas.fig.add_subplot(111)

    pivot = df.groupby(["Branch", "Gender"]).size().unstack(fill_value=0)
    x = range(len(pivot.index))
    width = 0.35

    if "Male" in pivot.columns:
        ax.bar([i - width / 2 for i in x], pivot["Male"], width,
               label="Male", color=PALETTE[0], edgecolor="white")
    if "Female" in pivot.columns:
        ax.bar([i + width / 2 for i in x], pivot["Female"], width,
               label="Female", color=PALETTE[1], edgecolor="white")

    ax.set_title("Jumlah Transaksi per Cabang & Gender", fontsize=13, fontweight="bold",
                 color=TEXT_COLOR, pad=12)
    ax.set_xticks(list(x))
    ax.set_xticklabels(pivot.index, fontsize=10)
    ax.set_ylabel("Jumlah Transaksi", fontsize=10)
    ax.legend(fontsize=9)
    ax.grid(axis="y", linestyle="--", alpha=0.5)
    ax.set_axisbelow(True)

    canvas.draw_safe()

CHART_FUNCTIONS = {
    "Penjualan per Kategori Produk (Bar)": draw_sales_by_product_line,
    "Metode Pembayaran (Pie)": draw_payment_distribution,
    "Tren Pendapatan Harian (Line)": draw_daily_revenue_trend,
    "Rating per Kategori Produk (Horizontal Bar)": draw_avg_rating_by_product,
    "Transaksi per Cabang & Gender (Grouped Bar)": draw_gender_by_branch,
}


class ChartWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        self.canvas = ChartCanvas(self)
        layout.addWidget(self.canvas)

    def render(self, chart_name: str, df: pd.DataFrame):
        fn = CHART_FUNCTIONS.get(chart_name)
        if fn and not df.empty:
            fn(self.canvas, df)

    def save_to_png(self, filepath: str):
        self.canvas.fig.savefig(filepath, dpi=150, bbox_inches="tight",
                                facecolor=BG_COLOR)
