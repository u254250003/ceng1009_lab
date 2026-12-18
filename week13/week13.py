# ages = {"Ayşe" : 20,"Can":19,"Zeynep":21}
# empty = {}
# print(ages)
# print(len(ages))
# print(ages["Ayşe"])
# for key in ages.keys():
#     print(key)
# for value in ages.values():
#     print(value)
# for key, value in ages.items():
#     print(key, value)
# print(ages["Can"])
#
# ages["Mehmet"] =38
# ages[0] = "Onur"
#
# for key, value in ages.items():
#     print(key, value)
from week4.week4_6 import pirate


# def letterTable(text):
#     alphabet = "abcdefghijklmnoprstuvwxyz"
#     count ={}
#     for ch in text.lower():
#         if ch in alphabet:
#             if ch in count:
#                 count[ch] += 1
#             else:
#                 count[ch] = 1
#     for letter in sorted(count):
#         print(letter, count[letter])
# sentence = input("Enter a sentence: ")
# letterTable(sentence)

# def add_fruit(inventory,fruit,quantity):
#     if fruit in inventory:
#         inventory[fruit]+=quantity
#     else:
#         inventory[fruit]=quantity
# new_inventory={}
# add_fruit(new_inventory,"strawberries",10)
# print("strawberries" in new_inventory)
# print(new_inventory)
# add_fruit(new_inventory,"strawberries",25)
# print("strawberries" in new_inventory)
# print(new_inventory)
# add_fruit(new_inventory,"bananas",0)
# for key,value in new_inventory.items():
#     print(key,value)

# def translator():
#     pirate = {"sir":"matey","hotel":"fleabag inn","student":"swabbie","boy":"matey","madam":"proud beauty","profesor":"foul blaggart","hello":"avast","students":"swabbies"}
#     result = []
#     for word in sentence.split():
#         if word in pirate:
#             result.append(pirate[word])
#         else:
#             result.append(word)
#     return " ".join(result)
# print(translator("hello there students"))

grades = {"Ayşe": [85,92,78], "Mehmet": [55,61,48], "Zeynep": [90,88,95],"Can":[70,65.80]}
def avarage(grades):
    total = 0
    for grade in grades:
        total += grades[grade]
    return total/len(grades)
def getgrade(mark):
    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "F"
def reportgrades(grades):
    for name in grades:
        avg = avarage(grades[name])
        print(name,round(avg,1),getgrade(avg))
def topstudents(grades):
    best = None
    for name in grades:
        if best is None or getgrade(grades[name]) > getgrade(best):
            best = name
    return best

