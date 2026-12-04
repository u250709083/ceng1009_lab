######### EXAMPLE 1 ###########

# def list_sum(a, b):
#     list3=[]
#     list3.extend(list1)
#     list3.extend(list2)
#     return list3
#
# list1 = [1, 2, 3, 4]
# list2 = ["Red", "Green", "Black"]
# print(list_sum(list1, list2))





########### EXAMPLE 2 ############

# def common_elements(list1, list2):
#     for elem in list1:
#         if elem in list2:
#             print(elem)
#
#
# list_a = [1, 2, 3, 4, 5]
# list_b = [3, 4, 5, 6, 7]
# common_elements(list_a, list_b)




########### EXAMPLE 3 ##########

# def check_palindrome(a_list):
#     reversed_list = []
#     for elem in a_list:
#         reversed_list.insert(0, elem)
#     if a_list == reversed_list:
#         print("Palindrome")
#     else:
#         print("Not Palindrome")
#
# a=[1,2,3,2,1]
# b=[4,5,6]
# check_palindrome(a)
# check_palindrome(b)



########## EXAMPLE 4 ##########

# def second_largest(arr):
#     largest= max(arr)
#     second = None
#     for i in arr:
#         if i != largest:
#             if second == None or i > second :
#                 second = i
#
#     return second
#
# a= [10, 3, 8, 10, 2]
# print(second_largest(a))


######### EXAMPLE 5 ##########

# def filter_range(list):
#     liste0=[]
#     for i in list:
#         if 10<=i<=50:
#             liste0.append(i)
#     return liste0
#
# a=[50,158,2,87,152,10,16]
# print(filter_range(a))








######### EXAM 1 ########

# def interleaveStrings(s1, s2):
#     str=""
#     a=len(s1)
#     for i in range(a):
#         str=str+s1[i]+s2[i]
#     return str
#
# print(interleaveStrings("CAT", "DOG"))




######### EXAM 2 ########

# def factorial(n):
#     result=1
#     for i in range(1,n+1):
#         result=result*i
#     return result
#
#
# def isStrong(n):
#     total=0
#     for digit in str(n):
#         total=total + factorial(int(digit))
#     return total == n
#
# print(isStrong(145))



######### EXAM 3 ##########

# passed=0
# failed=0
# total=0
# count=0
#
# score=int(input("Enter score:"))
# while score != -1:
#     if score >=60:
#         passed+=1
#     else:
#         failed+=1
#     total = total+score
#     count+=1
#     score=int(input("Enter score:"))
#
# print("Passed:",passed)
# print("Failed:",failed)
# if count == 0:
#     print("No score entered")
# else:
#     print("Average score:",total/count)




######### EXAM 4 #########
#
# def modify(x, numbers):
#     x += 5
#     numbers[0] = x
#     numbers.append(x * 2)
#     return x
# a = 3
# list1 = [1, 2, 3]
# list2 = list1
# list3 = list1[:]
# b = modify(a, list1)
# list2[1] = a + b
# list3.append(b)
# print(a, b)
# print(list1)
# print(list2)
# print(list3)





