#first we need to install matplotlib
#matplotlib is used for creating graphs and visualizing data
#figure vs axes:
#figure: the entire canvas to create our graphs
#axes: the actual area inside the figure where graph is plotted

import matplotlib.pyplot as plt

#creating figure and axes
fig, ax = plt.subplots()

#creating data
days = [1,2,3,4,5]
temperature = [10,17,15,18,11]

#creating a line plot
ax.plot(days, temperature)#only plots, not shows

#showing the graph
plt.show()

#saving the figure
plt.savefig("temperature.png")

