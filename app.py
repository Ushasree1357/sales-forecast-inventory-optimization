from forecast import forecast_sales
from genetic_algorithm import genetic_algorithm
from pso_algorithm import pso
from aco_algorithm import aco
from inventory import optimize_inventory

print("Project Running...\n")

# Step 1: Forecast sales
predicted_sales = forecast_sales()

# Step 2: Optimization algorithms
ga_price = genetic_algorithm()
pso_price = pso()
aco_price = aco()

# Step 3: Combine results
optimized_price = int((ga_price + pso_price + aco_price) / 3)

# Step 4: Inventory calculation
result = optimize_inventory(predicted_sales, optimized_price)

# Step 5: Output
print("Predicted Sales:", result["Predicted Sales"])
print("Optimized Price:", result["Optimized Price"])
print("Reorder Point:", result["Reorder Point"])