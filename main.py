from data_fetcher import DataFetcher
from debt_system import SovereignDebtSystem
from data import load_crisis_data
from visualization import Visualizer

def main():
    crisis_df = load_crisis_data()

    fetcher = DataFetcher()

    countries = ["ARG", "GRC", "ZMB"]

    print("Fetching GDP data...")
    gdp_df = fetcher.fetch_gdp(countries)

    print("Fetching Debt data...")
    debt_df = fetcher.fetch_debt(countries)

    macro_df = gdp_df.merge(debt_df, on=["country", "year"], how="left")

    system = SovereignDebtSystem(crisis_df, macro_df)
    system.add_advanced_metrics()

    summary = system.summary()

    print("\n=== ADVANCED SYSTEM SUMMARY ===\n")

    print("NOTE:")
    print(summary["note"])
    print(f"\nSample size: {summary['sample_size']} crises\n")

    for k, v in summary.items():
        if k not in ["note", "sample_size"]:
            print(f"{k}: {round(v, 4)}")
            
    print("\n=== PROFILE ===")
    print(system.get_country_profile("Argentina 2001"))

    print("\nGenerating visuals...")

    Visualizer.plot_loss_comparison(crisis_df)
    Visualizer.plot_duration(system.crisis_df)
    Visualizer.plot_gdp_trend(gdp_df, "ARG")


if __name__ == "__main__":
    main()
