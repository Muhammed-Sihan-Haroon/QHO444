import matplotlib.pyplot as plt

def line_chart(x, y):
    plt.figure()
    plt.title('Line Chart')
    plt.xlabel('x values')
    plt.ylabel('y values')
    plt.plot(x, y)
    plt.show()

def marker_chart(x, y):
    plt.figure()
    plt.title('Marker Chart')
    plt.xlabel('x values')
    plt.ylabel('y values')
    plt.plot(x, y, "o")
    plt.show()

def bar_chart(x, y):
    plt.figure()
    plt.title('Bar Chart')
    plt.xlabel('x values')
    plt.ylabel('y values')
    plt.bar(x,y)
    plt.show()

def pie_chart(x, size):
    plt.figure()
    plt.title('Pie Chart')
    plt.pie(size, labels=x, autopct="%1.1f%%")
    plt.show()

def hist_chart(x):
    plt.figure()
    plt.title('Histogram')
    plt.xlabel('Marks')
    plt.ylabel('Frequency')

    plt.hist(x, bins=[0,20,40,60,80,100],
             edgecolor="black")
    plt.show()