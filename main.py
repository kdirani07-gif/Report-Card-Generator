grocery = ["Pinapple", "Orange", ["Lollipop", "Bubblegum", "Candy"], "Fruit Juice"]

# Print "Orange"
print(grocery[1])

# Print "Lollipop, Bubblegum and Candy"
print(grocery[2])

# Print "Bubblegum"
print(grocery[2][1])

# Print "Fruit Juice"
print(grocery[3])

# Count the number of items inside the list
print(len(grocery))


# Find the index of "Bubblegum"
C_list = grocery[2]
index_l = grocery.index(C_list)
index_b = C_list.index("Bubblegum")
print(f"[{index_l}][{index_b}]")

# Remove the "Bubblegum"


# Sort the list