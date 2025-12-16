from project import CPINetworkAnalyzer
import pytest
import numpy as np

def test_clean_city_name():
    """Test city name normalization and cleanup"""
    analyzer = CPINetworkAnalyzer()

    # Test standard mapping
    assert analyzer.clean_city_name("Islam-abad") == "Islamabad"
    assert analyzer.clean_city_name("Rawal-pindi") == "Rawalpindi"

    # Test whitespace and case handling
    assert analyzer.clean_city_name("  lahore  ") == "Lahore"
    assert analyzer.clean_city_name("kARACHI") == "Karachi"

    # Test unknown city (should title case it)
    assert analyzer.clean_city_name("My City") == "My City"

    # Test nan/empty
    assert analyzer.clean_city_name(None) == "Unknown"

def test_map_product_to_category():
    """Test product category mapping logic"""
    analyzer = CPINetworkAnalyzer()

    # Test exact matches
    assert analyzer.map_product_to_category("wheat") == "Food Staples & Grains"
    assert analyzer.map_product_to_category("petrol") == "Utilities & Transport"

    # Test fuzzy matching/tokens
    assert analyzer.map_product_to_category("Super Petrol Premium") == "Utilities & Transport"
    assert analyzer.map_product_to_category("Fresh Bananas") == "Fruits & Vegetables"

    # Test unknown
    assert analyzer.map_product_to_category("Random Unknown Item") == "Uncategorized"

def test_normalize_prices():
    """Test Min-Max normalization logic"""
    analyzer = CPINetworkAnalyzer()

    # Test simple range
    prices = [10, 20, 30]
    normalized = analyzer.normalize_prices(prices)

    # (Value - Min) / (Max - Min)
    # (10-10)/20 = 0.0
    # (20-10)/20 = 0.5
    # (30-10)/20 = 1.0

    assert normalized[0] == 0.0
    assert normalized[1] == 0.5
    assert normalized[2] == 1.0

    # Test flat prices (all same)
    flat_prices = [50, 50, 50]
    normalized_flat = analyzer.normalize_prices(flat_prices)
    assert np.all(normalized_flat == 1.0)
