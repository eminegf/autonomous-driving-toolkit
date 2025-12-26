import json
import matplotlib.pyplot as plt

from utils import distance, wrap_angle
with open("data.json", "r") as f:
    data = json.load(f)

car_poses = data["car_poses"]
cones = data["cones"]
x_vals = []
y_vals = []

for pose in car_poses:
    x_vals.append(pose["x"])
    y_vals.append(pose["y"])
cone_x = []
cone_y = []

for c in cones:
    cone_x.append(c["x"])
    cone_y.append(c["y"])
plt.figure()
plt.plot(x_vals, y_vals, label="Car Path")
plt.scatter(cone_x, cone_y, color="red", label="Cones")
plt.axis("equal")
plt.legend()
plt.show()
