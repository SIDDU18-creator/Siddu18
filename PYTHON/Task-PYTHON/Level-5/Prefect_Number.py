num=int(input("Enter a number:"))
prefect=0
for i in range(1,num):
    if num%i==0:
        prefect+=i
if prefect==num:
    print(num,"is prefect Number")
else:
    print(num,"is not a prefect Number")