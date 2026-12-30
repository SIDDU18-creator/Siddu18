numbers=[1,2,3,4,5]
key=int(input("Enter key value:"))
if key>len(numbers):
    print("Please Enter valid value that should be below ",len(numbers))
else:
    numbers=numbers[-key:]+numbers[:-key]
print(numbers)