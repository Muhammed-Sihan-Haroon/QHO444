def display():
    print("\n --- Data Visualization ---")
    print("1. line graph")
    print("2. Marker graph")
    print("3. Bar graph")
    print("4. Pie graph")
    print("5. Hist graph")
    print("6. Exit")

def get_choice():
    return input("Enter your choice: ").strip()

def display_message(message):
    print(message)