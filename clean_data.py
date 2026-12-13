import csv

def clean_data(records):
    """Clean country records by handling missing values and invalid data."""

    # Create an empty list to store cleaned country records
    cleaned_records = []

    # Go through each country record
    for record in records:

        # Get the country name
        name = record.get("name")

        # Skip records without a valid country name
        if not name or not name.strip():
            continue

        # Get the capital, using Unknown if it is missing
        capital = record.get("capital")
        if not capital or capital == "N/A":
            capital = "Unknown"

        # Get the region, using Unknown if it is missing
        region = record.get("region")
        if not region:
            region = "Unknown"

        # Convert population to an integer
        try:
            population = int(record.get("population"))
        except (ValueError, TypeError):
            population = 0

        # Organize the cleaned country information
        cleaned_record = {
            "name": name.strip(),
            "capital": capital,
            "region": region,
            "population": population
        }

        # Add the cleaned record to the list
        cleaned_records.append(cleaned_record)

    # Return the cleaned country records
    return cleaned_records

def export_to_csv(records, filename):
    """Export cleaned country records to a CSV file."""

    # Check whether there are records to export
    if not records:
        print("No country data available to export.")
        return

    # Get the column names from the country records
    fieldnames = records[0].keys()

    # Open the CSV file for writing
    with open(filename, "w", newline="", encoding="utf-8") as file:

        # Create a CSV writer
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        # Write the column headings
        writer.writeheader()

        # Write the country records
        writer.writerows(records)

    # Confirm that the file was created
    print(f"Successfully exported {len(records)} countries to {filename}.")
