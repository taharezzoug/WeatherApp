import world
from city_search import *
from fetch import *
from plot import *
import os


if __name__ == "__main__":
    # sets a dict of important cities per country with  respective coordinates 
    cities_countries = world.create_json_from_csv('worldcities.csv')
    
    # 1st window: city/coordinates selection
    selection = CountryCitySearchApp(cities_countries)

    # 2nd window: parameter choice and API-Fetching
    parameters = Fetch(selection.selected_city, cities_countries)

    # presenting weather in a graph
    plot = Plot(parameters.dataframe_csv_name, parameters.daily_or_hourly)
    plot.plot()

    # deletes dataframe 
    os.remove(parameters.dataframe_csv_name)
