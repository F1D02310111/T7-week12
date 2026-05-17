"""
Nama: Fairuza Luthfiana
NIM: F1D02310111
"""

import os
from datetime import datetime

import pandas as pd
from PySide6.QtCore import Qt, QThread, Signal
from PySide6.QtGui import QColor, QFont, QIcon, QBrush
from PySide6.QtWidgets import (
    QApplication, QComboBox, QFileDialog, QFrame, QGridLayout,
    QHBoxLayout, QLabel, QMainWindow, QMessageBox, QPushButton,
    QSizePolicy, QSplitter, QStatusBar, QTableWidget, QTableWidgetItem,
    QVBoxLayout, QWidget,
)

from controller.data_loader import DataLoader
from ui.chart_widget import ChartWidget, CHART_FUNCTIONS

CSV_PATH = r"C:\Users\rival\belajar-pyside6\supermarket_dashboard\database\SuperMarket_Analysis.csv"

class KpiCard(QFrame):
    def __init__(self, label: str, accent: str = "#3A82C4", parent=None):
        super().__init__(parent)
        self.setObjectName("kpiCard")
        self.setMinimumHeight(80)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(14, 10, 14, 10)
        layout.setSpacing(2)

        self._accent = accent
        self.value_lbl = QLabel("—")
        self.value_lbl.setObjectName("kpiValue")
        self.value_lbl.setStyleSheet(f"color: {accent};")

        self.label_lbl = QLabel(label.upper())
        self.label_lbl.setObjectName("kpiLabel")

        layout.addWidget(self.value_lbl)
        layout.addWidget(self.label_lbl)

    def set_value(self, text: str):
        self.value_lbl.setText(text)


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()
        self.setWindowTitle("🛒  Supermarket Sales Dashboard")
        self.resize(1280, 780)
        self.setMinimumSize(900, 600)

        self.loader = DataLoader(CSV_PATH)
        self._build_ui()
        self._refresh_all()

    def _build_ui(self):
        central = QWidget()
        central.setObjectName("centralWidget")
        self.setCentralWidget(central)

        root_layout = QHBoxLayout(central)
        root_layout.setContentsMargins(0, 0, 0, 0)
        root_layout.setSpacing(0)

        # Sidebar
        sidebar = QWidget()
        sidebar.setObjectName("sidebar")
        sidebar.setFixedWidth(210)
        side_layout = QVBoxLayout(sidebar)
        side_layout.setContentsMargins(0, 0, 0, 0)
        side_layout.setSpacing(0)

        title = QLabel("📊 SuperMarket\nDashboard")
        title.setObjectName("appTitle")
        sub = QLabel("Supermarket Sales Dataset\nKaggle · faresashraf1001")
        sub.setObjectName("appSubtitle")

        lbl_branch = QLabel("FILTER CABANG")
        lbl_branch.setObjectName("sideLabel")
        self.combo_branch = QComboBox()
        self.combo_branch.addItems(self.loader.get_branches())
        self.combo_branch.currentTextChanged.connect(self._refresh_all)

        lbl_pay = QLabel("FILTER PEMBAYARAN")
        lbl_pay.setObjectName("sideLabel")
        self.combo_payment = QComboBox()
        self.combo_payment.addItems(self.loader.get_payments())
        self.combo_payment.currentTextChanged.connect(self._refresh_all)

        lbl_chart = QLabel("TIPE CHART")
        lbl_chart.setObjectName("sideLabel")
        self.combo_chart = QComboBox()
        self.combo_chart.addItems(list(CHART_FUNCTIONS.keys()))
        self.combo_chart.currentTextChanged.connect(self._update_chart)

        self.btn_refresh = QPushButton("🔄  Refresh Data")
        self.btn_refresh.setObjectName("btnRefresh")
        self.btn_refresh.clicked.connect(self._on_refresh_clicked)

        self.btn_export = QPushButton("💾  Export Chart (PNG)")
        self.btn_export.setObjectName("btnExport")
        self.btn_export.clicked.connect(self._on_export_clicked)

        side_layout.addWidget(title)
        side_layout.addWidget(sub)
        side_layout.addWidget(lbl_branch)
        side_layout.addWidget(self.combo_branch)
        side_layout.addWidget(lbl_pay)
        side_layout.addWidget(self.combo_payment)
        side_layout.addWidget(lbl_chart)
        side_layout.addWidget(self.combo_chart)
        side_layout.addSpacing(10)
        side_layout.addWidget(self.btn_refresh)
        side_layout.addWidget(self.btn_export)
        side_layout.addStretch()

        content = QWidget()
        content_layout = QVBoxLayout(content)
        content_layout.setContentsMargins(16, 16, 16, 10)
        content_layout.setSpacing(12)

        kpi_row = QHBoxLayout()
        kpi_row.setSpacing(12)
        self.kpi_total_sales = KpiCard("Total Penjualan", "#3A82C4")
        self.kpi_transactions = KpiCard("Jumlah Transaksi", "#27A06B")
        self.kpi_avg_rating = KpiCard("Rata-rata Rating", "#E8943A")
        self.kpi_gross_income = KpiCard("Gross Income", "#7B5EA7")
        for card in [self.kpi_total_sales, self.kpi_transactions,
                     self.kpi_avg_rating, self.kpi_gross_income]:
            kpi_row.addWidget(card)

        splitter = QSplitter(Qt.Orientation.Vertical)

        chart_frame = QFrame()
        chart_frame.setObjectName("chartPanel")
        chart_fl = QVBoxLayout(chart_frame)
        chart_fl.setContentsMargins(8, 8, 8, 8)
        self.chart_widget = ChartWidget(chart_frame)
        chart_fl.addWidget(self.chart_widget)

        table_frame = QFrame()
        table_frame.setObjectName("chartPanel")
        table_fl = QVBoxLayout(table_frame)
        table_fl.setContentsMargins(8, 6, 8, 8)

        tbl_header = QLabel("📋  Data Mentah")
        tbl_header.setStyleSheet(
            "font-size:12px; font-weight:bold; color:#1B2A4A; padding-bottom:4px;")
        table_fl.addWidget(tbl_header)

        self.table = QTableWidget()
        self.table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.table.setAlternatingRowColors(True)
        self.table.setStyleSheet(
            "QTableWidget { alternate-background-color: #F5F8FD; }")
        self.table.horizontalHeader().setStretchLastSection(True)
        table_fl.addWidget(self.table)

        splitter.addWidget(chart_frame)
        splitter.addWidget(table_frame)
        splitter.setStretchFactor(0, 3)
        splitter.setStretchFactor(1, 2)

        content_layout.addLayout(kpi_row)
        content_layout.addWidget(splitter, 1)

        root_layout.addWidget(sidebar)
        root_layout.addWidget(content, 1)

        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)
        self.status_bar.showMessage("Siap.")

    def _get_filtered_df(self) -> pd.DataFrame:
        branch = self.combo_branch.currentText()
        payment = self.combo_payment.currentText()
        return self.loader.get_filtered(branch, payment)

    def _refresh_all(self):
        df = self._get_filtered_df()
        self._update_kpi(df)
        self._update_table(df)
        self._update_chart()
        rows = len(df)
        self.status_bar.showMessage(
            f"Menampilkan {rows:,} baris  |  "
            f"Branch: {self.combo_branch.currentText()}  |  "
            f"Pembayaran: {self.combo_payment.currentText()}  |  "
            f"Diperbarui: {datetime.now().strftime('%H:%M:%S')}"
        )

    def _update_kpi(self, df: pd.DataFrame):
        if df.empty:
            for card in [self.kpi_total_sales, self.kpi_transactions,
                         self.kpi_avg_rating, self.kpi_gross_income]:
                card.set_value("—")
            return
        self.kpi_total_sales.set_value(f"${df['Sales'].sum():,.2f}")
        self.kpi_transactions.set_value(f"{len(df):,}")
        self.kpi_avg_rating.set_value(f"{df['Rating'].mean():.2f}")
        self.kpi_gross_income.set_value(f"${df['gross income'].sum():,.2f}")

    def _update_table(self, df: pd.DataFrame):
        display_cols = ["Invoice ID", "Branch", "City", "Customer type",
                        "Gender", "Product line", "Unit price", "Quantity",
                        "Sales", "Date", "Payment", "Rating"]
        cols = [c for c in display_cols if c in df.columns]
        sub = df[cols].head(500) 

        self.table.setRowCount(len(sub))
        self.table.setColumnCount(len(cols))
        self.table.setHorizontalHeaderLabels(cols)

        for row_idx, row in sub.iterrows():
            for col_idx, col in enumerate(cols):
                val = row[col]
                if col == "Date" and hasattr(val, "strftime"):
                    text = val.strftime("%Y-%m-%d")
                elif isinstance(val, float):
                    text = f"{val:.2f}"
                else:
                    text = str(val)
                item = QTableWidgetItem(text)
                item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.table.setItem(row_idx, col_idx, item)

        self.table.resizeColumnsToContents()

    def _update_chart(self):
        df = self._get_filtered_df()
        chart_name = self.combo_chart.currentText()
        self.chart_widget.render(chart_name, df)

    def _on_refresh_clicked(self):
        self.loader.refresh()
        self._refresh_all()
        self.status_bar.showMessage("✅  Data berhasil di-refresh.", 4000)

    def _on_export_clicked(self):
        default_name = f"chart_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        filepath, _ = QFileDialog.getSaveFileName(
            self, "Simpan Chart sebagai PNG", default_name,
            "PNG Image (*.png)"
        )
        if filepath:
            try:
                self.chart_widget.save_to_png(filepath)
                QMessageBox.information(self, "Berhasil",
                                        f"Chart berhasil disimpan:\n{filepath}")
            except Exception as e:
                QMessageBox.critical(self, "Gagal", f"Gagal menyimpan chart:\n{e}")


