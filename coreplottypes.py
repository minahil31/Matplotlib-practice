#different types of graphs:
#line plot: show trends amd changes
#bar chart: compares different categories
#scatter plot: shoes relationship between 2 variables
#histogram: show data dustribution
#box plot: understand outliers
#pie chart : show proportions n percentages

import matplotlib.pyplot as plt
fig1, ax1 = plt.subplots()

#sample data
days = [1,2,3,4,5]
temperature = [10,11,18,9,15]

ax1.plot(days,temperature)
plt.show()

#adding title and axis labels
ax1.set_title("weekly temperature record")
ax1.set_xlabel("Days")
ax1.set_ylabel("Tempearture")

#marker highloights individual dataplots
ax1.plot(days, temperature, marker="o")

#changing the line color
ax1.plot(days, temperature, color="red")#line color changed to red

#changing line style
ax1.plot(days, temperature, linestyle="--")

#bar chart

#crreating a new figure and axes
fig2, ax2 = plt.subplots()

#sample data for bar chart visualization
students = ["Ali", "Sara", "Ahmed", "Ayesha", "Zain"]
marks = [75, 90, 60, 85, 70]

ax2.bar(students, marks)

#adding labekls
# Adding title and labels
ax2.set_title("Students Marks Comparison")
ax2.set_xlabel("Students")
ax2.set_ylabel("Marks")

plt.show()

#for horizontal bar chart we use barh()

#scatter plot
fig3, ax3 = plt.subplots()
#sample data
study_hours = [1, 2, 3, 4, 5]
marks = [40, 50, 60, 75, 90]

ax3.scatter(study_hours, marks, color="purple", s=80, marker="o")

ax3.set_title("Study Hours vs Exam Marks")
ax3.set_xlabel("Study Hours")
ax3.set_ylabel("Exam Marks")

plt.show()

#histogram
fig4, ax4 = plt.subplots()
#sample data
marks = [45, 50, 55, 60, 62, 65, 67, 68, 70, 72, 73, 75, 78, 80, 82, 85, 88, 90, 92, 95]

#creating histogram
ax4.hist(marks, bins=5, color="skyblue", edgecolor="black")

#adding titles and labels
ax4.set_title("Distribution of Students Marks")
ax4.set_xlabel("Marks")
ax4.set_ylabel("Number of Students")

plt.show()

#boxplot
fig5, ax5 = plt.subplots()

#sample data
numbers=[45, 50, 55, 60, 65, 70, 75, 80, 85, 95, 150]

ax5.boxplot(numbers, patch_artist = True, boxprops =dict(facecoloer = "lightblue"))

ax5.set_title("number distribution")
ax5.set_ylabel("Numbers")

plt.show()

#pie chart
fig6, ax6 = plt.subplots()

#sample data
subjects = ["Python", "Mathematics", "Databases", "Other"]
study_hours = [4, 3, 2, 1]

#creating pie chart
ax6.pie(study_hours, labels=subjects, autopct="%1.1f%%", startangle=90)

#adding title
ax6.set_title("Study time distribution")

plt.show()
