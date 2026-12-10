import matplotlib.pyplot as plt

def demo2():
    x = [1,2,3,4,5,6,7,8,9,10]
    plt.plot(x,[1,2,3,4,5,6,7,8,9,10], 'ro-') # red, circle
    plt.plot(x, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 'gs-')  # green, square
    plt.plot(x, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 'mp-')  # magenta, pentagons
    plt.show()

def demo3():
    x = [1, 5, 10, 2]
    y = [5, 5, 15, 30]
    plt.plot(x, y, 'ro-' )
    plt.show()

demo3()