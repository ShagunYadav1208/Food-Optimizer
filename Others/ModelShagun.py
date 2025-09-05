import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from pymoo.algorithms.moo.nsga2 import NSGA2
from pymoo.optimize import minimize
from pymoo.core.problem import Problem

# Step 1: Load the dataset
file_path = 'food_wastage_data.xlsx'
food_data = pd.read_excel(file_path)

# Step 2: Data Preparation
# Extract relevant columns
locations = food_data[['Location', 'Latitude', 'Longitude', 'Food Wastage (tons)', 'City']]
num_locations = len(locations)

# Define the central collection point
central_location = {
    'Latitude': 40.7128,
    'Longitude': -74.0060
}

# Truck transport parameters
average_speed = 50  # average speed in km/h
cost_per_km = 10  # cost per km in currency unit

# Function to calculate distance between two lat-long points using the Haversine formula
def haversine(lat1, lon1, lat2, lon2):
    R = 6371  # Radius of the earth in km
    dlat = np.radians(lat2 - lat1)
    dlon = np.radians(lat2 - lon1)
    a = np.sin(dlat/2) * np.sin(dlat/2) + np.cos(np.radians(lat1)) * np.cos(np.radians(lat2)) * np.sin(dlon/2) * np.sin(dlon/2)
    c = 2 * np.arctan2(np.sqrt(a), np.sqrt(1 - a))
    distance = R * c  # Distance in km
    return distance

# Calculate distances from each location to the central collection point
locations.loc[:, 'Distance_to_Central'] = locations.apply(lambda row: haversine(row['Latitude'], row['Longitude'], central_location['Latitude'], central_location['Longitude']), axis=1)
locations.loc[:, 'Delivery_Time'] = locations['Distance_to_Central'] / average_speed  # in hours
locations.loc[:, 'Delivery_Cost'] = locations['Distance_to_Central'] * cost_per_km  # in currency unit

# Step 3: Define the optimization problem
class FoodWastageOptimization(Problem):
    def __init__(self):
        super().__init__(n_var=num_locations, n_obj=2, n_constr=len(locations['City'].unique()), xl=0, xu=1)
    
    def _evaluate(self, x, out, *args, **kwargs):
        total_waste_collected = np.sum(x * locations['Food Wastage (tons)'].values, axis=1)
        total_delivery_cost = np.sum(x * locations['Delivery_Cost'].values, axis=1)
        
        out["F"] = np.column_stack([-total_waste_collected, total_delivery_cost])
        
        # Constraint to ensure at least one collection point per city
        city_constraint = []
        for city in locations['City'].unique():
            city_constraint.append(np.sum(x * (locations['City'].values == city), axis=1))
        
        out["G"] = -np.array(city_constraint).T

problem = FoodWastageOptimization()

# Step 4: Run the optimization algorithm (NSGA-II)
algorithm = NSGA2(pop_size=100)
res = minimize(problem, algorithm, ('n_gen', 200), verbose=True)

# Step 5: Visualize the results (Pareto Front)
fig, ax = plt.subplots()
sc = ax.scatter(-res.F[:, 0], res.F[:, 1], c='red', edgecolors='black', s=50)
ax.set_title("Food Optimizer")
ax.set_xlabel("Total Waste Collected (tons)")
ax.set_ylabel("Total Delivery Cost (currency unit)")
plt.show()

# Step 6: Print the best solution
best_solution = res.X[np.argmax(-res.F[:, 0])]
best_locations = locations[best_solution > 0.5]
print("Best Locations to Collect Food Wastage From:")
print(best_locations)

# Visualize the optimal solution
fig, ax = plt.subplots()
ax.scatter(locations['Longitude'], locations['Latitude'], c='blue', label='All Locations')
ax.scatter(best_locations['Longitude'], best_locations['Latitude'], c='red', label='Selected Locations')
ax.scatter(central_location['Longitude'], central_location['Latitude'], c='green', marker='x', s=100, label='Central Collection Point')
ax.set_title("Optimal Locations for Food Wastage Collection")
ax.set_xlabel("Longitude")
ax.set_ylabel("Latitude")
ax.invert_yaxis()  # Invert the y-axis to display top to bottom
ax.legend()
plt.gca().set_aspect('auto', adjustable='datalim')
plt.show()