# ................................................................."""string methods """.........................................................
a="dhaneswar biswal"
print(type(a))#type of a string
print(len(a))#length of a string 
print(a[0:10])#print the index between them
print(a.upper())#convert all into upper
print(a.lower())#convert all into lower
print(a.replace("dhanus","biswal"))#replace all ocurance whith anathor
print(a.split(" "))#split when space occurs
print(a.capitalize())#convert the 1st lettrer into capital letter
print(a.count("d"))#count the input that how many times present in a string
print(a.endswith("al"))# cheak that if the string is ends with or not
print(a.endswith("al",0,len(a)))# cheak wheather it endswith the given function whithin that index
print(a.find("r"))#cheak first occurance of the given word
print(a.isalpha())#cheak if the string contain (A-Z,a-z)then gives true


#...................................................................................f-strings...................................................................
x="my name is {} i am from {}"
name="dhanus"
country="india"
print(x.format(name,country))#it can takes the value of the way of variable we taken

# f string
price=10.2973
print(f"my name is {name} i am from {country}")#direct import the value of variables
print(f"my name is {name} i am from {country} and the value is {price:.3f}")#it takes up to 3 decimal friend



# ...........................................................................""switch case // match methods""......................................................................


a=int(input("enter your choice"))
match a:
    case 1:
        print("you enterd 1")
    case 2:
        print("you enterd 2")
    case _:
        print("no choice")

# ..............................................................................if else in match  /  switch case..........................................................................
a=int(input("enter your choice"))
match a:
    case 1:
        print("you enterd 1")
    case 2:
        print("you enterd 2")
    case _ if(a>50):


        print("no chopice")
    case _:
        print("invalid choice")


# .....................................................................................functions.......................................................................................

def calculate(a,b):
    result=(a*b)/(a+b)
    print(result)

a=int(input("enter a number"))
b=int(input("enter 2nd number"))
calculate(a,b)

c=10
d=5
calculate(c,d)
def sum():
    pass# uses for pass the statment



def name(first,middle="kumar",last="biswal"):#if u dont give the value of the last and middle name it will take the value autumatically
    print("name is",first,middle,last)
a="dhaneswar"
name(a)#print(dhaneswar kumar biswal)







#....................................................................................list methods.....................................................................................






a=[1,2,3,4,5,6,7,8,9]
a.append(5)#to join something in last
print(a)
a.sort()#to arrange in assending order
print(a)
a.sort(reverse=True)#to arrange in reverse of assending order
print(a)
a.reverse()#to reverse the orginal list
print(a)
print(a.index(1))#return the index of 1st occurance of the value
print(a.count(5))#count how many times the value comes in the list
m=a.copy()#copy the value of list
print(m)
a.insert(5,100)#insert 100 at the place of 5th index
print(a)
z=[10,20,30]
a.extend(z)# add all the elements in in a list from z
print(a)
k=a+z #merging of two list
print(k)





#....................................................................................tuple methods.................................................................................


a=(1,2,3,4,5,6,7,8,9)
b=("apple","mango","banana","cucumber","rose")
print(type(a))
print(a[0])#print the value store in the index

if 7 in a:#condition to cheak if this item is present in the item or not
    print("yes at",a[7])

m=a[0:5]#slicing of a tuple(creat a new tuple and insert the value from the 1st index to givenn index )

print(m)
print(type(m))# type=tuple

num=(1,2,3,4,2,5,6,8,4,1,2,5,8,9,6,5,4,3,7,8,9)
temp=list(num)
print(type(temp))# convert tuple to list
temp.append(50)
print(temp)
num=tuple(temp)#covert list to yuple
print(type(num))
print(num)



letter=(10,11,12,13,14,15,16,17,18,19)
all=num+letter# join two tuple and creat anew tupple
print(all)
co=num.count(5)#count the occurance of 3 in a tuple
print(co)
res=num.index(9)#   1st occurance of the given number the tupple 
print(res)
res=num.index(7,10,len(num),)# find 7 in the given index (10-len(num))
print(res)




#..........................................................................  sets   .....................................................................
a={1,2,3,4,5,6}
b={4,5,6,7,8,9}
z=set()#empty set
print(a.union(b))# a union of b (not taking common of two sets)
print(a.intersection(b))# a intersection b (common of two sets)
print(a,b)#print two sets not disturbing them
a.update(b)
print(a)# b updated in a 
c=a.symmetric_difference(b)
print(c)


#........................................................................  dictonary  ......................................................................
a={
    #"key":'value',
    "math":60,
    "odia":20,
    "phy":50,
    "bee":90

}
print(a)
print(a["math"])# value of key(math )
print(a.get("math"))# value of key (if key is not exist they dont give error(they give none value))
print(a.get("be"))
print(a.keys())# all the keys
print(a.values())# print all the values
print(a.items())# print all the key with value
for key,value in a.items():
    print(f"the value is {key} and its value is {value}")#to acess all the value by f string method
employe={
    "mahesh":30,
    "dhanush":60,
    "deepesh":80,
    "abinash":50
}
print(employe)
employe2={
    "satya":50,
    "tapash":70
}
print(employe.update(employe2))# for update the value 1 whith anathor
print(employe)
employe2.clear()#to delete all in one comand
print(employe2)
employe.pop("tapash")# to delete the key and pair the key you entered
print(employe)
employe.popitem()# delete the last key and value
print(employe)
#del employe         (for delete the whole data and also variable)

# .........................................................................exception handelling..............................................................
a=(input("enter the num : "))
print("the value ")
print(f"multipction table of {a} is")
try:
    for i in range(1,5):
        print(f"{int(a)} * {int(i)} ={int(a)*i}")
# except:                            # for only expection handelling
#     print("enter the intiger")     
except ValueError:                   #  for value error
    print("invalid value")
except IndexError:                   # for index error
    print("not avalid index")
except MemoryError:                   # for memory error
    print("not in memeory")           
print("i am not a robot")  
a=[10,20,30,40,50,60]
n=input("enter the index : ")
try:
    print(a[n])
except:
    print("some error occured")
finally:
    print("i am allways execuated")  # it will execute all time when all overs

#.......................................................... import mrthods.......................................................
import math

a=math.floor(2.336)
print(a)
b=math.sqrt(6.0)
print(b)
from math import sqrt,pi  # here fromm  math module it shopuld import only the "sqrt and pie"
a=sqrt(9)*pi
print(a)

import math as m  # here import math as m means math shoud be imported and named as "m"
a=m.pi*m.sqrt(6)
print(a)

import math 
print(dir(math )) # dir is print all the function of math 

#make anathor file (name)and write somenthing as a,b
# "from name import a,b" it can impor a and b from file name




#............................................... for acess a file using python............................................................
# for reading in the any text file by python
f=open('main.txt','r')
text=f.read()
print(text)
f.close()

# for writing any file using python
f=open('main.txt','w')
f.write('hello i am not a girl')
f.close()

# for append  some text in any file using python 
f=open('main.txt','a')
f.write('  hello dhaneswar')
f.close()


# for readline in the any text file by python
f=open('main.txt','r')
i=0
while True:
    i=i+1
    line=f.readline()
    if not line:
        break
    m1=int(line.split(",")[0])
    m2=int(line.split(",")[1])
    m3=int(line.split(",")[2])
    print(f"marks of students {i}in english is:{m1}")
    print(f"marks of students {i}in math is:{m2}")
    print(f"marks of students {i}in odia is:{m3}")

# for write lines any test file
f=open('main.txt','w')
lines=("line1\nline2\nline3\n")
f.writelines(lines)
f.close()

#for append any filr by using python
f=open('main.txt','a')
lines=("line4\nline5")
f.writelines(lines)
f.close()


#..........................................lambda function..................................
# usiing lambda function instaid of create define function
squre=lambda X:X*2
cube=lambda Z:Z*3
print(squre(3))
print(cube(3))

#.....................................map.......filter.......reduce.............

# map function
#syntax.....map(function , iterable)

l=[1,2,3,4,5,6,7,8,9]
def cube(x):
    return x*x*x

newl=list(map(cube,l))
print(newl)

new_lambda=list(map(lambda x:x*x*x,l))# using lambda function in map function  
print(new_lambda)
# filter function .....
# syntax...filter(function,iterable)


def filter_1(a):
    return a>3

new_1=list(filter(filter_1,newl))
print(new_1)


#reduce function........

#  syntax.... reduce(function,argument)
from functools import reduce
numbers=[10,20,30,40,50,60,70,80,90]
def sum (x,y):
    return x+y
sum_1=reduce(sum,numbers)
print(sum_1)

# using lambda function
sum=reduce(lambda x,y:x+y,numbers)
print(sum)



#................................................advance functions....................................................
"""......................................................"  num py  "......................................................."""

import numpy as np
c=np.array([[10,20,30],[10,20,30],[10,20,32]])
print(c)
print(np.shape(c)) #to find the shape of array
print(np.ndim(c))  #to find the dimention
print(np.size(c)) # to find the total size
print(c.dtype)  # to find the type of intiger
print(c.astype(int))  #to convert its type

# .......................... addition,............................

arr1=np.array([[10,20,30],[30,20,10]])
arr2=np.array([[20,50,60],[50,30,60]])
arr3=np.array([2])

#addition
print(arr1+arr2)
print(np.add(arr1,arr2))

#subtraction
print(arr1-arr2)
print(np.subtract(arr1,arr2))

# multipiction
print(arr1*arr2)
print(np.multiply(arr1,arr2))

# devide
print(arr1/arr2)
print(np.divide(arr1,arr2))

#power
print(np.pow(arr1,arr3))

# squre root
print(np.sqrt(arr1))

#................... concartitation...............

arr1=np.array([[10,20,30],[30,20,10]])
arr2=np.array([[20,50,60],[50,30,60]])
arr3=np.array([2])

print(np.concatenate([arr1,arr2]))  # to add like a string
print(np.concatenate([arr1,arr2],axis=0)) # to add like a string  /vertically
print(np.concatenate([arr1,arr2],axis=1)) # to add horrimtal
print(np.hstack([arr1,arr2]))             # to add horizeontally
print(np.vstack([arr1,arr2]))             # to add vertacally


#......................... split function.....................

arr1=np.array([[10,20,30],[30,20,10]])
arr2=np.array([[20,50,60],[50,30,60]])

b=np.array_split(arr1,3)  # here the "arr1" is the varaible and "3" is the how many parts you want to split
print(b)
print(b[1])   # slicing


# ....................... append ,delete,insert...............

print(np.append(arr1,20))  # to add the value in last

print(np.insert(arr1,2,[100,50],axis=1)) # to add in a 2d manner in its index  (variable,index,value)

print(np.insert(arr1,2,[100,50]))    # to add the value in its special index    (variable,index,value)

print(np.delete(arr1,2))              # delete in the index position         (variable, index)
print(np.delete(arr1,2,axis=1))       # delete in the index position         (variable, index,axix value)


#..................... sort , search and filter .............

arr2=np.array([[5,6,7,4,3,5],[5,3,8,4,2,8]])

print(np.sort(arr2)) # to sort in assending order
find=np.where(arr2%2==0)
print(find)


# ....................  other functions  .....................

arr1=np.array([10,20,30,40,50,60,70,80,90])
print(np.sum(arr1))
print(np.max(arr1))
print(np.min(arr1))
print(np.size(arr1))
print(np.mean(arr1))
print(np.cumsum(arr1))      # add the before value to the value
print(np.cumprod(arr1))     # sum the before value to the value


# to calculate the price of things and sum to total value

a=[100,150,200,250,300]
b=[10,50,30,20,5]
price=np.array(a)
quantity=np.array(b)

#print(price,"\n",quantity)
c=np.cumprod([price,quantity],axis=0)         # to multipy in axis wise value
print(c[1].sum())                             # to sum all the value in index 1 

# ..................statical function..............

a=[10,20,50,30,40,60,70,50,90,80]
import statistics as st
data=np.array(a)
print(np.mean(data))       # sum of elemnt divided by no of elemet
print(np.median(data))     # midele element after shorted 
print(st.mode(data))       # most repeted number in the value
print(type(data))
print(np.std(a))           # diffrence between mean to max
print(np.var(a))           # squre of standard deaviation


price=np.array([100,120,130,140,150,160])
sales1=np.array([10,20,30,40,50,60])
sales2=np.array([50,20,10,5,3,1])

print(np.corrcoef(price,sales1))   # cofficient of corelation when there is no negetive output (means if the price of the product increase then the sales also increase respectivelly)

print(np.corrcoef(price,sales2))   # if the value is nagative then there is a negetive corelation


"""............................................." pandas ".........................................................."""


import pandas as pd

a={"name":["dhaneswar","deepesh","abinash","alok"],
   "roll no":[31,30,10,9],"marks":[500,400,300,200]}     # proces to create a data sheet using python
data1=pd.DataFrame(a)           # convert the dictonary to data frame of pandas
print(data1)

data=pd.read_csv("customers-100.csv")   # import data from csv file
print(data)

data2=pd.read_excel("College_Data.xlsx")  # import data from excell file
print(data2)

data3=pd.read_excel("college_data_stu.xlsx")
print(data3)

print(data3.head(20))        # to print 1st 20 data
print(data3.tail(20))        # to print last 20 data

print(data3.info())
b=data3.describe()
print(b)                       # description about the data (mean,max,standard deaviation and etc)

print(data3.isnull().sum())      #to find the sum of null value
print(data3.isnull())            #to find the null value  (true = null value,false = not null)
print(data3.shape)               # print the rows and columns of data
print(data3.columns)             # prints all the colums name
print(data3.dtypes)              #it gives the types of each column

print(data3.loc[1])                # to print the single value of this document

print(data3.tail(n=1))              # to print the last data
print(data3.head(n=1))              # print the 1st data

print(data3.loc[[0,99,999]])          # to print the specific data that we want by indexing

print(data3.iloc[9])                   # to print the next element of that index
print(data3.iloc[-1])                   # to acess the last row by using iloc
print(data3.iloc[[0,99,999]])
subset=data3.iloc[:,[2,4,-1]]
print(subset.head())

small_range=list(range(5))
print(small_range)
subset=data3.iloc[:,small_range]
print(subset.head())                        # to find the data using iloc and head

print(data3.iloc[42,0])

print(data3.iloc[[0,99,999],[0,3,5]])       # print the 1st,100th and 1000th rows from 1st 4th and 6th column
print(data3.iloc[10:15,[0,3,5]])            # print the that we are given 10 to 15 rows from 1st 4th and 6th column


import numpy as np
data=pd.read_excel("student_data.xlsx")
print(data)
print(data["Name"].duplicated().sum())     # to find the duplicat value in names
print(data.drop_duplicates("Name"))        # to remove the duplicate value
"""....................... handelling null value..........................."""
print(data.isnull().sum())                   # to find the sum of null value
print(data.isnull())                         # to find the null value
print(data.dropna())                         # drops the data contaning null value
print(data.replace(np.nan,300))              # replace the null value with 300
data["sallery"]=data["sallery"].replace(np.nan,300)  
print(data)                                          # replace the null value with 300 in the column sallery

print(data.fillna(method="ffill"))                   # fill the null value with foreward fill
print(data.fillna(method="bfill"))                   # fill the null value with backward fill

"""..........................column transfermation....................................."""
import pandas as pd
data=pd.read_excel("Employees.xlsx")
print(data)
print(data.isnull().sum())  
data.loc[(data["Job Rate"]==1),"job pirorites"]=" not secure"      # for creating a new column and add the datas as per the givendata
data.loc[(data["Job Rate"]>1),"job pirorites"]="secure" 
data["full name"]=data["First Name"].str.capitalize() +" "+ data["Last Name"].str.capitalize()    #to add two columns and write in one table

data["bonous"]=(data["Monthly Salary"]*100)/20    # for calculating a bonous on the bassis of the sallery in  new column


print(data.head(20))


""" ............................group by..................................................."""

import pandas as pd
data=pd.read_excel("Employees.xlsx")
print(data.head(10))
print(data.isnull().sum())
# Department  Gender 
data1=data.groupby(["Department","Gender"]).agg({"First Name":"count"})      # count the names on the basis of department with gender 
print(data1)

"""......................... merge join and concartinate ......................................"""

import pandas as pd
data=pd.read_excel("Employees.xlsx")

data1={"emp id":[101,102,103,104,105,106,107],
"name":["deepal","deepesh","dhanus","dibya","alok","goutam","deepankar"],
"age":[20,30,40,23,25,26,24]}                                   # creating a data 
data2={"emp id":[101,102,103,104,105,106,107],
"sallery":[30000,20000,40000,50000,60000,42000,80000]}

df1=pd.DataFrame(data1)
df2=pd.DataFrame(data2)                                      # convert data into data frames

# print(df1)
# print(df2)

print(pd.merge(df1,df2,on="emp id"))                        # join the two dataframe on the basis of emp id

data1={"emp id":[101,102,103,104,105,106,107],
"name":["deepak","deepesh","dhanus","dibya","alok","goutam","deepankar"],
"age":[20,30,40,23,25,26,24]}  

data2={"emp id":[108,109,110,111,112,113,114],
"name":["sneha","manisha","babaul","ruli","omm","tapas","shyam"],
"age":[20,30,40,23,25,26,24]}  

df1=pd.DataFrame(data1)
df2=pd.DataFrame(data2)

print(pd.concat([df1,df2]))                                  # to concartinate two datasets

""" .............................compair ................................"""

import pandas as pd

data={"products":["mango","apple","banana","grapes","papaya"],
"price":[100,250,50,60,20],
"quantity":[100,200,500,300,200]}

data1=pd.DataFrame(data)                               # converting data into data frames
print(data1)

data2=data1.copy()
# print(data2)
data2.loc[0,"price"]=120                                 # change the data value
data2.loc[1,"price"]=190
data2.loc[2,"price"]=40
data2.loc[3,"price"]=100
data2.loc[0,"quantity"]=150
data2.loc[1,"quantity"]=300
data2.loc[2,"quantity"]=300
data2.loc[3,"quantity"]=100

print(data2)
print(data1.compare(data2))                                   # compair the data having changes
print(data1.compare(data2,align_axis=0))                      # compair with respect to axis
print(data1.compare(data2,keep_equal=True))                      # compair with respect to keys which one is changes
print(data1.compare(data2,keep_shape=True))                      # compair all having changes or not changes
print(data1.compare(data2,keep_shape=False))                      # compair all having changes 


"""......................pandas pivoting and melting dataframes....................................."""

import pandas as pd
data={"keys":["k1","k2","k3","k4"],
"names":["asish","babul","deepak","deepesh"],
"house":["bbsr","bdk","ctc","kdp"]}

data1=pd.DataFrame(data)
# print(data1)
print(data1.pivot("keys","names","house"))

""".......................................................math plotlib..................................................."""
"""......................bar plot................."""
import matplotlib.pyplot as plt

# y=[90,60,50,20,40,90]
# x=["part1","part2","part3","part4","part5","part6"]

# plt.bar(x,y)                            # to create the plot 

# # plt.bar(x,y,color=red)                # for single colour
# # plt.bar(x,y,color=colours)                # for multiple  colour
# colours=["red","yellow","green","orange","blue","yellow"]

# plt.xlabel("series of cars by months")
# plt.ylabel("sales parcentage")
# # plt.ylabel("sales parcentage",fontsize=20)   # for applying fontsize in every font
# plt.title("sales of the year")


# plt.show()                              # foe show the plot

"""........ with pandas............."""
import pandas as pd
data=pd.read_excel("orders_data.xlsx")
df=pd.DataFrame(data)
# print(df)

# plt.bar(df["payment_mode"],df["total_bill"])
group=df.groupby("payment_mode")["total_bill"].sum()                # to group the value in orer of (which,on the basis ,how)
plt.bar(group.index,group.values)
plt.show()
# print(group)
# plt.show()

""".............line plot..................."""
x=["day1","day 2","day 3","day 4","day 5","day 6"]
y=[500,600,210,250,100,900]
plt.plot(x,y)                           # to create the line plot in between x and y axis
# plt.plot(x,y,marker="0")              # for giving the marker in the point
plt.show()


# for multiple datas
x=["day1","day 2","day 3","day 4","day 5","day 6"]
y=[500,600,210,250,100,900]
y1=[700,500,100,290,50,800]

plt.plot(x,y,color="red",label="day1",marker="*")            # data1
plt.plot(x,y1,color="blue",label="day2",marker="d")          # data2
plt.legend()
plt.show()

data=pd.read_excel("orders_data_last_10_days.xlsx")
df=pd.DataFrame(data)

# plt.plot(df["total_bill"],df["date"])
group=df.groupby("date")["total_bill"].sum()
print(group)
plt.plot(group.index,group.values,marker="*")
plt.show()


"""................ scatter plot........................"""

import numpy as np
x=np.random.randint(1,10,50)
y=np.random.randint(2,100,50)
# print(x)
# print(y)
plt.scatter(x,y,color="colours")
plt.show()



""".................pie plot......................................."""

brands=["apple","redmi","oppo","nokia","asus"]
x=[40,20,10,15,15]

plt.pie(x,labels=brands,autopct="%.2f")
plt.show()

""" for using external data..."""
data=pd.read_excel("orders_data_last_10_days.xlsx")
df=pd.DataFrame(data)
# print(df)
group=df.groupby("payment_mode")["total_bill"].sum()
# print(group)
plt.pie(group,labels=group.index,autopct="%.2f")
plt.show()

"""........................box plot......................""" 

data=pd.read_excel("orders_data_last_10_days.xlsx")
df=pd.DataFrame(data)
# print(df)
plt.boxplot(df["total_bill"])
plt.show()


"""............................histogram plot......................."""


import matplotlib.pyplot as plt
import numpy as np

# Generating random data
data = np.random.randn(1000)  # 1000 random numbers from a normal distribution

# Creating the histogram
plt.hist(data, bins=30, edgecolor='black')

# Adding labels and title
plt.xlabel("Value")
plt.ylabel("Frequency")
plt.title("Histogram Example")

# Display the plot
plt.show()

""" ....outer data...."""
data=pd.read_excel("orders_data_last_10_days.xlsx")
df=pd.DataFrame(data)
print(df)
plt.hist(df["total_bill"],bins=20,edgecolor="black")
plt.show()


""" ........................ violin plot.........................."""


""" .. using external values .."""
data=pd.read_excel("orders_data_last_10_days.xlsx")
df=pd.DataFrame(data)
# print(df)
plt.violinplot(df["total_bill"])
plt.show()

"""   using local value  """
x=[10,20,30,40,50,60,70,80,90,22,55,66,44,55,22,11,33,99,88,7]

plt.violinplot(x,showmedians=True)
plt.show()


"""...........................stem plot..............................."""

data=[10,20,30,40,50,60,70,80,90]
plt.stem(data)
plt.show()

"""..run external data.."""

data=pd.read_excel("orders_data_last_10_days.xlsx")
df=pd.DataFrame(data)
plt.stem(df["total_bill"])
plt.show()

data=pd.read_excel("orders_data_last_10_days.xlsx")
df=pd.DataFrame(data)
bill=(df.head(50))
plt.stem(bill["total_bill"])            # using stem plot
plt.plot(bill["total_bill"])            # using line plot
plt.show()

