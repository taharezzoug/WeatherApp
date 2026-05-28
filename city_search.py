import tkinter as tk
from tkinter import ttk

class CountryCitySearchApp:
    def __init__(self, countries):
        self.countries = countries
        self.selected_city = None

        # Create a tab for the search
        self.window = tk.Tk()
        self.window.title("Weather App")
        self.tabControl = ttk.Notebook(self.window)
        self.tabControl.grid()
        self.tab_search = ttk.Frame(self.tabControl)
        self.tabControl.add(self.tab_search, text="City Search")
        self.option = tk.IntVar()
        self.radio_search = tk.Radiobutton(self.tab_search, text="Library:", variable=self.option, value=1, command=self.update_state)
        self.radio_search.grid(row=0, column=0, columnspan=1, rowspan=1, sticky="w")
        self.radio_coordinates = tk.Radiobutton(self.tab_search, text="Coordinates:", variable=self.option, value=2, command=self.update_state)
        self.radio_coordinates.grid(row=1, column=0, columnspan=1, rowspan=1, sticky="w")
        self.entry_search = tk.Entry(self.tab_search, width=20)
        self.entry_search.grid(row=0, column=1, columnspan=1, rowspan=1)
        self.entry_search.insert(0, "Besancon")
        self.entry_search.bind("<Return>", self.update_suggestions)
        self.entry_coordinates = tk.Entry(self.tab_search, width=20)
        self.entry_coordinates.grid(row=1, column=1, columnspan=1, rowspan=1)
        self.entry_coordinates.insert(0, "47.24, 6.02")
        self.entry_coordinates.config(state="disabled")
        self.entry_search.config(state="disabled")
        self.suggestion_list = tk.Listbox(self.tab_search, width=40, height=10, state="disabled")
        self.suggestion_list.grid(row=0, column=2, columnspan=2, rowspan=7, pady=5, padx=5, sticky="nw")
        self.explain = tk.Message(self.tab_search, text="Library: type the city or country, " +
                                  "type 'Enter' on keyboard to get list\n\n" +
                                  "Coordinates: enter lattitude and longitude as shown in exampple", width=200)
        self.explain.grid(columnspan=2, column=0, row=4)
        self.print_button = tk.Button(self.tab_search, text="Submit", command=self.coo_or_city)
        self.print_button.grid(row=7, column=2, columnspan=2)
        self.window.mainloop()


    # fetches query into selected_city.
    # if city -> string, if coordinates -> tuple
    def coo_or_city(self):
        if self.option.get() == 1:
            self.get_selected()
        elif self.option.get() == 2:
            self.selected_city =  tuple(float(i) for i in self.entry_coordinates.get().split(", "))
            self.close_window()


    # updates suggestion list after each keyboard <enter>
    def update_suggestions(self, tab):
        self.suggestion_list.delete(0, tk.END)
        query = self.entry_search.get().lower()
          
        # iterates through countries and cities to find matches
        for country, cities in self.countries.items():
            if country.lower().startswith(query):
                for in_country_cities in sorted(list(self.countries[country].keys())):
                    self.suggestion_list.insert(tk.END, f"{in_country_cities}, {country}")
            else:
                for city in sorted(cities):
                    if city.lower().startswith(query):
                        self.suggestion_list.insert(tk.END, f"{city}, {country}")


    # selects a city from suggestion list
    def get_selected(self):
            selected_index = self.suggestion_list.curselection()
            if selected_index:
                selected_item = self.suggestion_list.get(selected_index[0])
                self.selected_city = selected_item
                self.close_window()


    # radio button update state -> better control of input type (coordinates or city)
    def update_state(self):
        if self.option.get() == 1:
            self.entry_search.config(state="normal")
            self.entry_coordinates.config(state="disabled")
            self.suggestion_list.config(state="normal")
        elif self.option.get() == 2:
            self.entry_search.config(state="disabled")
            self.entry_coordinates.config(state="normal")
            self.suggestion_list.config(state="disabled")


    # closes window
    def close_window(self):
        self.window.destroy()