# Travel Packing Assistant
#### Video Demo: <URL HERE>
#### Description:

## Overview
Traveling can be exciting, but packing is often stressful. The **Travel Packing Assistant** is a Python program that helps users generate a personalized packing list based on their destination and the season in which they are traveling. By combining essential items with weather‑appropriate clothing, real‑time country information, and a touch of fun, the program ensures that users are well prepared for their trip without overpacking.

This project was created as the final assignment for CS50P. It demonstrates the ability to design, implement, and test a Python application that goes beyond the scope of the course’s problem sets. The program is interactive, testable with `pytest`, and expandable with external libraries if desired.

---

## Files in the Project

### `project.py`
This is the main program file. It contains:
- **`main()`**: The entry point of the program. It prompts the user for their destination and season, fetches country info, generates a packing list, optimizes it, categorizes it, saves it to a file, and prints the results.
- **`get_country_info(country)`**: Fetches country information using the REST Countries API. Returns details such as official name, region, currency, language, and timezones.
- **`get_weather_profile(season)`**: Maps a season to a simple weather profile (hot, cold, mild, cool).
- **`generate_packing_list(destination, season)`**: Builds a packing list that includes essentials, weather‑specific clothing, and a randomly selected “fun item” such as a camera or travel journal.
- **`optimize_list(packing_list)`**: Cleans up the list by removing duplicates and ensuring that critical items like a passport and phone charger are always included.
- **`save_packing_list(destination, packing_list)`**: Saves the packing list to a text file named after the destination.
- **`categorize_items(packing_list)`**: Organizes items into categories (Clothing, Electronics, Documents, Miscellaneous) for better readability.

### `test_project.py`
This file contains unit tests for the custom functions:
- **`test_get_country_info()`**: Verifies that country information is returned with expected keys.
- **`test_generate_packing_list()`**: Ensures that essential items are always included and that seasonal clothing is correctly added.
- **`test_optimize_list()`**: Confirms that duplicates are removed and essentials are enforced.
- **`test_categorize_items()`**: Checks that items are correctly placed into categories.
- **`test_save_packing_list()`**: Validates that packing lists are properly written to files.

### `requirements.txt`
This file lists external dependencies:

## Design Choices
The project was designed to be simple yet extensible:
- **Country Info API Integration**: Instead of relying only on static data, the program now fetches live country information from the REST Countries API. This makes recommendations more informative and realistic.
- **Weather Profiles**: A simplified mapping of seasons to weather conditions ensures seasonal clothing suggestions.
- **File Saving**: Packing lists are saved to text files named after the destination, allowing users to keep records and reuse them later.
- **Categorization**: Items are grouped into categories (Clothing, Electronics, Documents, Miscellaneous) to make the list easier to read and more practical.
- **Random Fun Item**: To make the packing list feel less mechanical, a random item is added from a small set. This introduces variety and personalization.
- **Optimization Step**: Removing duplicates and enforcing essentials ensures that the packing list is practical and reliable.

## Usage
To run the program:
1. Execute `python project.py`.
2. Enter your destination and season when prompted.
3. Receive a customized packing list printed to the console.
4. The list will also be saved to a file named `<destination>_packing_list.txt`.

To run tests:
1. Install `pytest` if not already installed.
2. Execute `pytest test_project.py`.

## Sample Usage

### Example 1: Summer Trip to France

$ python project.py Enter your destination: France Enter the season (summer, winter, spring, autumn): summer
Travel Information: Official Name: French Republic Region: Europe Currency: EUR Language: French Timezones: UTC+01:00
Your categorized packing list: Clothing:
- sunglasses
- shorts
- t-shirts Electronics:
- phone charger Documents:
- passport Miscellaneous:
- toothbrush
- camera


Packing list saved to `France_packing_list.txt`.