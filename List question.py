#1.create a list with 5 friends and ask a user friend name and add name in friend list , and print the list   after that  ask user to most 
# important friend and add that friend at user choice  

# friends=["Rahul" ,"Aman","priya","Neha","riya"]
# name= input("Enter a friend's name:")
# friends.append(name)

# print("updated friend list:",friends)

# important_friend = input("Enter your most important friends: ")
# Position = int (input("enter the position to add this friend:"))

# friends.insert(Position , important_friend)

# print("final friends list:",friends)

#2.create a list of 10 number and print the list
# numbers=[1,2,3,4,5,6,7,8,9,10] 
# print("list of numbers:",numbers)

#3.create a list[1,10,100,3,6,8] and add 59 on 3 location after that append 5 and print list and length of list
# numbers=[1,10,100,3,6,8]

# numbers.insert(3,59)

# numbers.append(5) 
# print("list:",numbers)
# print("length of list: ",len(numbers))

#4.find all of words in a list of string that are less than 4 letters
# words=["cat","apple","dog","sun","house","pen"]

# for word in words:
#     if len (word)<4:
#         print(word)

#5.Give numbers= range(20),produce a list containing  the word"even' if a number in even and the word'odd' if the numbers is odd.result
#would look like 'odd','even'
# numbers=range(20)

# result = []

# for num in numbers:
#     if num%2 == 0:
#         result.append("even")
#     else:
#         result.append("odd")
# print(result)            

#6.Find all the numbers from 1-1000 that are divisible by 7
# numbers =[]
# for i in range(1,1001):
#     if i % 7 == 0:
#         numbers.append(i)

# print(numbers)         
 
#7.count the no. of spaces  in string
# text = input("Enter a string:")
# count = 0

# for ch in text:
 
#     if ch ==" ":
#      count += 1
# print("Numbers of spaces:",count)    

#8.Find the common numbers in two lists (withoout using a tuple or set) list_a = 1,2,3,4 , list_b = 2,3,4,5
# list_a = [1,2,3,4]
# List_b = [2,3,4,5]

# common = []

# for num in 'list_a':
#     if num in 'list_b':
#        common.append(num)

# print("common numbers:",common)        
