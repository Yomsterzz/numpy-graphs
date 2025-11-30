import matplotlib.pyplot as plt
import numpy as np

# x_data = np.linspace(1, 20, 100)
# y_data = np.sin(x_data)
# y_data2 = np.cos(x_data)

# plt.plot(x_data, y_data)
# plt.xlabel("x-axis")
# plt.ylabel("y-axis")
# plt.title("Line Chart")
# plt.grid(True) 
# plt.show()

x_data = ["Soccer", "Table Tennis", "Athletics", "Basketball", "Tennis", "Volleyball"]
y_data = [12, 54, 7, 81, 19, 24]
plt.bar(x_data, y_data)
plt.show()