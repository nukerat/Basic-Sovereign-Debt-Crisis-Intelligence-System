import pandas as pd

def load_crisis_data():
    return pd.DataFrame([
        {
            "country": "Argentina 2001",
            "country_code": "ARG",
            "default_date": "2001-12-01",
            "resolution_date": "2005-03-01",
            "private_loss_pct": 70,
            "mdb_loss_pct": 0
        },
        {
            "country": "Greece 2012",
            "country_code": "GRC",
            "default_date": "2010-05-01",
            "resolution_date": "2012-03-01",
            "private_loss_pct": 53,
            "mdb_loss_pct": 0
        },
        {
            "country": "Zambia 2020",
            "country_code": "ZMB",
            "default_date": "2020-11-01",
            "resolution_date": "2023-06-01",
            "private_loss_pct": 40,
            "mdb_loss_pct": 0
        }
    ])
