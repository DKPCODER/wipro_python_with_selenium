empty_list=[]
empty_list.append(1)
empty_list.append("ram")
empty_list.append(0.001)

for i in range(len(empty_list)):
    print(empty_list[i])

empty_list[1]=2
print(empty_list[1])
empty_list.insert(3,"kahani")
print(empty_list[3])
empty_list.pop()
print(empty_list)
# Initial List (must not be empty otherwise index error)
empty_list=[0,1,2,3]


# Step 1
# Replace value at index 1
# Old list -> [0,1,2,3]
# New list -> [0,2,2,3]
empty_list[1]=2
print(empty_list[1])      # Output -> 2


# Step 2
# Insert "kahani" at index 3
# List -> [0,2,2,'kahani',3]
empty_list.insert(3,"kahani")
print(empty_list[3])      # Output -> kahani


# Step 3
# Remove last element using pop()
# Removes 3
# List -> [0,2,2,'kahani']
empty_list.pop()
print(empty_list)


# Step 4
# Remove by value
# Removes first occurrence of "kahani"
# Final List -> [0,2,2]
empty_list.remove("kahani")
print(empty_list)


a = [5,8,1,7,3,9,2,6,4,0,11]

a[3:10] = sorted(a[3:10])

print(a)
print(a[1:8])
print(a[5:])
print(a[:5])

even_number=[2,4,6,8]
a.extend(even_number)
print(a)

a = [5,8,1,7,3,9,2,6,4,0,11]



a[5:10] = sorted(a[5:10])



print(a)
print(a[:])