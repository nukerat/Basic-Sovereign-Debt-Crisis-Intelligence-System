import pandas as pd

class SovereignDebtSystem:
    def __init__(self, crisis_df, macro_df=None):
        self.crisis_df = crisis_df.copy()
        self.macro_df = macro_df
        self._process()

    def _process(self):
        date_cols = ["default_date", "resolution_date"]
        for col in date_cols:
            self.crisis_df[col] = pd.to_datetime(self.crisis_df[col])

        self.crisis_df["duration_days"] = (
            self.crisis_df["resolution_date"] -
            self.crisis_df["default_date"]
        ).dt.days

        self.crisis_df["pcs_held"] = self.crisis_df["mdb_loss_pct"] == 0

    def merge_macro_data(self):
        if self.macro_df is None:
            return None

        merged = pd.merge(
            self.crisis_df,
            self.macro_df,
            left_on="country_code",
            right_on="country",
            how="left"
        )

        return merged

    def get_country_profile(self, country):
        row = self.crisis_df[self.crisis_df["country"] == country]

        if row.empty:
            return None

        row = row.iloc[0]

        return {
            "duration_days": int(row["duration_days"]),
            "private_loss": row["private_loss_pct"],
            "mdb_loss": row["mdb_loss_pct"],
            "pcs_held": bool(row["pcs_held"])
        }
    def add_advanced_metrics(self):
        df = self.crisis_df

        # 1. Stress Index (severity score)
        df["stress_index"] = (
            df["duration_days"] / df["duration_days"].max()
        ) * 0.5 + (
            df["private_loss_pct"] / 100
        ) * 0.5

        # 2. Creditor imbalance (who absorbs losses)
        df["creditor_imbalance"] = (
            df["private_loss_pct"] - df["mdb_loss_pct"]
        )

        # 3. Recovery efficiency (pain per unit time)
        df["recovery_efficiency"] = (
            df["private_loss_pct"] / df["duration_days"]
        )

        # 4. MDB insulation (PCS strength proxy)
        df["mdb_insulation"] = (
            df["private_loss_pct"] - df["mdb_loss_pct"]
        ) / (df["private_loss_pct"] + 1)

        # 5. PCS consistency score
        df["pcs_strength"] = 1 - df["mdb_loss_pct"].astype(bool).astype(int)

        self.crisis_df = df

    def summary(self):
        df = self.crisis_df

        return {
            "note": "All metrics are computed as averages across the internal crisis dataset (Argentina 2001, Greece 2012, Zambia 2020, etc.). This is a simplified simulation dataset, not global empirical data.",

            "sample_size": len(df),

            "avg_crisis_duration_days": df["duration_days"].mean(),

            "pcs_respected_ratio": df["pcs_held"].mean(),

            "avg_stress_index": df["stress_index"].mean(),

            "avg_creditor_imbalance": df["creditor_imbalance"].mean(),

            "avg_recovery_efficiency": df["recovery_efficiency"].mean(),

            "avg_mdb_insulation": df["mdb_insulation"].mean()
        }
