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
            # Add the current offset to the API URL
            page_url = f"{API_URL}&offset={offset}"

            # Send the API request
            response = requests.get(page_url, headers=headers)

            # Check whether the request returned an HTTP error
            response.raise_for_status()

            # Convert the JSON response into Python data
            data = response.json()

            # Retrieve the countries from this page
            page_countries = data["data"]["objects"]

            #Add these countries to the complete list
            all_country_data.extend(page_countries)

            # Check whether another page is available
            if not data["data"]["meta"]["more"]:
                break

            # Move to the next page
            offset += 100

    # Catch request-related errors
    except requests.exceptions.RequestException as error:
        print("An error occurred:", error)
        return []

    return all_country_data


def process_data(data):
    """Extract and transform the fields you need. Returns a list of dictionaries."""

    countries = []
    # Go through each country in the API response
    for country in data:
        # Extract the country name
        name = country["names"]["common"]

        # Check whether a capital is available
        if country["capitals"]:
            capital = country["capitals"][0]["name"]
        else:
            capital = "N/A"

        # Extract the region
        region = country["region"]

        # Extract the population
        population = country["population"]

        # Organize the country information into a dictionary
        country_info = {
            "name": name,
            "capital": capital,
            "region": region,
            "population": population
        }
        # Add the country dictionary to the countries list
        countries.append(country_info)
   
    # Return the organized country information
    return countries


def display_results(results):
    """Print results to the terminal in a readable format."""

    # Go through each country in the results
    for country in results:
        print(
            f'{country["name"]} — Capital: {country["capital"]} '
            f'| Region: {country["region"]} '
            f'| Population: {country["population"]:,}'
        )


def main():
    data = fetch_data()
    if not data:
        return

    records = process_data(data)
    display_results(records)


if __name__ == "__main__":
    main()
