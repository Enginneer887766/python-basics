# Color Picker Simulator
# Picks a random color from a predefined list

from random import randrange

def get_random_color():
    # TODO: Return a random color from the list
    colors = ["Red", "Green", "Blue", "Yellow", "Purple", "Orange"]
    print(colors[randrange(5)])
    pass

def main():
    print("Random Color Picker")

    while True:
        input("Press Enter to pick a color (or Ctrl+C to quit)...")
        # Call the random color function and display the result
        print(get_random_color())
if __name__ == "__main__":
    main()
