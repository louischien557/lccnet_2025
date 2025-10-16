# -*- coding: utf-8 -*-
"""
Created on Tue Jun 11 18:24:53 2024

@author: USER
"""
#%%

x=10
def func():
    print(x)
       
func()



#%%

x=10

def func():
    x=200
    print("in func",x)
    print("in func",x)
    print("in func",x)

func()

print("outer func",x)

x=x+5

print("after x+5 :",x)



#%%

# x=5

def f1():
    # x=1
    print(x)


f1()

print(x)

#%%

x=10

def outer():
    y=20
    
    def inner():
        z=30
        print('x=',x)  #10
        print('y=',y)  #20
        print('inner z=',z)  #30
    inner()
    
    print('x=',x)
    print('y=',y)
    # print('outer z=',z)  
    
    
outer()

print('x=',x)
# print('y=',y)
# print('z=',z)

#%% create list (1)

list1=list()  # 等同於 list1=[]


print(list1)

print(type(list1))

list2=[1,2,3,4,5,6]

print(list2)

print(len(list2))


#%%

list_x=[range(10)] # list裡面放入了range物件
print(list_x)


list_y=list(range(10))#轉型成list
print(list_y)



#%%  create list (2)

list2=list([1,2,3,4,5])   # 等同於 list1=[1,2,3,4,5]
print(list2)
print(type(list2))

#%% create list (3)

apple_list=[1,2,3,4,5,5.6,8.2,"apple"]
print(apple_list)
print(type(apple_list))


#%%
# score=[]
# name=[]

score=[85,88,95,86,84]
name=['chi','Eng','Math','Natural','Soc']


#%%
    # list(1,2,3,4,5,6,7,8,9)
listb=list(range(1,10))
print(listb)

lista=list(range(1,10,2))
print(lista)

print(type(lista))


#%%  

# list2=list([1,2.354,"louis",4.245,5])  #　等同於　list2=[1,2.354,"louis",4.245,5]
list2=[1,2.354,"louis",4.245,5]
print(list2)
print(type(list2))

#%%  

stu_data=["louis","男",28,95,85,95,78,98]
print(stu_data)
print(type(stu_data))


#%%

range_num=range(1,10) #(1,2,3,4,5,6,7,8,9)
print(range_num)
print(type(range_num))


a1_list=list(range(1,10)) #(1,2,3,4,5,6,7,8,9)
print(a1_list)
print(type(a1_list))

#%%


for i in range(10):  #(0,1,2,3,4,5,6,7,8,9)
    print(i)
    
for j in a1_list:  #(1,2,3,4,5,6,7,8,9)
    print(j)


#%%


lista=[range(1,10)]  # 不可運作
print(lista)


listb=list(range(1,10))   # 可運作
print(listb)


listc=[j for j in range(1,10)]  # 可運作
print(listc)


listd=[j for j in range(1,10,2)]  # 可運作
print(listd)

liste=[j+4 for j in range(2,254)]  # 可運作
print(liste)


#%%

list0=[]
print(type(list0))


list1=[1,2+0j,"three",4.01,2,4,5,3,6,7,8,9,10,"apple"]

list1[3]=55   #[index]   -->index 的值是從0開始編號  ，編號0對應的就是第1個元素，編號5對應的就是第6個元素

print(list1)


list1[2]="apple"

print(list1)

list1[2]=100.256

print(list1)

list1[-2]="louis"  #[index]   -->index 的值負值的話，用倒數的方式 ，來看回來

print(list1)

print(list1[5])

print(list1[5])


#%%

a=[2,3,4,[5,6]]

b=[2,4,3.5,"Hello","apple",7]

c=[]

d=[2,[a,b]]

e=a+b

print(e)

x=a[1]

print(x)

y=b[1:3]  #1-3 (不包含3) b[1] , b[2]
print(y)

y1=b[1:6]  #1-5 (不包含6) b[1] , b[2] , b[3] , b[4], b[5] 
print(y1)


y2=b[:6]  #0-5 (不包含6)  b[0] ,b[1] , b[2] , b[3] , b[4], b[5] 
print(y2)

y3=b[2:]  #2-結尾 
print(y3)

y4=b[:]  #從頭取到尾
print(y4)


z=d[1][0][2]
print(z)


z1=d[1][0][1]
print(z1)


z2=d[1][1][-2]
print(z2)


b[0]=42
print(b)

#%%

lista=[1,2,3]
listb=[4,5,6]

listc=lista+listb
print(listc)


listd=['A,B,C']

listf=lista+listd

print(listf)


listd1=['A','B','C']

listf1=lista+listd1

print(listf1)


#%%

x_list=5*[3,2,1]

print(x_list)

y_list=3*['x','y','z']

print(y_list)

print(len(y_list))

#%%

lista=[1,3.5,'x']

listb=['x',1,3.5]

listc=[1,3.5,'x']

print(lista==listb)

print(lista==listc)

#%%

lista=[1,2,'B','C']

print('b' in lista)

print('B' in lista)

print('A' not in lista)



#%%
L=[5,10,15,20,25,30,35,40,45,50]

print(L[3])  # 20

print(L[-3])  # 40

x=L[1:5]  # 10 15 20 25

print(x)
print(type(x))


y=L[2:-2] # 不包含45
print(y)

#%%
# lista=list(range(1,10,2))

lista1=list(range(1,10,2))
print(lista1)



lista=[i for i in range(8)]  # 0....7

print(lista)


listb=[i+2 for i in range(8)] # 0....7
print(listb)


listc=[i*2+5 for i in range(8)]  # 0....7
print(listc)


#%%
# 請問 我要計算攝氏溫度0-60  --> 華氏多少度 把結果存在一個list

# 方法一

listF1=[]

for c in range(0,61):
    print("攝氏溫度 = ",c)
    print("換算成華氏為 = ",c*9/5+32)
    F=c*9/5+32
    listF1.append(F)

print(listF1)


# 方法二
listF2=[c*9/5+32 for c in range(61)]  # 0....7
print(listF2)


#%%

L=[-1,1.5,66,333,333,1234]

del L[2]

print(L)

del L[2:4]

print(L)

#%%
lista=[1,3,5,7,9,10,20,30]

print(len(lista))

print(max(lista))

print(min(lista))

print(sum(lista))

#%%

num=[3,4,5,6,0,6,7,0,4,0,2,5]

print(num)

print(len(num))


num.append(7)

print(num)

print(len(num))

num.append(8)

print(num)
print(len(num))



print(num[1])

num[2]=0

print(num)



#%%



num.remove(0)

print(num)



del num[0]

print(num)

num.append("apple")

print(num)


#%%

a=[2,4,1,3,5]

b=sorted(a)

print(a)

print(b)

#%%

a1=[2,4,1,3,5]

a1.sort()

print(a1)

#%%

a2=[2,4,1,3,5,8,2.5]

a2.sort()

print(a2)


#%%

a3=[2,4,1,3,5,8,2.5,'apple']

a3.sort()

print(a3)


#%%

a4=["abc","ddd","dcc","bbb","dbc","您好嗎","12345"]

a4.sort()

print(a4)


#%%  

# ord   ord() function returns the Unicode code of a given single character
# chr   chr() function returns the character that represents the specified unicode


print(ord("a"))
print(ord("b"))
print(ord("d"))
print(ord("您"))
print(ord("1"))