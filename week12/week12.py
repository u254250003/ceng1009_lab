################################### EXAMPLE 1 ############################################
#
# def combine_lists(list1, list2):
#     combined = list1 + list2
#     print(combined)
# combine_lists([1, 2, 3,4], ['RED', "green", "yellow"])
#
################################### EXAMPLE 2 ############################################
#
# def print_common_elements(list1, list2):
#     for element in list1:
#         if element in list2:
#             print(element)
# a = [1,2,3,4,5]
# b = [4,5,6,7,8,9]
# print_common_elements(a, b)
#
################################### EXAMPLE 3 ############################################
#
# def check_palindrome(a_list):
#     reversed_list = []
#     for elem in a_list:
#         reversed_list.insert(0,elem)
#     if a_list == reversed_list:
#         print("Palindrome")
#     else:
#         print("Not Palindrome")
#
# a = [1,2,3,2,1]
# b = [4,5,6]
# check_palindrome(a)
# check_palindrome(b)
#
################################### EXAMPLE 4 ############################################
#
# def second_largest(arr):
#     largest = max(arr)
#     second = None
#     for elem in arr:
#         if elem != largest:
#             if second == None or elem > second:
#                 second = elem
#     return second
#
# a = [10,3,8,10,2]
# print(second_largest(a))
#
################################### EXAMPLE 5 ############################################
#
# def filter_range(a_list):
#     result = []
#     for i in a_list:
#         if 10 <= i <= 50:
#             result.append(i)
#     return result
# a= [5,10,25,50,51,33,8]
# print(filter_range(a))
##########################################################################################
################################ MİDTERM ANSWERS #########################################
#
################################ QUESTİON 1 ##############################################
#
# def interleaveString(string1, string2):
#     result = ""
#     for i in range(len(string1)):
#         result += string1[i] + string2[i]
#     return result
# print(interleaveString(input("Enter the first string: "), input("Enter the second string: ")))
#
############################### QUESTİON 2 ###############################################
#
# def factorial(n):
#     result = 1
#     for i in range(1,n+1):
#         result *= i
#     return result
# def isStrong(n):
#     total = 0
#     for digit in str(n):
#         total = total + factorial(int(digit))
#     return total == n
# print(isStrong(145))
#
############################### QUESTİON 3 ##############################################
# passed = 0
# failed = 0
# total = 0
# count = 0
#
# score =int(input("Enter Score: "))
# while score != -1 :
#     if score >= 60:
#         passed += 1
#     else:
#         failed += 1
#     total = total + score
#     count = count + 1
#     score = int(input("Enter Score: "))
# print("passed : " + str(passed))
# print("failed : " + str(failed))
# if count == 0:
#     print("no scores entered")
# else:
#     print("AVERAGE:", total/count)
#
############################### QUESTİON 4 #############################################

# def modify(x,numbers):
#     x += 5
#     numbers[0] = x
#     numbers.append(x*2)
#     return x
# a =3
# list1 = [1,2,3]
# list2 = list1
# list3 = list1[:]
#
# b=modify(a,list1)
# list2[1] = a+b
# list3.append(b)
#
# print(a,b)
# print(list1)
# print(list2)
# print(list3)
#
########################################################################################