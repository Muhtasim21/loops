coding="python"

for i in coding:
    print(i)

for a in range(5):
    print(a)

for x in range (21,51):
    print(x)


n= int(input("enter N="))
sum=0
for i in range (1,n+1):
    sum=sum+i

str1=input("enter a string: ")
str2=(" ")
for i in str1:
    str1= i+str2

print("original string: ", str1)
print("reverse string ", str2)

for count in range(10,0,-1):
    print(count) 



m= int(input("M="))
sum1=0
for p in range(1,m+1):
    sum1=sum1+p*p*p

print(sum1)