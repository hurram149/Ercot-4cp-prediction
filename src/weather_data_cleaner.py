import pandas as pd

def process_all_weather(file_list):

    def get_clean_weather(file_path):
        weather_df = pd.read_csv(file_path)

    # 1. Parse timestamps and strip timezone
        weather_df['valid'] = pd.to_datetime(weather_df['valid']).dt.tz_localize(None)

        name = file_path.split('/')[-1].split('\\')[-1].split('.')[0]

        # 2. Floor the timestamps to the top of the hour (e.g., 14:53 becomes 14:00)
        weather_df['datetime'] = weather_df['valid'].dt.floor('h')
        weather_df = weather_df.rename(columns={'tmpf': name})
        # 3. Group by the chronological hour and calculate the mean
        # This handles multiple readings perfectly
        hourly_weather = weather_df.groupby('datetime').mean(numeric_only=True).reset_index()
        
        return hourly_weather

    # 2. Iterate through your list of files and apply the inner function
    processed_data = []
    for f in file_list:
        
        processed_data.append(get_clean_weather(f))
    
    # 3. Combine everything into one giant weather dataframe
    return processed_data

# --- Optional Testing Block ---
# This block ONLY runs if you hit "Run" directly on this specific file.
# It will NOT run when you import the function into your main file.
if __name__ == '__main__':
    # Example usage:
    files = ['AUS.csv', 'SSF.csv' , 'HOU.csv' , 'DFW.csv']  # Replace with your actual file paths
    all_weather_data = process_all_weather(files)
    
    from functools import reduce

    # 'all_weather_data' is your list of city DataFrames
    # This merges them all into one wide DataFrame, city by city
    wide_weather = reduce(lambda left, right: pd.merge(left, right, on='datetime', how='outer'), all_weather_data)
        
        
        
    print(wide_weather.head())  # Print the first few rows of the first processed file
