import array as arr
array_num=arr.array('i',[1,3,5,3,7,9,3])
print("Original array:"+str(array_num))

print("number of occurances of the number 3 in the array: "+str(array_num.count(3)))

array_num.reverse()
print("reverse of the array is: ")
print(array_num)

for i in range(0,7):
    print(array_num[i])

for i in array_num:
    print(i)
