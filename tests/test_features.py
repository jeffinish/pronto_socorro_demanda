import sys
import unittest
from pathlib import Path

import pandas as pd

sys.path.append(str(Path(__file__).resolve().parents[1] / "src"))

from features.feature_engineering import (
    add_time_features,
    create_lag_features,
    create_rolling_features,
)


def _hourly_demand(values):
    index = pd.date_range("2023-01-01", periods=len(values), freq="h")
    return pd.DataFrame({"demand": values}, index=index)


class TestFeatureEngineering(unittest.TestCase):
    def test_create_lag_features_uses_past_demand(self):
        df = create_lag_features(_hourly_demand([10.0, 20.0, 30.0, 40.0]), lags=[1, 2])

        self.assertTrue(pd.isna(df["demand_lag_1"].iloc[0]))
        self.assertEqual(df["demand_lag_1"].iloc[1], 10.0)
        self.assertEqual(df["demand_lag_2"].iloc[2], 10.0)
        self.assertEqual(df["demand_lag_1"].iloc[3], 30.0)

    def test_create_rolling_features_includes_current_hour(self):
        df = create_rolling_features(_hourly_demand([10.0, 20.0, 30.0, 40.0]), windows=[3])

        self.assertTrue(pd.isna(df["demand_roll_mean_3"].iloc[1]))
        self.assertEqual(df["demand_roll_mean_3"].iloc[2], 20.0)
        self.assertEqual(df["demand_roll_mean_3"].iloc[3], 30.0)
        self.assertAlmostEqual(df["demand_roll_std_3"].iloc[2], pd.Series([10.0, 20.0, 30.0]).std())

    def test_add_time_features_from_datetime_index(self):
        df = _hourly_demand([10.0] * 48)
        df = add_time_features(df)

        self.assertEqual(df["hour"].iloc[0], 0)
        self.assertEqual(df["hour"].iloc[5], 5)
        self.assertEqual(df["dayofweek"].iloc[0], 6)  # 2023-01-01 foi domingo
        self.assertEqual(df["month"].iloc[0], 1)
        self.assertEqual(df["is_weekend"].iloc[0], 1)
        self.assertEqual(df["is_weekend"].iloc[24], 0)  # 2023-01-02 foi segunda


if __name__ == "__main__":
    unittest.main()
