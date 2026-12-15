
## Country Explorer

Country Explorer is a Python-based command-line application that allows users to look up country information using the REST Countries API. Users can search by country name, filter results by region and export cleaned country data to a CSV file.

## API

Country information is retrieved from the [REST Countries API](https://restcountries.com/) using an API key. The data includes country names, capitals, regions, and population figures.

## Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/rebecca-ramnauth/python-intro-final-project.git
   cd python-intro-final-project
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate      # macOS/Linux
   # .venv\Scripts\activate       # Windows
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Set your API key as an environment variable:

   macOS/Linux:
   ```bash
   export RESTCOUNTRIES_API_KEY="your-api-key"
   ```

## Usage

Run the program from your terminal:

```bash
python main.py
```

When launched, the application presents users with an interactive menu where they can choose from four options:

1. Search for a country.
2. Filter countries by region.
3. Export cleaned country data to a CSV.
4. Quit the program.

## CLI Interactions

- Search for a country: Enter a country name or part of a name to view its capital, region, and population.
- Filter by region: Enter a region name to view information about all countries in that region.
- Export data to CSV: Export the cleaned country records to countries.csv.
- Quit: Select option 4 to exit the application.

If an invalid menu choice is entered, the program displays an error message and prompts the user to try again.

## Data Cleaning Decisions

The exported CSV includes country names, capitals, regions and population. Records without a valid country name are skipped to avoid including entries that cannot be properly identified. Missing capitals and regions are labeled "Unknown" rather than removing the entire record. Population values are converted to integers,  with missing or invalid values set to 0, so the exported data has a consistent structure. 

## Project Demo

This video demonstrates the Country Explorer application, including country searches, data cleaning, and CSV export functionality.
[Watch the Country Explorer Demo](https://youtu.be/FFPUP4i29VU)
