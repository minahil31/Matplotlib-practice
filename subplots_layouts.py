import matplotlib.pyplot as plt

# Creating 3 plots in one figure (1 row, 3 columns)
fig, (ax1, ax2, ax3) = plt.subplots(1, 3,figsize=(15, 5))

#sample data
months = ["Jan", "Feb", "Mar", "Apr", "May"]

temperature = [20, 25, 22, 30, 28]
sales = [120, 150, 100, 180, 200]
study_hours = [1, 2, 3, 4, 5]
marks = [35, 45, 55, 70, 85]

#plot 1: line plot

ax1.plot(months, temperature, marker="o", color="blue")

ax1.set_title("Monthly Temperature")
ax1.set_xlabel("Months")
ax1.set_ylabel("Temperature")

#plot 2: bar chart

ax2.bar(months, sales, color="orange")

ax2.set_title("Monthly Sales")
ax2.set_xlabel("Months")
ax2.set_ylabel("Sales")


#plot 3: scatter plot

ax3.scatter(study_hours, marks, color="purple")

ax3.set_title("Study Hours vs Marks")
ax3.set_xlabel("Study Hours")
ax3.set_ylabel("Marks")


#adjusting layout to prevent overlapping
plt.tight_layout()

#displaying all plots
plt.show()