list1=[1,2,3,4,5]
list2=[6,7,8,9,10]
print("Before adding list to another list:")
print("list 1:",list1)
print("list 2:",list2)
print("After adding list2 to list1:")
list1.extend(list2)
print("List 1:",list1)
print("After adding list1 to list2:")
list2.extend(list1)
print("List 2:",list2)