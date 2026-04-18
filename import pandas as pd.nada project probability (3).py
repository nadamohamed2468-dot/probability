import pandas as pd
import matplotlib.pyplot as plt
import math

data =[ 80, 74, 81, 90, 73, 73, 91, 83, 70, 80, 70, 70, 77, 56, 58, 69, 65, 78,
66, 61, 90, 73, 76, 61, 70, 76, 63, 79, 69, 72, 69, 94, 75, 64, 83, 63,
77, 55, 62, 77, 82, 77, 74, 72, 60, 68, 70, 86, 78, 57, 78, 71, 68, 81,
85, 84, 67, 72, 78, 85, 70, 73, 64, 63, 83, 89, 74, 85, 79, 69, 79, 90,
75, 91, 50, 83, 76, 72, 76, 55, 73, 79, 90, 70, 67, 70, 84, 78, 70, 80,
76, 85, 68, 72, 71, 60, 78, 78, 75, 73]

minimum = min(data)
maximum = max(data)
data_range = maximum - minimum
num_clas = 8
class_width = math.ceil(data_range / num_clas)
lower_limit = minimum

classes = []
for i in range(num_clas):
    upper_limit = lower_limit + class_width - 1 
    classes.append((lower_limit, upper_limit))
    lower_limit = upper_limit + 1

freq = []
for lower, upper in classes:
    count = sum(1 for i in data if lower <= i <= upper)
    freq.append(count)

N = len(data)
rel_freq = [x/N for x in freq]

cum_freq = []
cum_relfreq = []
sumf = 0
rsumf = 0
for i in freq:
    sumf += i
    cum_freq.append(sumf)
for i in rel_freq:
    rsumf += i
    cum_relfreq.append(rsumf)

boundaries = [(m - 0.5, n + 0.5) for m, n in classes]
midpoints = [(m + n) / 2 for m, n in classes]

# Print Grouped Frequency Distribution
df = pd.DataFrame({
    "Class Limits": classes,
    "Class Boundaries": boundaries,
    "Midpoint": midpoints,
    "Frequency": freq,
    "Relative Freq":rel_freq,
    "Cumulative Freq": cum_freq,
    "Cumulative relative Freq": cum_relfreq
})
print("Grouped Frequency Distribution:")
print(df)

# Draw Histogram
boints = [x[0] for x in boundaries]+[boundaries[-1][1]]
plt.hist(data, bins=boints, edgecolor="blue", color="green")
plt.xlabel("Scores")
plt.ylabel("Frequency")
plt.title("Histogram of Students' Scores")
plt.xticks(boints)
plt.yticks(range(0, 20, 2))
plt.show()

# Draw Frequency polygon
plt.plot(midpoints, freq, marker='o', color="red")
plt.xlabel("Scores")
plt.ylabel("Frequency")
plt.title("Frequency Polygon of Students' Scores")
plt.xticks(midpoints)
plt.yticks(range(0, 20, 2))
plt.show()

# Draw Ogive (Cumulative Frequency Curve)
x = [b[1] for b in boundaries]
y = cum_freq
plt.plot(x, y, marker='o', color="pink")
plt.xlabel("Scores")
plt.ylabel("Cumulative Frequency")
plt.title("Ogive (Cumulative Frequency Graph)")
plt.xticks(boints)
plt.yticks(range(0, N+1, 5))
plt.show()

# MEAN and VARIANCE CALCULATIONS

# Mean of raw data
mean_raw = sum(data) / N

# Mean of grouped data
mean_grouped = sum(f * m for f, m in zip(freq, midpoints)) / N

print("Mean of Raw Data:", round(mean_raw, 2))
print("Mean of Grouped Data:", round(mean_grouped, 2))

# Variance of raw data as Population
variance_raw_pop = sum((x - mean_raw) ** 2 for x in data) / N

# Variance of grouped data as Population
variance_grouped_pop = sum(f * ((m - mean_grouped) ** 2) for f, m in zip(freq, midpoints)) / N

print("Variance of Raw Data Population:", round(variance_raw_pop, 2))
print("Variance of Grouped Data Population:", round(variance_grouped_pop, 2))

# Variance of raw data as a sample
variance_raw_sample = sum((x - mean_raw) ** 2 for x in data) / (N-1)

# Variance of grouped data a sample
variance_grouped_sample = sum(f * ((m - mean_grouped) ** 2) for f, m in zip(freq, midpoints)) / (N-1)

print("\nVariance of Raw Data sample:", round(variance_raw_sample, 2))
print("Variance of Grouped Data sample:", round(variance_grouped_sample, 2))

# Standard Deviation and Coefficient of Variation
standard_raw = variance_raw_sample ** 0.5
standard_grouped = variance_grouped_sample ** 0.5

cv_raw = (standard_raw / mean_raw) * 100
cv_grouped = (standard_grouped / mean_grouped) * 100

print("\nAdditional Statistics:")
print(f"Standard Deviation (Raw Data): {standard_raw:.2f}")
print(f"Standard Deviation (Grouped Data): {standard_grouped:.2f}")
print(f"Coefficient of Variation (Raw Data %): {cv_raw:.2f}%")
print(f"Coefficient of Variation (Grouped Data %): {cv_grouped:.2f}%")