import tkinter as tk
import openmeteo_requests
import requests_cache
import pandas as pd
from retry_requests import retry
import datetime


class Fetch:
    def __init__(self, loaction, country_city_map):
        self.location = loaction
        self.country_city_map = country_city_map
        self.lat = 0
        self.lon = 0
        self.forecast = 0
        self.past = 0
        self.dataframe_csv_name = ""
        self.daily_or_hourly = ""
        self.current_temp = ''
        self.fetch_coor()
        self.fetch_current()
        self.create_window()
    
    # creates 2nd input window for parameters
    def create_window(self):
        self.window = tk.Tk()
        self.temp = tk.BooleanVar(value=True)
        self.precip = tk.BooleanVar(value=True)
        self.title_font = ("Helvetica", 15, "bold")
        self.title = tk.Message(self.window, text=self.location, font=self.title_font, width=300)
        self.title.grid(column=0, columnspan=4)
        self.temp_button = tk.Checkbutton(self.window, text="Temperature", variable=self.temp, onvalue=True, offvalue=False)
        self.temp_button.grid(column=0, row=2, sticky="w")
        self.precip_button = tk.Checkbutton(self.window, text="Precipitation", variable=self.precip, onvalue=True, offvalue=False)
        self.precip_button.grid(column=1, row=2, sticky="w")
        self.forecast_lbl = tk.Message(self.window, text="Forecast:", width=200)
        self.forecast_lbl.grid(column=0, row=3)
        self.forecast_info = tk.Message(self.window, text="Number of future days (< 14)", width=200)
        self.forecast_info.grid(column=2, columnspan=2, row=3, sticky="e")
        self.forecast_days_entry = tk.Entry(self.window, width=20)
        self.forecast_days_entry.grid(column=1, row=3)
        self.past_lbl = tk.Message(self.window, text="Past Days:", width=200)
        self.past_lbl.grid(column=0, row=4)
        self.past_info = tk.Message(self.window, text="Number of past days (< 90)", width=200)
        self.past_info.grid(column=2, columnspan=2, row=4, sticky="e")
        self.past_days_entry = tk.Entry(self.window, width=20)
        self.past_days_entry.grid(column=1, row=4)
        self.current_font = ("Helvetica", 10, "bold")
        self.show_current = tk.Message(self.window,font=self.current_font, text=f'Current Weather: {self.current_temp}', width=200)
        self.show_current.grid(row=1, column=2, columnspan=2)
        self.submit = tk.Button(self.window, text="Enter", command=self.fetch_data)
        self.submit.grid(column=0, row=7, columnspan=4)
        self.window.mainloop()


    # sets coordinates of city, or coordinates query
    def fetch_coor(self):
        match type(self.location):
            case x if x is tuple:
                self.lat, self.lon = self.location[0], self.location[1]
            case x if x is str:
                l = self.location.split(", ")
                coor = self.country_city_map[l[1]][l[0]]
                self.lat, self.lon = coor[0], coor[1]
    

    # fetches data from web depending if hourly or daily (past-future days difference)
    def fetch_data(self):
        self.forecast = int(self.forecast_days_entry.get())
        self.past = int(self.past_days_entry.get())
        dif = self.forecast + self.past

        # setup the Open-Meteo API client with cache and retry on error
        cache_session = requests_cache.CachedSession('.cache', expire_after = 3600)
        retry_session = retry(cache_session, retries = 5, backoff_factor = 0.2)
        openmeteo = openmeteo_requests.Client(session = retry_session)

        url = "https://api.open-meteo.com/v1/forecast"
        params = {
            "latitude": self.lat,
            "longitude": self.lon,
            "hourly": [],
            "daily": []
        }

        if self.past > 0:
            params["past_days"] = self.past
        if self.forecast > 0:
            params["forecast_days"] = self.forecast

        if dif < 3:
            if self.temp.get():
                params["hourly"] += ["temperature_2m"]
            if self.precip.get():
                params["hourly"] += ["precipitation"]
            responses = openmeteo.weather_api(url, params=params)
            response = responses[0]
            self.daily_or_hourly = "hourly"
            self.fetch_data_hourly(response)
        else:
            if self.temp.get():
                params["daily"] += ["temperature_2m_max", "temperature_2m_min"]
            if self.precip.get():
                params["daily"] += ["precipitation_sum"]
            responses = openmeteo.weather_api(url, params=params)
            response = responses[0]
            self.daily_or_hourly = "daily"
            self.fetch_data_daily(response)
        self.close_window()


    # fetches data hourly   
    def fetch_data_hourly(self, response):
        hourly = response.Hourly()
        i = 0
        if self.temp.get():
            hourly_temperature_2m = hourly.Variables(i).ValuesAsNumpy()
            i += 1
        if self.precip.get():
            hourly_precipitation = hourly.Variables(i).ValuesAsNumpy()
        

        hourly_data = {"date": pd.date_range(
            start = pd.to_datetime(hourly.Time(), unit = "s"),
            end = pd.to_datetime(hourly.TimeEnd(), unit = "s"),
            freq = pd.Timedelta(seconds = hourly.Interval()),
            inclusive = "left"
        )}

        if self.temp.get():
            hourly_data["temperature_2m"] = hourly_temperature_2m
        if self.precip.get():
            hourly_data["precipitation"] = hourly_precipitation

        dataframe = pd.DataFrame(data = hourly_data)
        self.dataframe_csv_name = f"{self.location}.csv"
        dataframe.to_csv(self.dataframe_csv_name, index=False)
    
    # fetches data daily 
    def fetch_data_daily(self, response):
        daily = response.Daily()
        i = 0
        if self.temp.get():
            daily_temperature_2m_max = daily.Variables(i).ValuesAsNumpy()
            daily_temperature_2m_min = daily.Variables(i+1).ValuesAsNumpy()
            i += 2
        if self.precip.get():
            daily_precipitation_sum = daily.Variables(i).ValuesAsNumpy()

        daily_data = {"date": pd.date_range(
            start = pd.to_datetime(daily.Time(), unit = "s"),
            end = pd.to_datetime(daily.TimeEnd(), unit = "s"),
            freq = pd.Timedelta(seconds = daily.Interval()),
            inclusive = "left"
        )}

        if self.temp.get():
            daily_data["temperature_2m_max"] = daily_temperature_2m_max
            daily_data["temperature_2m_min"] = daily_temperature_2m_min
        if self.precip.get():
            daily_data["precipitation_sum"] = daily_precipitation_sum

        dataframe = pd.DataFrame(data = daily_data)
        self.dataframe_csv_name = f"{self.location}.csv"
        dataframe.to_csv(self.dataframe_csv_name, index=False)

    
    def fetch_current(self):
        cache_session = requests_cache.CachedSession('.cache', expire_after = 3600)
        retry_session = retry(cache_session, retries = 5, backoff_factor = 0.2)
        openmeteo = openmeteo_requests.Client(session = retry_session)
        url = "https://api.open-meteo.com/v1/forecast"
        params = {
            "latitude": self.lat,
            "longitude": self.lon,
            "current": "temperature_2m",
        }
        responses = openmeteo.weather_api(url, params=params)
        response = responses[0]
        current = response.Current()
        current_temperature_2m = current.Variables(0).Value()
        self.current_temp = f'{round(current_temperature_2m)} C'



    def close_window(self):
        self.window.destroy()