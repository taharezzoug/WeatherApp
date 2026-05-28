import matplotlib.pyplot as plt
import pandas as pd

class Plot():
    def __init__(self, file_name, daily_or_hourly):
        self.decider = daily_or_hourly
        self.df = pd.read_csv(file_name)
        self.df['date'] = pd.to_datetime(self.df['date'])
    
    # decides if data is set hourly or daily
    def plot(self):
        if self.decider == "daily":
            self.plot_data_daily()
        elif self.decider == "hourly":
            self.plot_data_hourly()
        
    # shows min temp, max temp, and sum of precipitation per day
    def plot_data_daily(self):
        fig, ax1 = plt.subplots(figsize=(10, 6))
        if 'temperature_2m_max' in self.df.columns:
            ax1.plot(self.df['date'], self.df['temperature_2m_max'], color='tab:red', label='Max Temperature (°C)', zorder=5)
            for x, y in zip(self.df['date'], self.df['temperature_2m_max']):
                ax1.text(x, y, f'{round(y)}', ha='center', va='bottom')
            ax1.plot(self.df['date'], self.df['temperature_2m_min'], label='Min Temperature (°C)', color='tab:blue', zorder=-5)
            for x, y in zip(self.df['date'], self.df['temperature_2m_min']):
                ax1.text(x, y, f'{round(y)}', ha='center', va='bottom')
            ax1.set_ylabel('Temperature (°C)')
            ax1.tick_params(axis='y')
            ax1.set_title('Temperature Over Time')
            lines, labels = ax1.get_legend_handles_labels()
            ax1.legend(lines, labels, loc='upper left')

            if 'precipitation_sum' in self.df.columns:
                ax2 = ax1.twinx()
                ax2.bar(self.df['date'], self.df['precipitation_sum'], color='tab:gray', label='Precipitation (mm)', alpha=0.3)
                ax2.set_ylabel('Precipitation (mm)', color='tab:grey')
                ax2.tick_params(axis='y', labelcolor='tab:grey')
                ax1.set_title('Temperature and Precipitation Over Time')
                lines2, labels2 = ax2.get_legend_handles_labels()
                ax1.legend(lines + lines2, labels + labels2, loc='upper left')

        elif 'precipitation_sum' in self.df.columns:
            ax1.bar(self.df['date'], self.df['precipitation_sum'], color='tab:grey', label='Precipitation (mm)')
            ax1.set_title('Precipitation Over Time')
            ax1.set_ylabel('Percipitation (mm)')
            lines, labels = ax1.get_legend_handles_labels()
            ax1.legend(lines, labels, loc='upper left')  
        
        ax1.grid(True, color='grey', linestyle="--")
        ax1.tick_params(axis="x", rotation=90)
        plt.tight_layout()
        plt.show()


    # shows temperature and precipitation per hour
    def plot_data_hourly(self):
        fig, ax1 = plt.subplots(figsize=(10, 6))

        if 'temperature_2m' in self.df.columns:
            ax1.plot(self.df['date'], self.df['temperature_2m'], color='tab:red', label='Temperature (°C)', zorder=5)
            for x, y in zip(self.df['date'], self.df['temperature_2m']):
                ax1.text(x, y, f'{round(y)}', ha='center', va='bottom')

            ax1.set_ylabel('Temperature (°C)')
            ax1.tick_params(axis='y')
            ax1.set_title('Temperature Over Time')
            lines, labels = ax1.get_legend_handles_labels()
            ax1.legend(lines, labels, loc='upper left')

            if 'precipitation' in self.df.columns:
                ax2 = ax1.twinx()
                ax2.plot(self.df['date'], self.df['precipitation'], color='tab:gray', label='Precipitation (mm)', )
                ax2.set_ylabel('Precipitation (mm)', color='tab:grey')
                ax2.tick_params(axis='y', labelcolor='tab:grey')
                ax1.set_title('Temperature and Precipitation Over Time')
                lines2, labels2 = ax2.get_legend_handles_labels()
                ax1.legend(lines + lines2, labels + labels2, loc='upper left')
          
        elif 'precipitation' in self.df.columns:
            ax1.plot(self.df['date'], self.df['precipitation'], color='tab:grey', label='Precipitation (mm)')
            ax1.set_title('Precipitation Over Time')
            ax1.set_ylabel('Percipitation (mm)')
            lines, labels = ax1.get_legend_handles_labels()
            ax1.legend(lines, labels, loc='upper left')
            
        ax1.grid(True, color='grey', linestyle="--")
        ax1.tick_params(axis="x", rotation=90)
        plt.tight_layout()
        plt.show()