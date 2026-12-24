# Q 1  Basic operations (Easy). Create a list of 5 fruits. Print the first and last fruit, add mango at the end, insert apple at index 1, then print the final list and its length.
fruits = ["banana", "orange", "pineapple", "guava", "peach"]

print(fruits[0])
print(fruits[4])

fruits.append("mango")
fruits.insert(1, "apple")

print(fruits)
print(len(fruits))