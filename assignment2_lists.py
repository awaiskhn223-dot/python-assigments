# Q 1  Basic operations (Easy). Create a list of 5 fruits. Print the first and last fruit, add mango at the end, insert apple at index 1, then print the final list and its length.
fruits = ["banana", "orange", "pineapple", "guava", "peach"]

print(fruits[0])
print(fruits[4])

fruits.append("mango")
fruits.insert(1, "apple")

print(fruits)
print(len(fruits))





# Q  2. Sum and average (Easy). Given marks = [78, 85, 62, 90, 71], print the total, the average (2 decimal places), the highest and the lowest mark.
marks = [78, 85, 62, 90, 71]

total = 0
for i in marks:
    total += i

average = total / len(marks)

highest = -1
for i in marks:
    if i > highest:
        highest = i

lowest = marks[0]
for i in marks:
    if i < lowest:
        lowest = i

print(f"Total: {total}, Average: {average:.2f}, Highest: {highest}, Lowest: {lowest}")



#Q 3. Even and odd split (Easy). Given nums = [12, 7, 33, 40, 18, 5, 21], create two new lists, one with even numbers and one with odd numbers, and print both.
nums = [12, 7, 33, 40, 18, 5, 21]

even = []
odd = []

for i in nums:
    if i % 2 == 0:
        even.append(i)
    else:
        odd.append(i)

print(even)
print(odd)








# Q 4. Manual reverse (Medium). Reverse [1, 2, 3, 4, 5] using a loop. Do not use reverse() or [::-1].
nums = [1, 2, 3, 4, 5]

rev = []
i = len(nums) - 1

while i >= 0:
    rev.append(nums[i])
    i -= 1

print(rev)










# Q 5. Remove duplicates (Medium). Given items = [3, 5, 3, 8, 5, 9, 1, 8], make a new list with duplicates removed while keeping the original order.
items = [3, 5, 3, 8, 5, 9, 1, 8]

ans = []
seen = set()

for i in items:
    if i not in seen:
        ans.append(i)
        seen.add(i)

print(ans)











#Q 6. Second largest (Medium). Find the second largest number in [45, 12, 89, 67, 89, 23] without using sort().
nums = [45, 12, 89, 67, 89, 23]

largest = nums[0]
for i in nums:
    if i > largest:
        largest = i

second_largest = -1
for i in nums:
    if i != largest and i > second_largest:
        second_largest = i

print(f"Second largest: {second_largest}")







#Q 7. Shopping list (Medium). Start with an empty list. Keep taking item names as input until the user types done, then print the items numbered.
ans = []

while True:
    item = input("Enter item name: ")
    if item == "done":
        break
    ans.append(item)

count = 1
for item in ans:
    print(f"{count}. {item}")
    count += 1









#Q 8. Common elements (Medium). Given a = [1, 2, 3, 4, 5] and b = [4, 5, 6, 7], print a list of the elements found in both.
a = [1, 2, 3, 4, 5]
b = [4, 5, 6, 7]

set_a = set(a)
ans = []

for i in b:
    if i in set_a:
        ans.append(i)

print(ans)






# Q 9. List comprehension (Medium). Using list comprehensions only, create: 
# the squares of 1 to 10; the numbers from 1 to 50 divisible by 7; 
# and the uppercase version of ["ali", "sara", "ahmed"].

squares = [i * i for i in range(1, 11)]

divisible_by_7 = [i for i in range(1, 51) if i % 7 == 0]

names = ["ali", "sara", "ahmed"]
uppercase_names = [name.upper() for name in names]

print(squares)
print(divisible_by_7)
print(uppercase_names)







# 10. Nested list (Hard). Given students = [["Ali", 85], ["Sara", 92], ["Usman", 78], ["Ayesha", 95]],
# print each student's name and marks, then print the name of the topper and the class average.
# Output: Topper: Ayesha (95), Class average: 87.5

students = [["Ali", 85], ["Sara", 92], ["Usman", 78], ["Ayesha", 95]]

sum = 0
highest = 0
s = ""

for i in range(len(students)):
    name = students[i][0]
    marks = students[i][1]
    print(name, marks)
    sum += marks
    if highest < marks:
        s = name
        highest = marks

average = sum / len(students)
print(f"Topper: {s} ({highest}), Class average: {average}")