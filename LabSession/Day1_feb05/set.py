


print("\nFirst we create two sets")
a = {1,2,3,4}
b = {3,4,5,6}
print("Set A:",a)
print("Set B:",b)


print("\nNow we add one element into Set A using add()")
a.add(10)
print("After adding 10:",a)


print("\nNow we see how clear() works (it removes everything)")
temp = {1,2,3}
print("Before clear:",temp)
temp.clear()
print("After clear:",temp)


print("\nLet’s copy a set using copy()")
c = a.copy()
print("Copied Set:",c)


print("\nNow difference → Elements present in A but not in B")
print("Using function:",a.difference(b))
print("Using operator:",a - b)


print("\nNow difference_update → It removes common elements from original set")
x = {1,2,3,4}
y = {3,4}
x.difference_update(y)
print("After difference_update:",x)


print("\nNow discard → Safe remove (no error if element not found)")
a.discard(100)
print("After discard attempt:",a)


print("\nNow remove → Removes element but gives error if element not present")
a.remove(10)
print("After removing 10:",a)


print("\nNow pop → Removes random element")
p = a.pop()
print("Random removed element:",p)
print("Set now:",a)


print("\nNow intersection → Common elements between sets")
print("Using function:",a.intersection(b))
print("Using operator:",a & b)


print("\nNow intersection_update → Keeps only common elements in original set")
x = {1,2,3,4}
y = {3,4,5}
x.intersection_update(y)
print("After intersection_update:",x)


print("\nCheck if two sets have nothing in common using isdisjoint()")
print(a.isdisjoint({100,200}))


print("\nCheck subset → Are all elements of one set inside another?")
print({1,2}.issubset({1,2,3}))
print({1,2} <= {1,2,3})


print("\nStrict subset (<) → True only if second set is bigger")
print({1,2} < {1,2,3})


print("\nCheck superset → Does set contain all elements of another set?")
print({1,2,3} >= {1,2})


print("\nStrict superset (>) → True only if first set is bigger")
print({1,2,3} > {1,2})


print("\nNow symmetric difference → Elements present in only one set")
print("Using function:",a.symmetric_difference(b))
print("Using operator:",a ^ b)


print("\nNow symmetric_difference_update → Updates original set")
x = {1,2,3}
y = {3,4,5}
x.symmetric_difference_update(y)
print("After update:",x)


print("\nNow union → Combine all unique elements")
print("Using function:",a.union(b))
print("Using operator:",a | b)


print("\nNow update → Add elements of another set into original set")
x = {1,2}
y = {3,4}
x.update(y)
print("After update:",x)


print("\nNow converting list to set (to remove duplicates)")
lst = [1,2,2,3,3,4]
print("List:",lst)
print("Set:",set(lst))


print("\nFinally, let’s iterate through set elements")
for i in a:
    print(i)
