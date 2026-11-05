
import numpy as np
from scipy.optimize import minimize


x0 = 0.1
y0 = 3.1


v0 = 5.5
v_desired = 10.0

theta0_deg = float(input("Enter current car heading in degrees: "))


theta0 = np.deg2rad(theta0_deg)



x1, y1 = 0.9, 3.0
x2, y2 = 1.0, 4.1

dx = x2 - x1
dy = y2 - y1


theta_desired = np.arctan2(dy, dx)

print("\nDesired heading:",
      np.rad2deg(theta_desired), "degrees")



dt = 0.02
N = 3


initial_guess = [1.3, 0.23]


bounds = [
    (-3.0, 3.0),  
    (-1.0, 1.0)   
]




w_heading = 1.0
w_cte = 1.0
w_velocity = 0.04

     


def wrap_angle(angle):
    return np.arctan2(np.sin(angle), np.cos(angle))




def calculate_heading_error(theta):

    error = theta_desired - theta

    return wrap_angle(error)



def calculate_cte(x, y):

    line_length = np.sqrt(dx**2 + dy**2)

    cte = (
        dx * (y - y1) -
        dy * (x - x1)
    ) / line_length

    return cte




def cost_function(control_variables):

    a = control_variables[0]
    omega = control_variables[1]

  
    x = x0
    y = y0
    theta = theta0
    v = v0

    total_cost = 0.0

    for i in range(N):

        
        x = x + v * np.cos(theta) * dt
        y = y + v * np.sin(theta) * dt

      
        theta = theta + omega * dt

       
        v = v + a * dt

        
        heading_error = calculate_heading_error(theta)
        cte = calculate_cte(x, y)
        velocity_error = v_desired - v

        
        heading_cost = w_heading * (heading_error)**2

        cte_cost = w_cte *(cte)**2

        velocity_cost = w_velocity * (velocity_error)**2

        
        total_cost += (
            heading_cost +
            cte_cost +
            velocity_cost
        )

    return total_cost



J_before = cost_function(initial_guess)



result = minimize(
    cost_function,
    initial_guess,
    method="L-BFGS-B",
    bounds=bounds
)


a_opt = result.x[0]
omega_opt = result.x[1]

J_after = cost_function(result.x)




print("\n========== OPTIMISATION RESULTS ==========")

print("Initial acceleration:", initial_guess[0], "m/s^2")
print("Initial yaw rate:", initial_guess[1], "rad/s")

print("\nCost before optimisation:", J_before)

print("\nOptimal acceleration:", a_opt, "m/s^2")
print("Optimal yaw rate:", omega_opt, "rad/s")

print("\nCost after optimisation:", J_after)

print("\nOptimisation successful:", result.success)
print("Message:", result.message)

print("\n========== COST TARGET ==========")

if J_after < 10:
    print("Excellent! Cost is below 10.")
elif J_after < 50:
    print("Cost is below 50, but not below 10.")
else:
    print("Cost is above 50. Review the model and parameters.")
