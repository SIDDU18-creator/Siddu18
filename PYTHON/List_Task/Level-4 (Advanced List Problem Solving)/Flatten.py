num=[1,[2,3],[4,[5,6]],7]
result=[]
def flatten(num):
    for i in num:
        if isinstance(i,list):
            flatten(i)
        else:
            result.append(i)
flatten(num)
print(result)