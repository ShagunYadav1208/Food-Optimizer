import pandas as pd
import numpy as np
from geopy.distance import geodesic
from pymoo.algorithms.moo.nsga2 import NSGA2
from pymoo.core.problem import ElementwiseProblem
from pymoo.operators.sampling.rnd import IntegerRandomSampling
from pymoo.operators.crossover.sbx import SBX
from pymoo.operators.mutation.pm import PM
from pymoo.optimize import minimize
from pymoo.termination.default import DefaultSingleObjectiveTermination
from datetime import datetime

# Load the dataset
df = pd.read_csv('S:\\Documents\\Shagun\\Amity Academics\\Minor Project\\Food Optimizer\\DataSet\\dataset.csv')

# Define the optimization problem
class FoodRescueProblem(ElementwiseProblem):
    def __init__(self):
        super().__init__(n_var=2, 
                         n_obj=2, 
                         n_constr=0, 
                         xl=0, 
                         xu=len(df)-1)
    
    def _evaluate(self, x, out, *args, **kwargs):
        idx_supplier = int(x[0])
        idx_org = int(x[1])
        
        supplier_coords = eval(df.iloc[idx_supplier]['Supplier Coordinates'])
        organization_coords = eval(df.iloc[idx_org]['Organization Coordinates'])
        
        # Calculate the distance between supplier and organization
        distance = geodesic(supplier_coords, organization_coords).km
        
        # Calculate the food expiry urgency (days until expiry)
        expiry_date = pd.to_datetime(df.iloc[idx_supplier]['Expiry Date'])
        current_date = datetime.today()
        days_until_expiry = (expiry_date - current_date).days
        
        # Objective 1: Minimize transportation cost (distance)
        f1 = distance
        
        # Objective 2: Minimize food wastage by ensuring delivery before expiry
        # Using negative of days until expiry to maximize this value
        f2 = -days_until_expiry
        
        out["F"] = [f1, f2]

# Initialize the optimization problem
problem = FoodRescueProblem()

# Define the algorithm
algorithm = NSGA2(
    pop_size=100,
    sampling=IntegerRandomSampling(),
    crossover=SBX(prob=0.9),
    mutation=PM(prob=0.1),
    eliminate_duplicates=True
)

# Define the termination criterion
termination = DefaultSingleObjectiveTermination()

# Optimize the problem
res = minimize(problem,
               algorithm,
               termination,
               seed=1,
               save_history=True,
               verbose=True)

# Extract the results
X = res.X
F = res.F

# Print the optimal solutions
for i in range(len(X)):
    idx_supplier = int(X[i][0])
    idx_org = int(X[i][1])
    print(f"Supplier: {df.iloc[idx_supplier]['Supplier']} -> Organization: {df.iloc[idx_org]['Organization']}")
    print(f"Distance: {F[i][0]:.2f} km, Days until expiry: {-F[i][1]:.0f} days")
    print("-" * 50)

# Save the optimal solutions to a CSV file
optimal_solutions = pd.DataFrame({
    "Supplier": [df.iloc[int(X[i][0])]['Supplier'] for i in range(len(X))],
    "Organization": [df.iloc[int(X[i][1])]['Organization'] for i in range(len(X))],
    "Distance (km)": [F[i][0] for i in range(len(X))],
    "Days until Expiry": [-F[i][1] for i in range(len(X))]
})
optimal_solutions.to_csv('S:\54\Documents\\Shagun\\Amity Academics\\Minor Project\\Food Optimizer\\DataSet\\optimal_solutions.csv', index=False)
print("Optimal solutions saved to CSV.")
