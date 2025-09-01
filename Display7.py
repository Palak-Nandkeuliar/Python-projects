list1 = [1,2,1]
list2 = [1,2,3]

copy1 = list1.copy()
copy1.reverse()

if(copy1 == list1):
    print("palindrome")
else:
    print("Non palindrome")