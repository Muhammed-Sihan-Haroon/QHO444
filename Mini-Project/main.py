from random import choice

import process
import tui
import visual

def main():
    x, y = process.get_xy_data()
    x, size = process.get_pie_data()
    marks = process.get_hist_data()

    while True:
        tui.display()
        choice = tui.get_choice()

        if choice == "1":
            visual.line_chart(x,y)

        elif choice == "2":
            visual.marker_chart(x,y)

        elif choice == "3":
            visual.bar_chart(x,y)

        elif choice == "4":
            visual.pie_chart(x,size)

        elif choice == "5":
            visual.hist_chart(marks)

        elif choice == "6":
            tui.display_message("Program closed")
            break

        else:
            tui.display_message("Invalid choice")

if __name__ == "__main__":
    main()