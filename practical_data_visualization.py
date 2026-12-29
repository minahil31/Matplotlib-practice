import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

#1. CREATING DATA USING NUMPY

months = np.array(["Jan", "Feb", "Mar", "Apr", "May", "Jun"])
sales = np.array([120, 150, 130, 180, 200, 220])

#2. CREATING A PANDAS DATAFRAME

data = {
    "Month": months,
    "Sales": sales,
    "Temperature": [20, 22, 21, 25, 28, 30]
}

df = pd.DataFrame(data)

print("Sales Data:")
print(df)

#3. PLOTTING DIRECTLY FROM DATAFRAME

fig, axes = plt.subplots(2, 2, figsize=(12, 8))

#plot 1: TRENDS (Line Plot)

df.plot(
    x="Month",
    y="Sales",
    kind="line",
    marker="o",
    ax=axes[0, 0],
    title="Monthly Sales Trend"
)


#plot 2: DISTRIBUTION (Histogram)

df["Sales"].plot(
    kind="hist",
    bins=5,
    ax=axes[0, 1],
    title="Sales Distribution",
    edgecolor="black"
)


#plot 3: OUTLIERS (Box Plot)

df["Sales"].plot(
    kind="box",
    ax=axes[1, 0],
    title="Sales Outliers"
)


#plot 4: PLOTTING NUMPY ARRAYS DIRECTLY

axes[1, 1].plot(
    months,
    sales,
    marker="s",
    color="purple"
)

axes[1, 1].set_title("NumPy Array Visualization")
axes[1, 1].set_xlabel("Months")
axes[1, 1].set_ylabel("Sales")


#adjusting layout
plt.tight_layout()

#displaying all plots
plt.show()