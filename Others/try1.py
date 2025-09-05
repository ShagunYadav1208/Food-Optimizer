import pandas as pd
import numpy as np

# Generate random data
np.random.seed(42)

num_records = 500

locations = [f'Location {i+1}' for i in range(num_records)]
latitudes = np.random.uniform(25, 50, num_records)  # Random latitudes between 25 and 50
longitudes = np.random.uniform(-125, -70, num_records)  # Random longitudes between -125 and -70
food_wastage = np.random.uniform(1, 10, num_records)  # Random food wastage between 1 and 10 tons
cities = np.random.choice(['Delhi', 'Baghpat', 'Ghaziabad', 'Noida', 'Meerut', 'Sahranpur', 'Shamli', 'Gurugram', 'Sikandrabad', 'Bulandsher'], num_records)

# Create a DataFrame
data = {
    'Location': locations,
    'Latitude': latitudes,
    'Longitude': longitudes,
    'Food Wastage (tons)': food_wastage,
    'City': cities
}

df = pd.DataFrame(data)

# Save to Excel
file_path = 'food_wastage_data.xlsx'
df.to_excel(file_path, index=False)

print(f"Dataset with {num_records} records saved to {file_path}")
