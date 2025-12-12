import random

import requests

def main():
    destination = input("Enter your destination: ")
    season = input("Enter the season (summer, winter, spring, autumn): ")
    country_info = get_country_info(destination)

    print("\nTravel Information:")
    for key, value in country_info.items():
        print(f"{key}: {value}")


    packing_list = generate_packing_list(destination, season)
    optimized_list = optimize_list(packing_list)
    save_packing_list(destination, optimized_list, country_info)
    categories = categorize_items(optimized_list)

    print("\nYour categorized packing list:")
    for category, items in categories.items():
        print(f"{category}:")
        for item in items:
            print(f"  - {item}")


def get_country_info(country: str) -> dict:
    """Fetch country info using REST Countries API."""
    url = f"https://restcountries.com/v3.1/name/{country}"
    response = requests.get(url)
    if response.status_code != 200:
        return {"Error": "Could not fetch country info"}

    data = response.json()[-1]

    currency_info = "N/A"
    if "currencies" in data:
        # Get the first currency code
        code = list(data["currencies"].keys())[0]
        details = data["currencies"][code]
        currency_info = f"{details.get('name', 'Unknown')} ({code})"

    languages = "N/A"
    if "languages" in data:
        languages = ", ".join(data["languages"].values())

    info = {
        "Official Name": f"{data.get('name', {}).get('official', 'N/A')}",
        "Region": data.get("region", "N/A"),
        "Subregion": data.get("subregion", "N/A"),
        "Currency": currency_info,
        "Language": languages,
        "Timezones": ", ".join(data.get("timezones", [])),
    }
    return info



def get_weather_profile(season: str) -> str:
    """Return a simple weather profile based on season."""
    profiles = {
        "summer": "hot",
        "winter": "cold",
        "spring": "mild",
        "autumn": "cool"
    }
    return profiles.get(season.lower(), "unknown")


def generate_packing_list(destination: str, season: str) -> list:
    """Generate a packing list based on destination and season."""
    base_items = ["passport", "toothbrush", "phone charger"]
    weather = get_weather_profile(season)

    if weather == "hot":
        base_items += ["sunglasses", "shorts", "t-shirts"]
    elif weather == "cold":
        base_items += ["coat", "gloves", "scarf"]
    elif weather == "mild":
        base_items += ["light jacket", "jeans", "sneakers"]
    elif weather == "cool":
        base_items += ["sweater", "boots", "umbrella"]
    # Add a random fun item
    fun_items = ["travel journal", "camera", "snacks"]
    base_items.append(random.choice(fun_items))

    return base_items


def optimize_list(packing_list: list) -> list:
    """Remove duplicates and ensure essentials are included."""
    essentials = {"passport", "phone charger"}
    optimized = list(set(packing_list))  # remove duplicates
    for item in essentials:
        if item not in optimized:
            optimized.append(item)
    return optimized

def save_packing_list(destination: str, packing_list: list, country_info: dict = None) -> None:
    filename = f"{destination}_packing_list.txt"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(f"Packing list for {destination}\n")
        f.write("="*40 + "\n\n")

        if country_info:
            f.write("Travel Information:\n")
            for key, value in country_info.items():
                f.write(f"{key}: {value}\n")
            f.write("\n")

        f.write("Optimized Packing List:\n")
        for item in packing_list:
            f.write(f"- {item}\n")


def categorize_items(packing_list: list) -> dict:
    """Organize items into categories."""
    categories = {
        "Clothing": [],
        "Electronics": [],
        "Documents": [],
        "Miscellaneous": []
    }

    clothing_keywords = ["coat", "gloves", "scarf", "shorts", "t-shirts", "sweater", "boots", "umbrella", "jeans", "jacket"]
    electronics_keywords = ["phone charger", "camera"]
    documents_keywords = ["passport"]
    
    for item in packing_list:
        if item in clothing_keywords:
            categories["Clothing"].append(item)
        elif item in electronics_keywords:
            categories["Electronics"].append(item)
        elif item in documents_keywords:
            categories["Documents"].append(item)
        else:
            categories["Miscellaneous"].append(item)
    
    return categories


if __name__ == "__main__":
    main()