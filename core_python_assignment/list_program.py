#DSA=>list,tuple,set,dict
#list=>you can store combination of value without any size
#you can store duplicate value
#synchronize
#mutable

#create list and print list
mylist=[1,2,3,"data",3.4,6,7,1,1,1]
print(mylist)
for i in mylist:
    print(i,end=" ")

#add/modify data in list
#will add data in end
mylist.append("java")
print(mylist)

#insert> add data at specified index number
mylist.insert(1,"python")
print(mylist)

#extend> multiple data will add at the end of list
mylist.extend([78,89,"php"])
print(mylist)

mylist+=["c","c++",56.7]
print(mylist)

#remove data
#remove> direct element remove
# mylist.remove("java")
# print(mylist)
#pop>remove by index number
# mylist.pop(0)
# print(mylist)
#pop()>remove from end by default
# mylist.pop()
# print(mylist)
# mylist.pop()
# print(mylist)
# del mylist[1]
# print(mylist)

#all data will be removed
# mylist.clear()
# print(mylist)

#list will be removed
#del mylist

#find index number of element
# n=mylist.index("java")
# print(n)

#find element from specified index number
# print(mylist[0:5])
# print(mylist[-6:-1])

#reverse list
# print(mylist[::-1])
# mylist.reverse()
# print(mylist)

mylist1=[4,67,21,1,2,676,90]
#rearrange data in ascending order
# mylist1.sort()
# print(mylist1)
# mylist1.sort(reverse=True)
# print(mylist1)

#copy data from one list
mylist2=mylist1.copy()
print(mylist2)

#find freq of any element in list
# n=mylist.count(1)
# print(n)

#user define data
# mylist3=[]
# for i in range(5):
#     data=input("enter data for list")
#     mylist3.append(data)
# print(mylist3)
