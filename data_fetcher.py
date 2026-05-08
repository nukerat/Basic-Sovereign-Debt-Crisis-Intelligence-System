import requests
import pandas as pd

class DataFetcher:
    def __init__(self):
        self.world_bank_base = "https://api.worldbank.org/v2"

    def fetch_gdp(self, countries, start=2000, end=2024):
        """
        GDP (current US$)
        Indicator: NY.GDP.MKTP.CD
        """
        all_data = []

        for country in countries:
            url = f"{self.world_bank_base}/country/{country}/indicator/NY.GDP.MKTP.CD"
            params = {
                "format": "json",
                "date": f"{start}:{end}",
                "per_page": 1000
            }

            try:
                response = requests.get(url, params=params, timeout=10)

                # ✅ Step 1: check HTTP status
                if response.status_code != 200:
                    print(f"[ERROR] GDP {country}: HTTP {response.status_code}")
                    continue

                # ✅ Step 2: check empty response
                if not response.text.strip():
                    print(f"[WARNING] GDP {country}: empty response")
                    continue

                # ✅ Step 3: safe JSON parsing
                try:
                    data = response.json()
                except Exception:
                    print(f"[ERROR] GDP {country}: invalid JSON")
                    continue

                # ✅ Step 4: validate structure
                if not isinstance(data, list) or len(data) < 2:
                    print(f"[WARNING] GDP {country}: unexpected structure")
                    continue

                records = data[1]

                for entry in records:
                    all_data.append({
                        "country": country,
                        "year": entry.get("date"),
                        "gdp": entry.get("value")
                    })

            except requests.exceptions.RequestException as e:
                print(f"[ERROR] GDP {country}: request failed -> {e}")
                continue

        return pd.DataFrame(all_data)

    def fetch_debt(self, countries):
        """
        External debt stocks (% of GNI)
        Indicator: DT.DOD.DECT.GN.ZS
        """
        all_data = []

        for country in countries:
            url = f"{self.world_bank_base}/country/{country}/indicator/DT.DOD.DECT.GN.ZS"
            params = {"format": "json", "per_page": 1000}

            try:
                response = requests.get(url, params=params, timeout=10)

                # ✅ Check HTTP status
                if response.status_code != 200:
                    print(f"[ERROR] {country}: HTTP {response.status_code}")
                    continue

                # ✅ Check if response is empty
                if not response.text.strip():
                    print(f"[WARNING] {country}: Empty response")
                    continue

                # ✅ Safe JSON parsing
                try:
                    data = response.json()
                except Exception:
                    print(f"[ERROR] {country}: Invalid JSON response")
                    continue

                # ✅ Check structure
                if not isinstance(data, list) or len(data) < 2:
                    print(f"[WARNING] {country}: No usable data")
                    continue

                for entry in data[1]:
                    all_data.append({
                        "country": country,
                        "year": entry.get("date"),
                        "debt_pct_gni": entry.get("value")
                    })

            except requests.exceptions.RequestException as e:
                print(f"[ERROR] {country}: Request failed -> {e}")
                continue

        return pd.DataFrame(all_data)
