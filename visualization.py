import matplotlib.pyplot as plt

class Visualizer:

    @staticmethod
    def plot_loss_comparison(df):
        plt.figure()

        x = range(len(df))
        plt.bar(x, df["private_loss_pct"])
        plt.bar(x, df["mdb_loss_pct"], bottom=0)

        plt.xticks(x, df["country"], rotation=45)
        plt.title("Private vs MDB Losses")

        plt.tight_layout()
        plt.show()

    @staticmethod
    def plot_duration(df):
        plt.figure()

        plt.bar(df["country"], df["duration_days"])
        plt.xticks(rotation=45)
        plt.title("Debt Crisis Duration (Days)")

        plt.tight_layout()
        plt.show()

    @staticmethod
    def plot_gdp_trend(df, country_code):
        subset = df[df["country"] == country_code].dropna()

        plt.figure()
        plt.plot(subset["year"], subset["gdp"])
        plt.xticks(rotation=45)
        plt.title(f"GDP Trend - {country_code}")

        plt.tight_layout()
        plt.show()
