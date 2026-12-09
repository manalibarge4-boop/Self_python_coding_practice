
# Program: Dictionary Frequency Counter
# Concept: Python Dictionary, Loops, Functions and String Handling

# Function to count the frequency of elements
def count_frequency(items):

    # Creating an empty dictionary
    frequency = {}

    # Traversing each element in the list
    for item in items:

        # Checking whether the element already exists
        if item in frequency:

            # Increasing its count by 1
            frequency[item] += 1

        else:

            # Adding a new element with count 1
            frequency[item] = 1

    # Returning the frequency dictionary
    return frequency


# Function to display the frequency of elements
def display_frequency(frequency):

    print("\n----- ELEMENT FREQUENCY -----")

    # Traversing dictionary items
    for item, count in frequency.items():

        print(item, ":", count)


# Function to find the most frequent element
def find_most_frequent(frequency):

    # Finding the element with maximum frequency
    maximum = max(frequency.values())

    print("\n----- MOST FREQUENT ELEMENT -----")

    for item, count in frequency.items():

        if count == maximum:

            print(item, "appears", count, "times")


# Function to find the least frequent element
def find_least_frequent(frequency):

    # Finding the element with minimum frequency
    minimum = min(frequency.values())

    print("\n----- LEAST FREQUENT ELEMENT -----")

    for item, count in frequency.items():

        if count == minimum:

            print(item, "appears", count, "time(s)")


# Function to search for a particular element
def search_element(frequency, search_item):

    print("\n----- SEARCH RESULT -----")

    if search_item in frequency:

        print(search_item, "appears",
              frequency[search_item], "times")

    else:

        print(search_item, "was not found in the list.")


# Main program
print("======================================")
print("       DICTIONARY FREQUENCY COUNTER")
print("======================================")

# Taking input from the user
user_input = input("Enter elements separated by spaces: ")

# Converting input into a list
items = user_input.split()

# Checking whether the list is empty
if len(items) == 0:

    print("Please enter at least one element.")

else:

    # Calling the frequency counting function
    frequency = count_frequency(items)

    # Displaying all element frequencies
    display_frequency(frequency)

    # Finding the most frequent element
    find_most_frequent(frequency)

    # Finding the least frequent element
    find_least_frequent(frequency)

    # Taking an element to search
    search_item = input("\nEnter an element to search: ")

    # Calling the search function
    search_element(frequency, search_item)

    print("\nProgram executed successfully!")
