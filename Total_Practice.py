"""Practiceset_2"""
# a=10
# b=20
# print(a+b)

# print(19%2)

# a=int(input("RADHE RADHE"))
# print(type(a))

# a=34
# b=48
# print(a>b)

# a=int(int(input("Enter number 1:")))
# b=int(int(input("Enter number 2:")))
# print((a+b)/2)

# a=int(int(input("Enter number 1:")))
# print(a*a)

""""Practiceset_3"""
# a=int(input("Write Radhe Radhe\n"))
# print(f"Radhe Radhe {a}")

# name="Radhe"
# date="05/09/25"
# print(f"Dear {name},\nYou are KRISHAN'S BELOVED,\ntill {date}")

# a="Jai Jai Radha Vallabh Shree Harivansh\nJai Jai Shree Vrindavan Shree Vanchand"
# print(a.find("  "))
# print(a.replace("Shree","Guru "))
# print(a.replace("Shree","Hitt "))
# print(a.replace("Shree","Jiwan "))

# A="Jai Jai Shree Radhe Shyam....\nJAI JAI SHREE RADHE SHYAM..\nJai Jai Shree Radhe Shyam..."
# print(A)

"""Practiceset_4"""
# l=[]
# a=int(input("Write:"))
# l.append(a)
# a=int(input("Write:"))
# l.append(a)
# a=int(input("Write:"))
# l.append(a)
# a=int(input("Write:"))
# l.append(a)
# a=int(input("Write:"))
# l.append(a)
# print(l)

# l=[]
# a=int(input("Write:"))
# l.append(a)
# a=int(input("Write:"))
# l.append(a)
# a=int(input("Write:"))
# l.append(a)
# a=int(input("Write:"))
# l.append(a)
# a=int(input("Write:"))
# l.append(a)
# l.sort()
# print(l)

# tupple=(1,3,5,2)
# print(tupple)

# lis=[2,4,6,8]
# print(sum(lis))

# l=(1,0,0,2,0,30,0,0)
# print(l.count(0))

"""Practiceset_5"""
# d={
#     "sda":"always",
#     "palan":"take_care"
# }
# print(d.items())

# s=set()
# a=int(input("Enter Number:"))
# s.add(a)
# a=int(input("Enter Number:"))
# s.add(a)
# a=int(input("Enter Number:"))
# s.add(a)
# a=int(input("Enter Number:"))
# s.add(a)
# print(s)

# s=(18,"18")
# print(s)

# s={}
# print(type(s))

# d={}
# a=input("Name:")
# b=input("language:")
# d.update({a:b})
# a=input("Name:")
# b=input("language:")
# d.update({a:b})
# a=input("Name:")
# b=input("language:")
# d.update({a:b})
# a=input("Name:")
# b=input("language:")
# d.update({a:b})
# print(d.items())

# s=set()
# s.add(20)
# s.add("20")
# s.add(20.0)
# print(s)

# s={6:7,7:8,8:9,1:"Harry",2:[1,2]}#error can't store list in directory
# s.update({2:[3,5]})
# print(s)

"""Practiceset_6"""
# a=int(input("Write Number:"))
# b=int(input("Write Number:"))
# c=int(input("Write Number:"))
# d=int(input("Write Number:"))
# if(a>b and a>c and a>d):
#     print(a," Is greatest")
# elif(b>a and b>c and b>d):
#     print(b," is greater")
# elif(c>b and c>a and c>d):
#     print(c," is greater")
# else:
#     print(d," is greatest one")

# a=int(input("Marks:"))
# b=int(input("Marks:"))
# c=int(input("Marks:"))
# total=int(((a+b+c)/300)*100)
# if(a>33 and b>33 and c>33 and total>40):
#     print("Pass")
# else:
#     print("Better Luck Next time...")
# print(total)    

# m="lot of money"
# x="Buy Now"
# a=input("Message:")
# if(m or x in a):
#     print("Spam Message..Be aware..")
# else:
#     print("Message...")

# name="Radha Vallabh Shree Harivansh"
# a=True
# if(len(name)>10):
#     print(a)
# else:
#     a=False
#     print(a)

# list=["radha","madhav"]
# x=input("name:")
# if(x in list):
#     print(True)
# else:
#     print(False)

# a=int(input("Marks:"))
# b=int(input("Marks:"))
# c=int(input("Marks:"))
# d=int(input("Marks:"))
# total=int(((a+b+c+d)/400)*100)
# if(total in range(90,100)):
#     print("Excellent")
# elif(total in range(80,90)):
#     print("A")
# elif(total in range(70,80)):
#     print("B")
# print(total)

# name="Radha"
# post="Jai Jai radha vallabh shree harivansh"
# if(name.lower() in post.lower()):
#     print(f"Yes it is about {name}")
# else:
#     print("No just say radhe radhe")

"""Practiceset_7"""
# n=1
# while n<=50:
#     print(n)
#     n=n+1

# n=8
# for i in range(1,11):
#     print(8*i)

# l=["Radha","Radhika","Radhavallabh","ShreeKrishan"]
# for i in l:
#     if(i.lower().startswith("r")):
#         print(f"Jai Shree {i}")
#     else:
#         print("Radhe Radhe")

# n=1
# while n!=11:
#     print(8*n)
#     n=n+1

# n=19
# for i in range(2,int(n/2)+1):
#     if(n%i==0):
#         print(f"{n} is not a prime no.")
#         break
        
# else:
#     print("It is a prime no.")

# sum=0
# for i in range(1,10):
#     sum+=i
# print(sum)    

# for i in range(1,11):
#  print(8*(11-i))
# print("Radhe Radhe") 

# n=5
# for i in range(1,n+1):
#   print(" "* (n-i),end="")
#   print("*"* (2*i-1),end="")
#   print("")

"""n=5
for i in range(1,n+1):
  print("*"* i,end="")
  print("")

x=1
for i in range(5,0,-1):
  print("*"* i,end="")
  print("")"""

# n=5
# for i in range(1,n+1):
#     if(i==1 or i==n):
#         print("*"* n,end="")
#     else:
#         print("*",end="")
#         print(" "* (n-2),end="")
#         print("*",end="")
#     print("")    


# n=5
# for i in range(1,n+1):
#     print(" "* (n-i),end="")
#     print("*"* (2*i-1),end="")
#     print("")


# n=5
# for i in range(1,n+1):
#     print("*"*i,end=" ")
#     print("")


# n=4
# for i in range(1,n+1):
#     if(i==1 or i==n):
#      print("*"*n,end="")
#     else:
#      print("*",end="")
#      print(" "*(n-2),end="")
#      print("*",end="")
#     print("")

# def greater(a,b,c):
#     if(a>b and a>c):
#         print(f"{a} is greater")
#     elif(b>a and b>c):
#         print(f"{b} is greater")
#     else:
#         print(f"{c} is greater")
    
# a=int(input("Write NUmber:"))
# b=int(input("Write NUmber:"))
# c=int(input("Write NUmber:"))
# greater(a,b,c)

# def cel(c):
#     f=c*9/5+32#5*(f-32)/9 for vice versa
#     print("Temperature in Fahrenheit ",f)
# c=float(input("Temperature in Celsius is "))
# cel(c)

# def convert(km):
#     ms=km*5/18
#     print("Speed in m/s is ",ms)
# k=float(input("Speed in km/s is "))
# convert(k)

# print("a")
# print("b")
# print("c",end="")#it means no new line end is blank
# print("d",end="")

# def sum(n):
#     if(n==1):#Base Condition:
#         return 1
#     else:
#      return n+sum(n-1)
    
# s=sum(5)
# print(s)

# def star(n):
#     for i in (range(1,n+1)):
#         print("*"*(n-i+1),end="")
#         print(" "*i,end="")
#         print("")
# star(5)

##USing Recursion: 
# def starR(n):
#     if(n==0):
#         return
#     print("*"*n)
#     starR(n-1)
# starR(4)

##TO convert inches to cm [*By 2.54]

# def lis(l,word):
#     n=[]
#     for item in l:
#      if not(item == word ):
#       n.append(item.strip(word))

#     return n
# l=["Mohan","Sohan","akhil"]
# print(lis(l,"Sohan"))
    
# def table(n):
#     for i in range(1,11):
#         print(n*i)
# print(table(8))


##################################
# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))
# print(f"Sum: {a + b}, Floor Division: {a // b}, Modulus: {a % b}, Is {a} >= {b}? {a >= b}")

# a="Jai Jai Shree Radhe....Shyam"
# print(a.upper())
# print(a.capitalize())
# print(a.lower())
# print(a.lower().startswith("jai"))
# print(a.replace(" ","_"))
# print(a[:-3])

# lis=[2,4,6]
# tup=("Green","Red","Yellow")
# newlis=[i*2 for i in lis]
# print(lis,tup,newlis)
# lis.append(8)
# print(lis,tup,newlis)
# print("red" in tup)

# profile={
#     "NIkhil":65,
#     "Akhil":64,
#     "Rakhil":63
# }
# profile.update({"Sikhil":62})
# print(profile)
# s=set()
# s.add(profile.values())
# print(64 in s)

# for i in range(30):
#     if(i%2==0):
#         print(f"{i} even")
#     else:
#         print(f"{i} odd")

# x=int(input("Write number"))
# if(x<=0):
#     print("Integer")
# if(x%2==0):
#     print("EVen")
# elif(x%3==0 and x%5==0):
#     print("DIvisible by both 3&5")

# def fib(n):
#     if n <= 1:
#         return n
#     else:
#         return fib(n-1)+ fib(n-2)  # Bug here
# a=fib(5)
# print(a)


"""Practiceset 9"""
# with open("first.txt") as f:
#     print("jai" in f.read().lower())

##Play a game : take input from and if the input is greater than hiscore file then update file using write
# x=int(input("Write Number:"))
# #Fetch the high score
# f=open("writable.txt")
# hiscore=f.read()
# if(hiscore!=""):
#       hiscore=int(hiscore)
# else:
#       hiscore=0

# print(f"Your Score {x}")
# #update the highscore
# if(x<hiscore):
#       print("Less than hiscore")
# else:
#      fw=open("writable.txt","w")
#      fw.write(str(x))
#      fw.close()
#      print("You break the high score.....")

##Write a program to print the table from 2 to 20 in different files and save the files in a folder named 13yearold.
# def tables(n):
#   table=""
#   for i in range(1,11):
#     table +=f"{n} X {i} = {n*i}\n"##Store the table in the string
#   with open(f"Tables/table{n}.txt","w") as f:
#      f.write(table)

# for i in range(2,21):
#    tables(i)

#Replace the word in file with new word
# word="harei"
# with open("first.txt") as fr:
#     cont=fr.read()
# new=cont.replace(word,"hare")

# with open("first.txt","w") as fw:
#     fw.write(new)

#Replace the list of words in file:
# word=["hare","Krishan","ram"]
# with open("first.txt") as fr:
#     cont=fr.read()

# for w in word:
#      cont=cont.replace(w,"Radha")

# with open("first.txt","w") as fw:
#     fw.write(cont)

#print the line no. where this word is present:
# word = "Radha"
# with open("first.txt", "r") as f:
#     lines = f.readlines()  # Read all lines into a list

# lineno = 1
# found = False
# for line in lines:
#     if word.lower() in line.lower():
#         print(f"Line no. is = {lineno}")
#         found = True
#     lineno += 1

# if not found:
#     print("Not found")

#Copy the file firs.txt and create second one second.txt
# with open("first.txt") as f:
#     cont=f.read()

# with open("second.txt","w") as s:
#     s.write(cont)

#Check two files are identical(same)  or not:
# with open("first.txt") as a:
#     cont1=a.read()
# with open("second.txt") as b:
#     cont2=b.read()

# if(cont1==cont2):
#     print("Yes they are identical")
# else:
#     print("No they are not identical")

#TO wipe out the content of file:
# with open("writable.txt","w") as f:
#     f.write("")

#To rename the text file
#just copy the content into new file and delete the old one or use the os module:
# with open("second.txt") as fr:
#     cont=fr.read()
# with open("secondcopy.txt","w") as fw:
#     fw.write(cont)
#     with open("second.txt","w") as f:
#         # f.write("")
#         del("second.txt")