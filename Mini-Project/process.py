def get_xy_data():
    x = [0, 2, 4, 6, 8, 10]
    y = [value * 10 for value in x]

    return x, y

def get_pie_data():
    x = ["A","B","C","D"]
    size = [15, 30, 45, 10]

    return x, size

def get_hist_data():
    marks = [40,50,60,70,80,
             45,55,65,75,85]

    return marks