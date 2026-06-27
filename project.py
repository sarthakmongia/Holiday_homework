#Q1
'''
a= []
n= int(input('Enter the number of elements in list: '))

for i in range(0,n,1):
    a.append(int(input('Enter the element to be added: ')))

print(sum(a))
'''

#Q2
''' 
a= []
n= int(input("Enter the number of elements in list: "))

for i in range(0,n,1):
    a.append(int(input("Enter the element to be added: ")))

print(max(a))
#'''

#Q3
'''

a= []
n= int(input("Enter the number of elements in list: "))

for i in range(0,n,1):
    a.append(str(input("Enter the element to be added: ")))

for j in range(0,n,1):
    if (((len(str(a[j])))>=2) and str(a[j])[0]==str(a[j])[-1]):
        print(a[j],end=" ")


'''
#Q4

'''

a= []
n= int(input("Enter the number of elements in list: "))
k=0

for i in range(0,n,1):
    a.append(str(input("Enter the element to be added: ")))

b= []

for c in a:
    if (c not in b):
        b.append(c)

print(b)
'''

#Q5

'''

a= []
n= int(input("Enter the number of elements in list: "))
k=0

for i in range(0,n,1):
    a.append(int(input("Enter the element to be added: ")))
c=[]
print("OLD LIST" , a)
m=[0,n-5,n-4,n-3,n-2,n-1]
o=1
print("NEW LIST")
for k in m:
    for o in range(1,32,1):
        if(int(a[k]) == o**2 ):
            c.append(a[k])

print(c)
'''

#Q6
'''
a= str(input("Enter the element to be added: "))

print("Number of characters in", a , "are", len(a))
'''
#Q7

'''
a= list(input("Enter the element to be added: "))
n=0

for i in range(0,len(a),1):
    for n in range (i+1,len(a),1):
        if(a[i]==a[n] and i != n):
           a[n]='$'

print(''.join(a))

'''

#Q8

'''

a= []
m= int(input("Enter the number of elements in list of numbers: "))
n= int(input("Enter the number of elements in list of strings: "))

for i in range(0,m,1):
    a.append(int((input("Enter the numbers to be added: "))))

for i in range(0,n,1):
    a.append((input("Enter the strings to be added: ")))
b=[]

for j in a:
    if j not in b and type(j)==int:
        b.append(j)
        b.append(j)
    elif j not in b and type(j)==str:
        b.append(j+'*')

print(b)
'''
#Q9
'''

a={}
n= int(input("Enter the number of employees you want to add: "))

for i in range(0,n,1):
    e_name  = str(input("Enter the employee's name to be added: "))
    e_id = int(input("Enter the employee's id to be added: "))
    a[e_id]=e_name

b= dict(sorted(a.items()))
print(b)
'''
