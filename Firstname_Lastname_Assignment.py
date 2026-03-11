import numpy as np
data = np.array([[22.5, 19.0, 31.2, 28.7, 25.1],
                 [17.3, 22.8, 30.5, 26.4, 21.9],
                 [33.1, 29.6, 18.4, 24.0, 27.8],
                 [20.2, 23.5, 31.9, 28.1, 22.6]])
print("Shape of data:", data.shape)

# Task1: 
# Mean temperature per station (row-wise mean)
mean_temp = np.mean(data, axis=1)
print("Mean temperature per station:", mean_temp)

#Task2:
# Boolean mask
mask = data > 28.0

# Extract values using the mask
high_temps = data[mask]
print("Temperatures above 28°C:", high_temps)

#Task 3:
# Normalize the data
normalized = (data - data.min()) / (data.max() - data.min())

# Print rounded result
print(np.round(normalized, 2))