from src.normalize import parse_moisture, moisture_deduction_pct, parse_deduction, market_for_purchase

def test_high_moisture_assumption():
    value, flag, status = parse_moisture("High")
    assert value == 12.0 and flag is True and status == "HIGH_ASSUMED_12"

def test_full_percentage_point_rule():
    assert moisture_deduction_pct(8) == 0
    assert moisture_deduction_pct(10) == 2
    assert moisture_deduction_pct(9.5) == 1

def test_one_percent_is_gross_weight():
    kg, kind = parse_deduction("1%", 1000)
    assert kg == 10 and kind == "PERCENT_OF_GROSS_WEIGHT"

def test_market_mapping():
    assert market_for_purchase("Gondal yard") == "Gondal"
    assert market_for_purchase("Factory gate") == "Rajkot"
