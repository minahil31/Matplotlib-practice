import matplotlib.pyplot as plt

#sample data

months = ["Jan","Feb","Mar","Apr","May"]
sales = [100,180,120,200,150]

#creating figures and axes
fig, ax = plt.subplots()

#creating line plot
ax.plot(months, sales)

#adding title and labels
ax.set_title("Monthly Sales Report")#gives title to the graph
ax.set_xlabel("Months")#along x axis
ax.set_ylabel("Sales")#along y axis

plt.show()

#legend()
#A legend tells us what each line, bar, or data series represents, useful when graph contains mutiple datasets

laptop_sales = [120, 150, 100, 180, 200]
mobile_sales = [90, 110, 130, 160, 170]

#creating figure and axes
fig2, ax2 = plt.subplots()

#creating two line plots
ax2.plot(months, laptop_sales, label="Laptop Sales")
ax2.plot(months, mobile_sales, label="Mobile Sales")

#adding legend
ax2.legend()

#adding title and labels
ax2.set_title("Monthly Product Sales")
ax2.set_xlabel("Months")
ax2.set_ylabel("Sales")

#displaying the graph
plt.show()

#creating figure and axes
fig3, ax3 = plt.subplots(figsize=(10, 5))

#creating two line plots with colors, markers and line styles
ax3.plot(
    months, laptop_sales,
    color="blue",
    marker="o",
    linestyle="--",
    markersize=8,
    label="Laptop Sales"
)

ax3.plot(
    months, mobile_sales,
    color="orange",
    marker="s",
    linestyle="-",
    markersize=8,
    label="Mobile Sales"
)

#adding title and axis labels
ax3.set_title("Monthly Product Sales")
ax3.set_xlabel("Months")
ax3.set_ylabel("Sales")

#adding legend
ax3.legend()

#adding grid lines
ax3.grid(True)

#setting axis limits
ax3.set_ylim(0, 250)

#displaying the graph
plt.show()