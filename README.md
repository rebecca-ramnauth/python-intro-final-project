
# Country Explorer

Country Explorer is a Python-based command-line application that allows users to look up country information using the REST Countries API. Users can search by country name or filter results by region.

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

When launched, the application presents users with an interactive menu where they can choose from three options:

1. Search for a country by name.
2. Filter countries by region.
3. Quit the program.

## CLI Interactions

- Search for a country: Enter a country name or part of a name to view its capital, region, and population.
- Filter by region: Enter a region name to view information about all countries in that region.
- Quit: Select option 3 to exit the application.

If an invalid menu choice is entered, the program displays an error message and prompts the user to try again.