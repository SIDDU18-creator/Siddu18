num=[1,2,3,4,5]
for i in range(len(num)-1):
    if num[i]>num[i+1]:
        print("Not Sorted")
        break
else:
    print("Sorted in Ascending Order")