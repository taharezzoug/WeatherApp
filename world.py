import csv
import json

# initialize a dictionary to store country-city mappings
def create_json_from_csv(csv_file) -> dict:
    country_city_map = {}

    with open(csv_file, 'r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            country = row['country']
            city = row['city_ascii']
            latitude = float(row['lat'])
            longitude = float(row['lng'])

            if country in country_city_map:
                country_city_map[country][city] = (latitude, longitude)
            else:
                country_city_map[country] = {city: (latitude, longitude)}

    # creates a json that could be useful
    json_data = json.dumps(country_city_map, indent=4)
    with open('cities.json', 'w') as json_file:
        json_file.write(json_data)

    return country_city_map