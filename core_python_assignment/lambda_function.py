#find square of number using loop lambda
square = lambda x: x * x
print(square(5))

#find sum of two arguments
result = lambda x,y: x + y
print(result(x=3,y=4))

numbers = [2,3,4,5,6,-1]
result = list(map(lambda x:x*2, numbers))

print(result)
print(result)

result = list(filter(lambda x:x>=0, numbers))
print(result)

# find even number and multiplying it by 2
data = [3,4,5,6,7,8,9]
result = list(map(lambda x:x*2, filter(lambda x:x%2==0, data)))
print(result)
result = list(filter(lambda x:x>=0, data))
print(result)


#find student who score above 60 marks
#add 5 marks add bonus
student = [34,12,67,89,32]
result = list(filter(lambda x:x+5, filter(lambda x:x>=60,student)))
print(result)


x = int(input("enter x "))
y = int(input("enter y "))
try:
    div =x//y
    print(div)
except ZeroDivisionError as e:
    print(e)
print("runn")
