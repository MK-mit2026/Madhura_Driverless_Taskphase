
import numpy as np


x = 10.0
y = 5.0
theta = np.deg2rad(30)


v = 5.0
a = 1.0
omega = np.deg2rad(10)

t = 0.2



distance = v * t + 0.5 * a * t**2

theta_new = theta + omega * t

x_new = x + distance * np.cos(theta)
y_new = y + distance * np.sin(theta)

print("New car pose:")
print("X =", x_new)
print("Y =", y_new)
print("Theta =", np.rad2deg(theta_new))



cones = {
    "B1": (12, 7),
    "B2": (8, 6),
    "Y1": (13, 4),
    "Y2": (9, 3)
}



def global_to_car(cone, car_x, car_y, car_theta):

  
    dx = cone[0] - car_x
    dy = cone[1] - car_y

    
    R = np.array([
        [np.cos(car_theta), np.sin(car_theta)],
        [-np.sin(car_theta), np.cos(car_theta)]
    ])

    
    car_coordinates = R @ np.array([dx, dy])

    return car_coordinates



print("\nCone positions at initial pose:")

for name, position in cones.items():

    result = global_to_car(position, x, y, theta)

    print(name, ":", result)




print("\nCone positions at new pose:")

for name, position in cones.items():

    result = global_to_car(position, x_new, y_new, theta_new)

    print(name, ":", result)
