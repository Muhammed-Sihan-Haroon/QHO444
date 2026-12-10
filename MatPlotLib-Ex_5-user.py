import matplotlib.pyplot as plt

def coordinates():
    x = float(input("Please enter the x coordinate: "))
    y = float(input("Please enter the y coordinate: "))

    return x,y

def path():
    print("Retrieving Path....! ")
    x_values = []
    y_values = []

    for i in range(3):
        data = coordinates()
        x_values.append(data[0])
        y_values.append(data[1])

    return [x_values, y_values]

def run():
    values = path()
    plt.plot(values[0],values[1],'ro--')
    plt.xlabel('x coordinate')
    plt.ylabel('y coordinate')
    plt.show()

run()