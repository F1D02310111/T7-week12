"""
Nama: Fairuza Luthfiana
NIM: F1D02310111
"""

import pandas as pd
import os


class DataLoader:
    def __init__(self, filepath: str):
        self.filepath = filepath
        self.df_raw: pd.DataFrame = pd.DataFrame()
        self.load()

    def load(self):
        if not os.path.exists(self.filepath):
            raise FileNotFoundError(f"File tidak ditemukan: {self.filepath}")
        self.df_raw = pd.read_csv(self.filepath)
        self.df_raw["Date"] = pd.to_datetime(self.df_raw["Date"], format="%m/%d/%Y", errors="coerce")
        self.df_raw = self.df_raw.sort_values("Date").reset_index(drop=True)

    def refresh(self):
        self.load()

    def get_filtered(self, branch: str = "All", payment: str = "All") -> pd.DataFrame:
        df = self.df_raw.copy()
        if branch != "All":
            df = df[df["Branch"] == branch]
        if payment != "All":
            df = df[df["Payment"] == payment]
        return df.reset_index(drop=True)

    def get_branches(self) -> list:
        return ["All"] + sorted(self.df_raw["Branch"].dropna().unique().tolist())

    def get_payments(self) -> list:
        return ["All"] + sorted(self.df_raw["Payment"].dropna().unique().tolist())

    def get_product_lines(self) -> list:
        return sorted(self.df_raw["Product line"].dropna().unique().tolist())
