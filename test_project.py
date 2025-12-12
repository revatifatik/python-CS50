from project import get_weather_profile, generate_packing_list, optimize_list, categorize_items, save_packing_list, get_country_info

def test_get_country_info():
    info = get_country_info("France")
    assert "Official Name" in info
    assert "Currency" in info
    assert "Language" in info


def test_get_weather_profile():
    assert get_weather_profile("summer") == "hot"
    assert get_weather_profile("winter") == "cold"
    assert get_weather_profile("unknown") == "unknown"

def test_generate_packing_list():
    items = generate_packing_list("Paris", "summer")
    assert "passport" in items
    assert any(x in items for x in ["sunglasses", "shorts", "t-shirts"])

def test_optimize_list():
    items = ["passport", "passport", "coat"]
    optimized = optimize_list(items)
    assert optimized.count("passport") == 1
    assert "phone charger" in optimized

def test_categorize_items():
    items = ["passport", "coat", "phone charger", "snacks"]
    categories = categorize_items(items)
    assert "passport" in categories["Documents"]
    assert "coat" in categories["Clothing"]
    assert "phone charger" in categories["Electronics"]
    assert "snacks" in categories["Miscellaneous"]

def test_save_packing_list(tmp_path):
    items = ["passport", "coat"]
    destination = "Berlin"
    save_packing_list(destination, items)
    filename = f"{destination}_packing_list.txt"
    with open(filename) as f:
        content = f.read()
    assert "passport" in content
    assert "coat" in content
