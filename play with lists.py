# create a list
L = [10, 20, 30, 40, 50]

count = 0

# Finding the sum
for i in L:
    count += i

# divide the total elements by number of elements
avg = count / len(L)

print("Sum =", count)
print("Average =", avg)

# Sorting the elements of the list
L.sort()

# printing the first element
print("Smallest element is:", L[0])

# printing the last element
print("Largest element is:", L[-1])
