import unittest
import pandas as pd

from src.standardize_units import standardize_units
from src.privacy_checks import protect_farmer_data


class TestStandardization(unittest.TestCase):

    def setUp(self):
        self.data = pd.DataFrame({
            "QTY": [10, 5, 250, 15],
            "UNIT": ["Man", "Qtl", "Kg", "Man"],
            "PARTY_CODE": ["A101", "A102", "A103", "A101"],
            "PARTY_NAME": ["Test A", "Test B", "Test C", "Test A"],
            "MOBILE": ["TEST1", "TEST2", "TEST3", "TEST1"]
        })

        self.mapping = {
            "A101": "F001",
            "A102": "F002",
            "A103": "F003"
        }

    def test_unit_conversion(self):
        result = standardize_units(self.data)
        self.assertEqual(
            result["quantity_kg"].tolist(),
            [200, 500, 250, 300]
        )

    def test_invalid_unit(self):
        data = pd.DataFrame({
            "QTY": [10],
            "UNIT": ["Unknown"]
        })

        result = standardize_units(data)
        self.assertFalse(result["unit_valid"].iloc[0])

    def test_negative_quantity(self):
        data = pd.DataFrame({
            "QTY": [-10],
            "UNIT": ["Kg"]
        })

        result = standardize_units(data)
        self.assertFalse(result["unit_valid"].iloc[0])

    def test_privacy(self):
        converted = standardize_units(self.data)
        result = protect_farmer_data(converted, self.mapping)

        self.assertNotIn("PARTY_NAME", result.columns)
        self.assertNotIn("MOBILE", result.columns)
        self.assertNotIn("PARTY_CODE", result.columns)

    def test_consistent_farmer_codes(self):
        converted = standardize_units(self.data)
        result = protect_farmer_data(converted, self.mapping)

        self.assertEqual(
            result["farmer_code"].tolist(),
            ["F001", "F002", "F003", "F001"]
        )

    def test_missing_farmer_code(self):
        converted = standardize_units(self.data)
        result = protect_farmer_data(converted, {})

        self.assertFalse(result["privacy_valid"].any())

    def test_row_count(self):
        converted = standardize_units(self.data)
        result = protect_farmer_data(converted, self.mapping)

        self.assertEqual(len(result), len(self.data))


if __name__ == "__main__":
    unittest.main()