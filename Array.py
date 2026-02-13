import array as arr
array1 = arr.array('i', [1,2,3,3,4,3,5,6])
print("Original array:", array1)
print("Number of occurences of 3 in the array is:", array1.count(3))
array1.reverse()
print("Reversed array is:", array1)
array1.append(8)
print("Array after appending 8 is:", array1)
print("Element at the 4th position is:", array1[3])