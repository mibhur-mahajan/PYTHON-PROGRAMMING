#SESSIONAL TEST 1

# a=10
# print(a)
# hello=20
# print(hello)
# a=20
# a=30
# print(a)
# a=20
# b=20.0
# print(a," ", b)
# print(type(a))
# print(type(b))
# type(type(a))
# print(type(type(a)))
# c="he23llo"
# print(type(c))
# a = input("enter the no")
# print(type(a))
# a = int(a)
# print(type(a))
# if a%2==0:
#     print("a is even no")
# else:
#     print("a is odd no")
# print(20>30)
# 20>30
# a = 50
# print(id(a))
# a = 60
# print(id(a))
# A = 50
# print(id(A))
# a_1 = 10
# a = 10
# c = a + 100
# print(c)
# a_1 = 10
# a = 10
# c = a + 100
# print(c)
# a = 50
# print(type(a))
# print(type(type(a)))
# a = None 
# print(type(a))
# b = 0 
# print(type(b))
# y = None 
# print(type(a))
# print(id(y))
# print(y)
# x = "None"
# print(type(x)) 
# print(id(x))
# print(x)
# k = "hello"
# m = "hello"
# print(id(k), " " , id(m))
# f = "None"
# print(id(f))
# a,b = 10,20
# if a>b:
#     print("a is greatest number")
# else:
#     print("b is greatest number")
# a,b,c = 10,20,30
# if a>b and a>c:
#     print(a, "a is greatest number")
# elif b>c:
#     print(b, "b is greatest number")
# else:
#     print(c, "c is greatest number")
# a = int(input("enter the number A"))
# b = int(input("enter the number B"))
# c = int(input("enter the number C"))
# if a>b:
#     if a>c:
#         print(a, "is greatest")
#     else:
#         print(c, "is greatest")
# elif b>c:
#     print(b, "is greatest number")
# else:
#     print(c, "is greatest number")
# i = 1
# while i<100:
#     print("hello")
#     i+=1
#     print(i)
# a = 0
# if a:
#     print("hello")
# else:
#     print("hiii")
# a = int(input("enter the number"))
# while a>0:
#     print(a)
#     a = int(a/10)
# count = 1  
# num = int("enter your number")
# rev = 0
# while num>0:
#     print("iteration", count)
#     count+=1
#     rem = num%10
#     print(rem)
#     rev = rev*10 + rem
#     print(rev)
#     num = int(num/10)
#     print(num)
# else:
#     print("reverse of a number:", rev)
# print(range(1,5))
# for i in (1,1,1,4,5):
#     print(i)
# n = int(input("Enter the number"))
# for i in range(1,n+1):
#     if (i==1):
#         print(i,"is neither prime or not prime")
#     for j in range(2,int(i/2)+1):
#         if i%j==0:
#             print(i, "is not a prime number")
#             break
#     else:
#         print(i,"is a prime number")
# n = int(input("enter the number of rows"))
# for i in range(1,n+1):
#     for j in range(i,i+1):
#         print("*", end = " ")
#     print()
# n = int(input("enter the number of rows"))
# for i in range(1,n+1):
#     for j in range(1,i+1):
#         print(j, end = " ")
#     print()
# n = int(input("enter the number of rows"))
# for i in range(1,n+1):
#     for j in range(1,i+1):
#         if j%2==0:
#             print("o", end = " ")
#         else:
#             print("*", end = " ")
#     print()
# n = int(input("enter the number of rows"))
# for i in range(1,n+1):
#     for j in range(1,i+n):
#         if j<=n-i:
#             print(" ",end=" ")
#         else:
#             print("*",end=" ")
#     print(" ")
# n = int(input("enter the number of rows"))
# for i in range(1,n+1):
#     for j in range(1,2*n-i+1):
#         if j<i:
#             print(" ",end=" ")
#         else:
#             print("*",end=" ")
#     print(" ")
# m = int(input("enter the number of rows"))
# n = int(input("enter the number of columns"))
# for i in range(1,m+1):
#     for j in range(1,n+1):
#         if j==1 or j==n or i==int(m/2)+1:
#             print("*", end=" ")
#         else:
#             print(" ", end = " ")
#     print()
# m = int(input("enter the number of rows"))
# n = int(input("enter the number of columns"))
# if m%2==0:
#     m +=1
# for i in range(1,m+1):
#     for j in range(1,n+1):
#         if j==1 or j==n or i==int(m/2)+1:
#             print("*", end=" ")
#         else:
#             print(" ", end = " ")
#     print()
# m = int(input("enter the number of rows"))
# n = int(input("enter the number of columns"))
# if m%2==0:
#     m +=1
# for i in range(1,m+1):
#     for j in range(1,n+1):
#         if j==1 or j==2 or j==n or j==n-1 or i==int(m/2)+1:
#             print("*", end=" ")
#         else:
#             print(" ", end = " ")
#     print()
# m = int(input("enter the number of rows"))
# n = int(input("enter the number of columns"))
# for i in range(1,m+1):
#     for j in range(1,n+1):
#         if i==1 or i==n or j==1 or j==n:
#             print("*", end = " ")
#         else:
#             print(" ", end = " ")
#     print()            
# m=int(input("enter the number of rows"))
# n=int(input("enter the number of columns"))
# if m==n:
#     for i in range(1,m+1):
#         for j in range(1,n+1):
#             if j==1 and i==1 or j==m and i==1 or i==m and j==1 or i==m and j==n:
#                 print(" ",end=" ")
#             elif(j==1 or j==n or i==1 or i==m):
#                 print("*",end=" ")
#             else:
#                 print(" ",end=" ")       
#         print()
# n = int(input("enter the number of rows"))
# for i in range(1,n+1):
#     for j in range(1,n+1):
#         if i==j or i+j==n+1:
#             print(" ",end=" ")
#         else:
#             print(" ",end=" ")
#     print()
# n=int(input("enter the number of rows"))
# for i in range(n):
#     for j in range(n-i-1):
#         print(" ",end=" ")
#     for j in range(2*i+1):
#         if j==0 or j==2*i:
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()            
# n=int(input("enter the number of rows"))
# for i in range(n):
#     for j in range(n-i-1):
#         print(" ",end=" ")
#     for j in range(2*i+1):
#         if j==0 or j==2*i:
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()
# for i in range(n-2,-1,-1):
#     for j in range(n-i-1):
#         print(" ",end=" ")
#     for j in range(2*i+1):
#         if j==0 or j==2*i:
#             print("*",end="")
#         else:
#             print(" ",end=" ")
#     print()
# a=[10,20.30,40,50,60,70,80,100]
# a.insert(0,5)
# print(a)
# a.insert(5,101)
# print(a)
# a.insert(15, "hello")
# print(a)
# print(a[15])
# for i in range(len(a)):
#     print(a(i))
# a=[10,20,20,30,40,50,60,70,80,90]
# a.pop()
# print(a)
# a.pop(3)
# print(a)
# a.remove(100)
# print(a)
# print(a,(0))
# print(a.remove(10))
# list = []
# n = int(input("how many elements"))
# for i in range(n):
#     list.append(int(input("enter the elements")))
# print(list)
# a = list(10,20,30,40)
# print(type(a),a)
# a = [1,2,3,4,5]
# print(type(a))
# print(id(a))
# b = a
# print(type(b))
# print(id(b))
# print(b)
# c = a.copy()
# print(type(c))
# print(id(c))
# print(c)
# a.append(7)
# print(a)
# print(b)
# print(c)
# b.append(8)
# print(a)
# print(b)
# print(c)
# list = [0 for i in range(10)]
# print(list)
# list = [0 for i in range(5)]
# print(list)
# list = ["hello" for i in range(5)]
# print(list)
# list = [i for i in range(5)]
# print(list)
# list = [i**2 for i in range(1,10)]
# print(list)
# list = [i for i in range(1.10) if i%2==0]
# print(list)
# a = "aeiou"
# b = input("enter the string")
# list = [i for i in b if i not in a]
# print(list)
# a = "aeiou"
# b = input("enter the string")
# list = [i for i in b if i in a]
# print(list)
# def hello():
#     print("hello")
# hello()    
# hello()
# a = 20
# b = 30
# c = 50
# def sum(a,b):
#     c = a+b
#     print(c)
# print(c)
# sum(b,a)
# sum(a,b)  
# print(c)
# a = 20
# b = 30
# c = 50
# def sum(a,b):
#     c = a+b
#     print(c)
# print(c)
# sum(10,15)
# sum(15,10)  
# print(c)
# a = 20
# b = 30
# c = 50
# def sum(a,b):
#     print(a)
#     c = a + b
#     print(c)
# def sub(a,b):
#     print(a)
#     c = a-b
#     print(c)
# print(c)
# sum(a,b)
# sum(b,a)
# sub(a,b)
# sub(b,a)
# print(c)
# r = 10
# def hello():
#     print(r)
# hello()
# a = 20
# b = 30
# d = 100
# def sum(a,b = 20):
#     print(a)
#     c = a+b
#     print(c)
# def sub(a,b):
#     print(a)
#     c = a-b
#     print(c)
# sum(10)
# sum(10,40)
# a = 20
# b = 30
# d = 100
# def sum(a,b = 20):
#     print(a)
#     c = a+b
#     print(c)
# def sub(a,b,c=50,d=60):
#     print(a)
#     c = a-b
#     print(c)
# sum(10)
# sum(10,40)
# a = 20
# b = 30
# def sum(a,b):
#     print(a)
#     print(b)
# sum(b = 40, a = 60)
# a = 10
# b = 10
# def fun(*a):
#     print(a)
#     print(b)
#     for key,value in b.items():
#         print(key,value)
# fun("hello", "hiii", 20,30,40,50)
# for(a,b) in range(1,10), range(1,10):
#     print(a,b)
# def fun(a,b,c):
#     print(a,b,c)
# fun(a = 20,10,50

# print(print("hello"))

# def hello():
#     print("hello")
#     def hi():
#         return("hii")
# y = hello()
# print(y)
# def fun():
#     return fun()
# fun()
# n = int(input())
# def factorial(n):
#     if n==0 or n==1:
#         return 1
#     else:
#         return n*factorial(n-1)
# print(factorial(n))

# testpad st1 testcases error pattern printing
# n = int(input())
# for i in range(n):
#     lst=[]
#     for j in range(i+1):
#         lst.append("*")
#     for j in range(len(lst)):
#         if j==len(lst)-1:
#             print("*",end="")
#         else:    
#             print("*",end=" ")
#     print()

# factors of a number program
# n=int(input())
# j=2
# lst=[]
# while n>1:
#     if n%j==0:
#         lst.append(j)
#         n=n//j
#     else:
#         j+=1
# print(lst)
# for j in range(len(lst)):
#         if j==len(lst)-1:
#             print(lst[j],end="")
#         else:    
#             print(lst[j],end=" ")

# #program of if last number of square of any number is same then print yes otherwise no
# n = int(input()) #this is a string value
# len1=len(n)
# num = int(n)
# sqr = (int(n))**2 #typecasting string into integer
# if num==sqr%10**len1:
#     print("yes")
# else:
#     print("no")

# #if the same program we have to execute for multiple numbers
# input1 = input().split()
# lst=[]
# for i in input1:
#     len1=len(i)
#     num=int(i)
#     sqr=(int(i))**2
#     if num == sqr%10**len1:
#         lst.append("yes")
#     else:
#         lst,append("no")
# print(lst)

# # lambda function
# x=lambda a,b:a+b
# print(x(2,3))
# x = lambda a:a**2
# print(x(2))/

# SESSIONAL TEST 2

# list1 = [[1,2,3],[3,4,5],[6,7,8]]
# for i in range(len(list1)):
#     for j in range(len(list1[i])):
#         print(list1[i][j])

# list1 = [[1,2,3],[3,4,5],[6,7,8]]
# for i in range(len(list1)):
#     for j in range(len(list1[i])):
#         print(list1[i][j], end = " ")

# list1 = [[1,2,3],[3,4,5],[6,7,8]]
# for i in range(len(list1)):
#     for j in range(len(list1[i])):
#         if j==len(list1[i])-1:
#             print(list[i][j],end="")
#         else:
#             print(list1[i][j], end = " ")
#     print()

# list1 = [[1,2,3],[3,4,5],[6,7,8]]
# for i in range(len(list1)):
#     sum1 = 0
#     for j in range(len(list1[i])):
#         sum1 += list1[i][j]
#     print(sum1)

# list1 = [[1,2,3],[3,4,5],[6,7,8]]
# for i in range(len(list1)):
#     sum1 = 0
#     for j in range(len(list1[i])):
#         sum1 += list1[i][j]
#         print(list1[i][j], end = " ")
#     print(sum1)

# list1 = [[1,2,3],[3,4,5],[6,7,8]]
# list2 = [[1,4,3],[3,6,7],[6,9,10]]
# list3 = [[0,0,0],[0,0,0],[0,0,0]]
# for i in range(len(list1)):
#     temp = []
#     for j in range(len(list1(i))):
#         temp.append(list[i][j] + list2[i][j])
#     list3.append(temp)
# for i in range(len(list3)):
#     for j in range(len(list3[i])):
#         if j == len(list3[i]):
#             print(list3[i][j], end = "\n")
#         else:
#             print(list3[i][j], end = " ")

# MULTIPLICATION OF TWO MATRICES (A CROSS B EQUALS TO C)
# A = [[1,2,3],[3,4,5],[6,7,8]]
# B = [[3.4],[5,6],[7,8]]
# C = [[0,0],[0,0],[0,0]]
# for i in range(len(A)):
#     for j in range(len(B[0])):
#         for k in range(len(B)):
#             C[i][j]+= A[i][k]*B[k][j]
# for i in range(len(C)):
#     for j in range(len(C[i])):
#         print(C[i][j], end = " ")
#     print()

# B CROSS A EQUALS TO C
# A = [[1,2,3],[3,4,5],[6,7,8]]
# B = [[3.4],[5,6],[7,8]]
# C = [[0,0],[0,0],[0,0]]
# for i in range(len(B)):
#     for j in range(len(A[0])):
#         for k in range(len(A)):
#             C[i][j] += B[i][k]*A[k][j]
# for i in range(len(C)):
#     for j in range(len(C[i])):
#         print(C[i][j], end = " ")
#     print()

# FINDING DETERMINANT OF MATRICES
# def deter(A):
#     n = len(A)
#     if n == 1:
#         return A[0][0]
#     if n == 2:
#         return A[0][0]*A[1][1]-A[0][1]*A[1][0]
#     for col in range(n):
#         sub = []
#         for i in range(1,n):
#             row = []
#             for j in range(n):
#                 if j!=col:
#                     row.append(A[i][j])
#             sub.append(row)
# A = [[1,2,3],[6,7,8],[9,4,5]]
# deter(A)

# def deter(A):
#     n = len(A)
#     if n == 1:
#         return A[0][0]
#     if n == 2:
#         return A[0][0]*A[1][1]-A[0][1]*A[1][0]
#     det = 0
#     for col in range(n):
#         sub = []
#         for i in range(1,n):
#             row = []
#             for j in range(n):
#                 if j!=col:
#                     row.append(A[i][j])
#             sub.append(row)
#         if col%2==0:
#             sign = 1
#         else:
#             sign = -1
#         det += sign*A[0][col]*deter(sub)
#     return det
# A = [[3,4,9],[1,6,2],[9,2,4]]
# print(deter(A))

# def deter(A):
#     n = len(A)
#     if n == 1:
#         return A[0][0]
#     if n == 2:
#         return A[0][0]*A[1][1]-A[0][1]*A[1][0]
#     det = 0
#     for col in range(n):
#         sub = []
#         for i in range(1,n):
#             row = []
#             for j in range(n):
#                 if j!=col:
#                     row.append(A[i][j])
#             sub.append(row)
#         if col%2==0:
#             sign = 1
#         else:
#             sign = -1
#         det += sign*A[0][col]*deter(sub)
#     return det
# A = [[3,4,9],[1,6,2],[9,2,4]]
# print(deter(A))

# FINDING THE RANK OF THE MATRIX:

# def rank_matrix(matrix):
#     n = len(matrix)
#     m = len(matrix[0])
#     highest_order = min(n,m)
#     for order in range (highest_order,0,-1):
#         submatrices = submatrix(matrix,order)
#         for k in submatrices:
#             if deter(k)!=0:
#                 return order
#     return 0

# # function to create submatrix of different order
# def submatrix(matrix,order):
#     n = len(matrix)
#     m = len(matrix[0])
#     submatrices = []
#     for x in range(n-order+1):
#         for y in range(m-order+1):
#             sub = []
#             for i in range(order):
#                 sub_row = []
#                 for j in range(order):
#                     sub_row.append(matrix[x+i][y+i])
#                 sub.append(sub_row)
#         submatrices.append(sub)
#     return submatrices 
# matrix = [[1,2,3],[4,5,6],[7,8,9]]
# rank = rank_matrix(matrix)
# print("rank of matrix is ", rank)

# LONGEST ELEMENT PROGRAM:

# words = input().split()
# longest = 0 
# position = 0
# for i in range(len(words)):
#     if longest < len(words[i]):
#         longest = len(words[i])
#         position = i 
# print(f"The longest element is (words[position] present at position{position+1})")

# string1 = input()
# string2 = ""
# for ch in string1:
#     if ch.isalpha() or ch.isspace():
#         string2 += ch
# print(string2)
# words_count = len(string2.split())
# print(' '.join(string2.split()))
# print(words_count)
      















    


        







    
        
    























