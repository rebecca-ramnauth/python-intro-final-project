# Import libraries
import os
import requests

# Store the API URL
API_URL = "https://api.restcountries.com/countries/v5?response_fields=names.common,capitals,region,population&limit=100"
def fetch_data():
    """Fetch data from the API. Returns the raw JSON response, or an empty list on failure."""

    # Retrieve the API key from the environment variable
    api_key = os.environ.get("RESTCOUNTRIES_API_KEY")

    # Check whether the API key is available
    if not api_key:
        print("Unable to access the API. Please check that your API key is set.")
        return []

    # Prepare the authorization header using the API key
    headers = {"Authorization": f"Bearer {api_key}"}

    # Set the starting position for pagination
    offset = 0

    # Create an empty list to store all retrieved countries
    all_country_data = []

    # Try to retrieve country data from the API
    try:
        while True:
            page_url = f"{API_URL}&offset={offset}"
            response = requests.get(page_url, headers=headers)
            response.raise_for_status()
            data = response.json()

            page_countries = data["data"]["objects"]
            all_country_data.extend(page_countries)

            if not data["data"]["meta"]["more"]:
                break

            offset += 100

    except requests.exceptions.RequestException as error:
        print("An error occurred:", error)
        return []

    return all_country_data

def process_data(data):
    """Extract and transform the fields you need. Returns a list of dictionaries."""
    pass


def display_results(results):
    """Print results to the terminal in a readable format."""
    pass


def main():
    data = fetch_data()
    if not data:
        return

    records = process_data(data)
    display_results(records)


if __name__ == "__main__":
    main()
