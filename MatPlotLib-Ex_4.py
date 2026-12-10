import matplotlib.pyplot as plt
import random

def demo():
    st = {"line":"---",
          "colour": "g",
          "marker":"s"} # Key pair/value
    print(st["colour"])

    a = st["colour"] + st["marker"] + st["line"]
    print(a)

demo()

def demo2():
    x = random.sample(range(0,100),10)
    y = random.sample(range(0,100),10)
    plt.plot(x,y, 'gs--')
    plt.show()

demo2()