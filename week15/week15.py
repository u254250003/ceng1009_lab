# def divide(a,b):
#     try:
#         print("program is starting!")
#         result = a/b
#         print("result is",result)
#     except ZeroDivisionError:
#         print("Cannot divide by zero")
#     print("program is finished!")
#
# divide(10,4)
# divide(5,0)
from week4.week4_3 import number


# def readposint():
#     number = None
#     while number == None:
#         try:
#             inputted_num = int(input("Enter Possitive number: "))
#             if inputted_num <= 0:
#                 print("please enter valid positive number")
#             else:
#                 number = inputted_num
#         except ValueError:
#                 print("please enter valid positive number")
#     return number
# print(readposint())

# def calculate(text):
#     parts = text.split(" ")
#     if len(parts) != 3 :
#         return "hatalı ifade"
#     numA = None
#     numB = None
#     try:
#         numA = float(parts[0])
#         numB = float(parts[2])
#     except ValueError:
#         return "Sayı Değil"
#
#     op = parts[1]
#     if op not in ["+","-","*","/"]:
#         return "Bilinmeyen işlem"
#     if op == "+":
#         return numA + numB
#     elif op == "-":
#         return numA - numB
#     elif op == "*":
#         return numA * numB
#     else:
#         try:
#             return numA / numB
#         except ZeroDivisionError:
#             return "Sıfıra bölünemez"
#
# while True:
#     command = input("işlem (çıkmak için q):")
#     if command == "q":
#       break
#     print(calculate(command))

# def process(data,index):
#     try:
#         value = data[index]
#         result = 100/value
#     except IndexError:
#         print("Geçersiz indeks")
#     except ZeroDivisionError:
#         print("Sıfıra Bölme")
#     finally:
#         print("İşlem tamam")
# nums = [4,0,5]
# process(nums,0)
# process(nums,1)
# process(nums,7)

# prices = {"elma":10,"Muz":15,"Armut":20}
# cart = {"elma": "3", "Muz":"iki","kiraz":"2","Armut":"1" }
# def totalCost(prices,cart):
#     total_cost = 0
#     for k,v in cart.items():
#         try:
#             total_cost +=int(v) * prices[k]
#         except ValueError:
#             print("skipping", k, "as",v,"is not a number")
#         except KeyError:
#             print("skipping", k, "as it doesnt exist")
#     return total_cost
# print("Total cost:", totalCost(prices,cart))