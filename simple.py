"""item1 = float(input("Enter the price of I1:"))
item2 = float(input("Enter the price of I2:"))
discount = int(input("Enter the discount value:"))
sum = item1+item2
savedAmount = (sum/100)*10
discountedPrice = sum - savedAmount
print(sum)
print(savedAmount)
print(discountedPrice)

x1 = int(input())
y1 = int(input())
x2 = int(input())
y2 = int(input())
midpoint = [((x1 + x2)/2) , ((y1 + y2)/2)]
print(midpoint)


num1 = 10
num2 = 10
num3 = 20
print(id(num1))
print(id(num2))
print(id(num3))
print(num1 is not num3)
print(num1 is num2)


length = int(input())
breadth = int(input())
carpet_quantity = length * breadth
rope_length = 2 * (length + breadth)
print("Required length is", rope_length,"m")
print("Quantity of carpet is", carpet_quantity,"sqm")


w = int(input())
x = int(input())
z = int(input())
profit = (w * x) - (w * z) - 100
print(profit)"""


# total_students = int(input())
# number_of_teams = int(input())
# students_per_team = total_students % number_of_teams
# print("The number of students in each team is 7 and the left out is", students_per_team)    


# x = int(input("Enter the price of a dozen mangoes:"))
# y = int(input("Enter the price at which 1 mango is being sold:"))
# price_per_mango = x/12
# if(price_per_mango > y):
#     loss = (x - (12*y))
#     print(f"Loss:{loss}")
# else:
#     print("profit")    


# cp = float(input())
# sell = int(input())
# sp = sell * 12
# if(sp > cp):
#     print("profit:", sp - cp)
# elif(sp == cp):
#     print("equal")
# else:
#     print("loss:", cp - sp)  


# x = int(input("Enter the last two digits of birth year:"))
# y = int(input("Enter the last two digits of current year:"))
# if x < y:
#     currentAge = (y - x)
#     print(currentAge)
# else:
#     print(100 - x + y)    
          

# day = 4
# match day:
#     case 1:
#        print("Monday")
#     case 2:
#        print("Tuesday")
#     case 3:
#        print("Wednesday")
#     case _:
#        print("Thursday")                   


#Fibonaci
# num = int(input())
# a,b = 0,1
# for i in range(1,num + 1):
#     if(i == 1):
#         print(a)
#     elif(i == 2):
#         print(b)
#     else:
#         temp = a+b
#         print(temp)
#         a = b
#         b = temp        
    

# num = int(input())
# sum = 0
# while num > 0:
#     digit = num % 10 
#     sum = sum + digit
#     num = num // 10
# print(sum)



# num1 = int(input())
# num2 = int(input())
# sum1 = 0
# sum2 = 0
# for i in range(1, num1):
#     if num1 % i == 0:
#         sum1 += i
# for i in range(1, num2):
#     if num2 % i == 0:
#         sum2 += i
# if (sum1 / num1) == (sum2 / num2):
#     print("Friendly pair")
# else:
#     print("Not a friendly pair")    
    


# num = (input())
# if num == num[::-1]:
#     print("Palindrome")
# else:
#     print("Not a palindrome")   



# n = int(input())
# starting = 4
# for i in range(1,n + 1):
#     print(starting, end = " ")
#     starting += i * i
    
    

# a = int(input("Enter the number of items:"))
# b = float(input("Enter the single item heating time:"))
# if  a == 2:
#     b *= 1.5
#     print("the recommended heating time is", b)
# elif a == 3:
#     b *= 2
#     print("the recommended heating time is", b) 
# else:
#     print("Number items is more")            



# rows = int(input())
# cols = int(input())
# tree = int(input())
# if (rows < tree <= 2 * rows) or ((cols - 2) * rows < tree <= (cols - 1) * rows):
#     print("It is a mango tree")
# else:
#     print("It is not a mango tree")



# rows = int(input())
# cols = int(input())
# tree = int(input())
# total = rows*cols
# if tree > total - rows:
#     print("It is a mango tree")
# elif tree % rows == 2 or tree % rows == 0:
#     print("Mango tree")    
# else:
#     print("It is not a mango tree")       


# num = int(input())
# temp = num
# total = 0
# while temp > 0:
#     digit = temp % 10
#     fact = 1
#     for i in range(1, digit + 1):
#         fact *= i
#     total += fact
#     temp //= 10
# if total == num:
#     print("Strong number")
# else:
#     print("Not a strong number")  



# num = int(input())
# multi = num * num
# if str(multi).endswith(str(num)):
#     print("Automorphic number")
# else:
#     print("Not an automorphic number")



# size = int(input())
# l = []
# for i in range (0, size):
#     l.append(int(input()))
# print(l)
# print(l[0])
# print(l[1:5:2])
# print(max(l))    


# for i in l:
#     print(i) 



# num = int(input())
# order = len(str(num))
# total = 0
# temp = num
# while temp > 0:
#     digit = temp % 10
#     total += digit ** order
#     temp //= 10
# if total == num:
#     print("Armstrong number")
# else:
#     print("Not a Armstrong number")



# num = int(input())
# count = 0
# for i in range(1, num + 1):
#     if num % i ==0:
#         count += 1
# if count == 2:
#     print("Prime number")
# else:
#     print("Not a prime number")  



# num = int(input())
# count = 0
# temp = num
# while num != 0 and count < 100:
#     total = 0
#     temp = num
#     while temp > 0:
#         digit = temp % 10
#         total += digit ** 2
#         temp //= 10     
#     num = total
#     count += 1
# if num == 1:
#     print("Happy number")
# else:
#     print("Not a happy number")                      



# num = int(input())
# n = num * num
# total = 0
# temp = n
# while temp > 0:
#     digit = temp % 10
#     total += digit
#     temp //= 10
# if total == num:
#     print("Neon number")
# else:
#     print("Not a neon number") 



# num = int(input())
# sum = 0
# for i in range(1, num):
#     if num % i == 0:
#         sum += i
# if sum == num:
#     print("Perfect number")
# else:
#     print("Not a perfect number")



# num = int(input())
# sum = 0
# for i in range(1, num):
#     if num % i == 0:
#         sum += i
# abundant_num = sum - num
# if sum > num:
#     print("Abundant number")
# else:
#     print("Not an abundant number")



# lst = [5, 2, 8, 1, 9, 3]

# for i in range(len(lst)):
#     for j in range(i + 1, len(lst)):
#         if lst[i] > lst[j]:
#             lst[i], lst[j] = lst[j], lst[i]

# print(lst) 



# n = int(input("Enter the number of elements: "))

# lst = []

# for i in range(n):
#     num = int(input("Enter a number: "))
#     lst.append(num)

# for i in range(len(lst)):
#     for j in range(i + 1, len(lst)):
#         if lst[i] > lst[j]:
#             lst[i], lst[j] = lst[j], lst[i]

# print("Ascending order:", lst)



# rows = 3
# cols = 3
# l = []
# for i in range(cols):
#     row = []
#     for j in range(rows):
#         row.append(int(input()))
        
#     l.append(row)
# print(l)
# t = []
# for i in range(cols):
#     r = []
#     for j in range(rows):
#         r.append(l[j][i])
#     t.append(r)
# print(t)




# rows = int(input())
# cols = int(input())
# tree = int(input())
# l = []
# temp1 = 1 
# for i in range(rows):
#     #temp2 = temp1
#     row = []
#     for j in range(cols):
#         row.append(temp1)
#         temp1 += 1
# #temp2 += r   
#     l.append(row)
# print(l)
   
# if tree in l[1]:
#     print("Mango tree")
# else:
#     print("Not a mango tree") 



# row1 = int(input("Enter row1 size:"))
# col1 = int(input("Enter col1 size:"))
# row2 = int(input("Enter row2 size:"))
# col2 = int(input("Enter col2 size:"))
# l1 = []
# l2 = []
# for i in range(row1):
#     r1 = []
#     for j in range(col1):
#         r1.append(int(input()))
#     l1.append(r1)
# print(l1)    
# for i in range(row2):
#     r2 = []
#     for j in range(col2):
#         r2.append(int(input()))
#     l2.append(r2)
# print(l2)
# if row1 == row2 and col1 == col2:
#     result = []
#     for i in range(row1):
#         r =[]
#         for j in range(col1):
#             r.append(l1[i][j] + l2[i][j])
#         result.append(r)
#     print(result)
    
# else:
#     print("Matrix addition not possible")  



# row1 = int(input("Enter row1 size:"))
# col1 = int(input("Enter col1 size:"))
# row2 = int(input("Enter row2 size:"))
# col2 = int(input("Enter col2 size:"))
# l1 = []
# l2 = []
# for i in range(row1):
#     r1 = []
#     for j in range(col1):
#         r1.append(int(input()))
#     l1.append(r1)
# print(l1)    
# for i in range(row2):
#     r2 = []
#     for j in range(col2):
#         r2.append(int(input()))
#     l2.append(r2)
# print(l2)
# if col1 == row2:
#     result = []
#     for i in range(row1):
#         r =[]
#         for j in range(col2):
#             total = 0
#             for k in range(col1):
#                 total += l1[i][k] * l2[k][j]
#             r.append(total)
#         result.append(r)
#     print(result)
    
# else:
#     print("Matrix multiplication not possible")  




# r = int(input())
# m = []
# for i in range(r):
#     c = int(input())
#     l = []
#     for j in range(c):
#         l.append(int(input()))
#     m.append(l)
# for i in m:
#     for j in i:
#         print(j)
# print(m)               


# str = "I love you!!"
# rev = ""
# if "you" in str:
#     print("True")
# for i in range(len(str)-1,-1,-1):
#     rev = rev + str[i]
# print(rev)



# str = "This is python batch"
# l = str.split()
# print(len(l))
# v = "AEIOUaeiou"
# for i in range(len(l)):
#     count = 0
#     for j in l[i]:
#         if j in v:
#             count += 1
#     print(count)

# a = int(input())
# print(chr(a))
# print(ord("A"))
# print(str(a))



# str = "This is python batch"
# vowels = "AEIOUaeiou"
# while " " != str:
#     count = 0
#     for i in range(len(str)):
#         count += 1




# s = "This is python pool"
# l = []
# word = ""

# for i in range(len(s)):
#     if s[i] != " ":
#         word = word + s[i]
#     else:
#         l.append(word)
#         word = ""

# # Append the last word
# if word != "":
#     l.append(word)

# print("No. of words:", len(l))

# vowels = "AEIOUaeiou"

# for i in range(len(l)):
#     count = 0
#     for j in l[i]:
#         if j in vowels:
#             count += 1
#     print(l[i], ":", count)



# str = input("Enter the password:")
# n = "1 2 3 4 5 6 7 8 9 0"
# c1 = "A B C D E F G H I J K L M N O P Q R S T U V W X Y Z"
# c2 = "a b c d e f g h i j k l m n o p q r s t u v w x y z"



# password = input("Enter password: ")

# upper = 0
# lower = 0
# digit = 0
# special = 0

# for ch in password:
#     if ch >= 'A' and ch <= 'Z':
#         upper += 1
#     elif ch >= 'a' and ch <= 'z':    
#         lower += 1
#     elif ch >= '0' and ch <= '9':
#         digit += 1
#     else:
#         special += 1
# if len(password) >= 8 and upper > 0 and lower > 0 and digit > 0 and special > 0:
#     print("Valid Password")
# else:
#     print("Invalid Password")
#     if len(password) < 8:
#         print("Password must be at least 8 characters long.")
#     if upper == 0:
#         print("Password must contain at least one uppercase letter.")
#     if lower == 0:
#         print("Password must contain at least one lowercase letter.")
#     if digit == 0:
#         print("Password must contain at least one digit.")
#     if special == 0:
#         print("Password must contain at least one special character.") 



# st1 = {"Name" : "Auslin", "Age" : 20}
# print(st1)
# st1["Age"] = 19
# print(st1)
# st1.update({"marks": 70})
# print(st1)

# set1 = {1,2,3}
# set2 = {2,3,4}
# s1 = set1.union(set2)
# print(s1)
# s2 = set1.intersection(set2)
# print(s2)
# s3 = set1.difference(set2)
# print(set2)


# d1 = {}
# pairs = int(input())
# for i in range(pairs):
#     key = input()
#     value = input()
#     d1[key] = value 
# print(d1)


# d1 = {}
# pairs = int(input())
# for i in range(pairs):
#     d2 = {}
#     valueCount = int(input())
#     for j in range(valueCount):
#         key = input()
#         value = input()
        


# n = int(input())
# for i in range(1, n + 1):
#     for j in range(1, n - i + 1):
#         print(" ", end = "")
#     for k in range(1,i + 1):
#         print("*", end = "")
#     print() 



#  n = int(input())
# for i in range(0, n):
#   for j in range(0, i+1):
#     print("*", end = "")
#   print()  
# for i in range(n - 1, 0 , -1):
#   for j in range(1, i+1):
#     print("*", end = "")
#   print()    



# n = int(input())
# for i in range(n, 0, -1):
#     for j in range(n - i):
#         print(" ", end="")
#     for k in range(2 * i - 1):
#         print("*", end="")
#     print()
# for i in range(2, n + 1):
#     for j in range(n - i):
#         print(" ", end="")
#     for k in range(2 * i - 1):
#         print("*", end="")
#     print() 




# n = int(input())
# for i in range(n, 0, -1):
#   for j in range(0, n - i):
#     print(" ", end = "")
#   for k in range(0, i):
#     print("*", end = "")
#   print()
# for i in range(2, n+1):
#   for j in range(0, n - i):
#     print(" ", end = "")
#   for k in range(0, i):
#     print("*", end = "")
#   print()    




# n = int(input())
# for i in range(0,n+1):
#   for j in range(0, n - i):
#     print(" ", end = "")
#   for k in range(0, 2*i-1):
#     print("*", end = "")
#   print()
# for i in range(n-1, 0, -1):
#   for j in range(0, n-i):
#     print(" ", end = "")
#   for k in range(0, 2*i-1):
#     print("*", end = "")
#   print()                     




# n = int(input())
# for i in range(0, n):
#     for j in range(0,n):
#       if i == j:
#           print("#", end = "")
#       elif i + j == n - 1:
#         print("#", end = "")
#       elif i == 0 or i == n-1 or j == 0 or j == n-1:
#         print("*", end = "")  
#       else:
#         print(" ", end = "")
#     print()      
    

# x = int(input())
# y = int(input())
# def type():
#   z = x + y
#   print(z)
# type()

# num = int(input())
# def type(n):
#   square = num * num
#   temp = square
#   total = 0
#   while temp > 0:
#     digit = temp % 10
#     total += digit
#     temp //= 10
#   if total == n:
#     print("Neon number")
#   else:
#     print("Not a neon number") 
# type(num)  


# def add(a, b):
#   print("Sum = ", a + b)
# add(10, 20)  


# def add(a, b):
#   print("Sum = ", a + b)
# add(b = 20, a = 10)


# def add(* args):
#   sum = 0
#   for i in args:
#     sum += i
#   print("Sum = ", sum)
# add(10, 20, 30, 40)


# def add(a, b = 10):
#   print("Sum = ", a + b)
# add(20)


# def add(* args):
#   duplicate = []
#   for i in args:
#     if i in duplicate:
#       print(i)
#     else:
#       duplicate += [i]
# add(10, 20, 30, 40, 10, 20) 



# n = int(input())

# for i in range(1, n + 1):
#     for j in range(1, i + 1):
#         if j == 1 or j == i or i == n:
#             print("*", end=" ")
#         else:
#             print(" ", end=" ")
#     print()



# str = input("Enter a string: ")
# vowels = "AEIOUaeiou"
# consonants = "BCDFGHJKLMNPQRSTVWXYZbcdfghjklmnpqrstvwxyz"
# digit = "0123456789"

# def type(str):
#     vowel_count = 0
#     consonant_count = 0
#     digit_count = 0
#     for ch in str:
#         if ch in vowels:
#             vowel_count += 1
#         if ch in consonants:
#             consonant_count += 1
#         if ch in digit:
#             digit_count += 1
#     return vowel_count, consonant_count, digit_count    
        
# print(type(str))



# def details(** kargs):
#     for key, value in kargs.items():
#         print(key, ":", value)
# print(details(student = "Auslin", age = 20, marks = 70))


# def details(**kwargs):
#     for key, value in kwargs.items():
#         print(key, ":", value)

# name = input("Enter your name: ")
# age = input("Enter your age: ")
# course = input("Enter your course: ")

# details(name=name, age=age, course=course)



# num = int(input())
# def fact(num):
#     if num == 1:
#         return 1
#     else:
#         return num * fact(num - 1)
# print(fact(num))




# def fibonacci(n):
#     if n <= 1:
#         return n
#     else:
#         return fibonacci(n-1) + fibonacci(n-2)
# n = int(input("Enter the number of terms: "))
# for i in range(n):
#     print(fibonacci(i), end=" ")



# def fibonacci(a, b, n):
#     if n == 0:
#         return
#     print(a, end=" ")
#     fibonacci(b, a + b, n - 1)
# n = int(input("Enter the number of terms: "))
# fibonacci(0, 1, n)



# class Forms:
#     name = " " 
#     roll_no = 0
#     def football(self):
#         print("Player")
#     def marks(self):
#         print("Mark")
# s1 = Forms()
# s2 = Forms()
# s1.name = "Auslin"
# s2.roll_no = 20
# s1.football()
# s2.marks()
# print(s1.name)
# print(s2.roll_no)


# class Details:
#      name = " "
#      roll_no = 0
#      dept = " "
#      marks = 0
#      def ph_no(self):
#          print("Phone number")
# s1 = Details()
# s2 = Details()
# s3 = Details()
# s1.name = "Auslin"
# s2.roll_no = 20
# s3.dept = "Computer Science"
# s1.marks = 70
# s2.ph_no()
# print(s1.name)
# print(s2.roll_no)
# print(s3.dept)
# print(s1.marks)



# class Student:
#     name = " "
#     roll_no = 0
#     def details(self):
#         print(self.name, self.roll_no)
# s1 = Student()
# s2 = Student()
# s1.name = input("Enter name:")
# s1.roll_no = int(input("Enter roll number:"))
# s2.name = input("Enter name:")
# s2.roll_no = int(input("Enter roll number:"))
# s1.details()
# s2.details()


# class Student:
#     name = " "
#     roll_no = 0
#     def details(self):
#         print(self.name, self.roll_no)
#     def get_values(self, n, r):
#         self.name = n
#         self.roll_no = r
# s1 = Student()
# s2 = Student()
# s1.get_values("Alice", 1)
# s2.get_values("Bob", 2)
# s1.details()
# s2.details() 




# class Student:
#     def __init__(self, name, roll_no):
#         self.name = name
#         self.roll_no = roll_no

#     def display(self):
#         print("Name:", self.name)
#         print("Roll No:", self.roll_no)

# s1 = Student("Auslin", 20)
# s1.display()




# import copy

# l1 = [[10, 20], [30, 40]]

# l2 = copy.copy(l1)

# l2[0][0] = 100

# print("Original:", l1)
# print("Copied:", l2)





# import copy

# class Student:
#     def __init__(self, marks):
#         self.marks = marks

# s1 = Student([[80, 90], [70, 85]])

# s2 = Student(copy.copy(s1.marks))

# s2.marks[0][0] = 100

# print("Original:", s1.marks)
# print("Copied:", s2.marks)



# class Student:

#     def __init__(self):
#         self.name = input("Enter your name: ")
#         self.age = int(input("Enter your age: "))

#     def display(self):
#         print("Name:", self.name)
#         print("Age:", self.age)


# s1 = Student()
# s1.display()

# ====================Protected variables=======================

# class Details:
#     def __init__(self, a, m):
#         self._age = a
#         self._marks = m
#     def display(self):
#         print("Age:", self._age)
#         print("Marks:", self._marks)
# s1 = Details(20, 70)
# s1.display()            



# ==================private variables=====================

# class Details:
#     def __init__(self,a,m):
#         self.__age = a
#         self.__marks = m
#     def getage(self):
#         return self.__age
#     def setage(self, a):
#         self.__age = a    
# s1 = Details(20,70)
# result = s1.getage()
# print(result) 
# s1.setage(19)
# result = s1.getage()
# print(result)          



# class College():
#     def __init__(self):
#         self.student = int(input("No.of students:"))
#         self.faculty = int(input("No.of faculty:"))
#         self.classroom = int(input("No.of classrooms:"))
#         self.__expense = int(input("Expense:"))
#         self.__fees = int(input("Fees:"))
#     def getvalues(self):
#         return self.__expense, self.__fees
#     def setvalues(self, e, f):
#         self.__expense = e
#         self.__fees = f
#     def display(self):
#         print("No.of students:",self.student)
#         print("No.of faculty:",self.faculty)
#         print("No.of classroom:",self.classroom)
            
# s1 = College()
# result = s1.getvalues()
# print(result)
# s1.setvalues(1000000, 2000000)
# result = s1.getvalues()
# print(result)
# s1.display() 

#===============Calling by its class name==============
# class Form:
#     name = "Auslin"
#     def display(self):
#         print(self.name)
# print(Form.name)


#============can print private variable outside the class===============

# class Details:
#     def __init__(self, a, m):
#         self.__age = a
#         self.__marks = m
#     def getvalue(self):
#         return self.__age
# s1 = Details(20,70)
# print(s1._Details__age)
# print(s1._Details__marks)          

#=============Single Inheritance=============

# class Parent:
#     mobile = 1
#     house = 2
#     def work(self):
#         print("Have work")
# class Child(Parent):
#     name = "Auslin"
#     def clg(self):
#         print("Pursuing")
# p1 = Parent()
# c1 = Child()
# print(c1.house)


# ================Multiple Inheritance==============

# class Father:
#     def father_name(self):
#         print("Father: Raj")

# class Mother:
#     def mother_name(self):
#         print("Mother: Priya")

# class Child(Father, Mother):
#     def child_name(self):
#         print("Child: Auslin")

# obj = Child()
# obj.father_name()
# obj.mother_name()
# obj.child_name()


# ==============Multilevel inheritance================

# class Grandparent:
#     def house(self):
#         print("Grandparent has a house")

# class Parent(Grandparent):
#     def car(self):
#         print("Parent has a car")

# class Child(Parent):
#     def bike(self):
#         print("Child has a bike")

# obj = Child()
# obj.house()
# obj.car()
# obj.bike()


# ================Hierarchial inheritance=================

# class Parent:
#     def display(self):
#         print("This is the parent class")

# class Child1(Parent):
#     def show1(self):
#         print("This is child 1")

# class Child2(Parent):
#     def show2(self):
#         print("This is child 2")

# obj1 = Child1()
# obj2 = Child2()

# obj1.display()
# obj1.show1()

# obj2.display()
# obj2.show2()


# ==================Hybrid inheritance================

# class A:
#     def display(self):
#         print("This is class A")

# class B(A):
#     def show(self):
#         print("This is class B")

# class C(A):
#     def print_data(self):
#         print("This is class C")

# class D(B, C):
#     def result(self):
#         print("This is class D")

# obj = D()

# obj.display()
# obj.show()
# obj.print_data()
# obj.result()




# class BankAccount:
#     def __init__(self, a, b):
#         self.__accountNumber = a
#         self.__balance = b
#     def getvalues(self):
#         return self.__accountNumber, self.__balance
#     def setvalues(self, x, y):
#         self.__accountNumber = x
#         self.__balance = y    
#     def deposit(self, amount):
#         self.__balance += amount
#     def withdraw(self, amount):
#         if amount <= self.__balance:
#             self.__balance -= amount
#         else:
#             print("Insufficient balance")
# class SavingAccount(BankAccount):

#     def __init__(self, a, b, i):
#         super().__init__(a, b)
#         self.interestRate = i

#     def calculatorInterest(self):
#         account, balance = self.getvalues()
#         interest = (balance * self.interestRate) / 100
#         print("Interest:", interest)

# s1 = SavingAccount(12345678, 4000, 5)
# s1.deposit(2000)
# s1.withdraw(500)
# print("Account Number:", s1.getvalues()[0])
# print("Balance:", s1.getvalues()[1])
# s1.calculatorInterest()




class Parent:
    def display(self):
        print("This is Parent class")
class Child(Parent):
    def display(self):
        print("This is Child class")
p1 = Parent()
c1 = Child()
p1.display()
c1.display()

