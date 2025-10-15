# for i in range(1,6):
#     for j in range(i):
#         print("*",end=" ")
#     print()

# for l in range(6,0,-1):
#     for k in range(l):
#         print("*",end=" ")

    

# for i in range(1,11):
#     for j in range (1,i):
#         print(i*j,end=" ")
#     print()


# a=input("enter the string")
# print(a[::-1])

# a="akhsdgcik"
# print(a.isdigit())


# a="dhaneswaar"
# b=(a[::-1])
# if(a==b):
#     print("is palindrome")
# else:
#     print("not palindrome")


# b=" i am a boy"
# vowels=0
# for i in b :
#     if i=="a" or i=="e" or i=="i" or i=="o" or i=="u":
#         vowels+=1
# print(f"the count of voules are {vowels}")

# a="kagb jhgv kjhgk jhv"
# b=a.title()

# if a==b:
#     print("true")
# else:
#     print("false")



# a=["apple","banana","grapes","papaya"]
# a[0],a[3]=a[3],a[0]
# print(a)

# a.insert(2,"lichi")
# print(a)

# a.pop(3)
# print(a)

# a=[10,20,30,40,50,60]
# mul=1
# for i in a:
#     mul*=i
# print(mul)

# print(max(a))
# print(min(a))
# a.sort()
# print(a)

# A={"a":1,"b":2,"c":3,"d":4,"e":5,"f":6}

# product=1
# for i in A:
#     product*=(A[i])


# A={"banana":300,"apple":600,"rose":30,"papaya":500}
# A=sorted(A.keys())
# print(A)

# import datetime

# x=datetime.datetime.now()
# print(x)
#import random as r

# a=r.randint(1,10)
# b="hello","hii","why","by"
# a=r.choice(b)
# print(a)

# ................................................ advance  functions....................................


# ............................................."  num py  "....................................................


# import numpy as np

# a=np.array([10,20,30,40,50,60])
# b=np.array([60,50,40,30,20,10])

# print(a)
# print(b)
# print(a+b)
# print(a*b) 

# c=np.array([[10,20,30],[10,20,30],[10,20,32]])
# print(c)
# print(np.shape(c)) #to find the shape of array
# print(np.ndim(c))  #to find the dimention
# print(np.size(c)) # to find the total size
# print(c.dtype)  # to find the type of intiger
# print(c.astype(int))  #to convert its type


#.......................... addition,............................

# arr1=np.array([[10,20,30],[30,20,10]])
# arr2=np.array([[20,50,60],[50,30,60]])
# arr3=np.array([2])

# #addition
# print(arr1+arr2)
# print(np.add(arr1,arr2))

# #subtraction
# print(arr1-arr2)
# print(np.subtract(arr1,arr2))

# # multipiction
# print(arr1*arr2)
# print(np.multiply(arr1,arr2))

# # devide
# print(arr1/arr2)
# print(np.divide(arr1,arr2))

# #power
# print(np.pow(arr1,arr3))

# # squre root
# print(np.sqrt(arr1))

#................... concartitation...............

# arr1=np.array([[10,20,30],[30,20,10]])
# arr2=np.array([[20,50,60],[50,30,60]])
# arr3=np.array([2])

# print(np.concatenate([arr1,arr2]))  # to add like a string
# print(np.concatenate([arr1,arr2],axis=0)) # to add like a string  /vertically
# print(np.concatenate([arr1,arr2],axis=1)) # to add horrimtal
# print(np.hstack([arr1,arr2]))             # to add horizeontally
# print(np.vstack([arr1,arr2]))             # to add vertacally


#......................... split function.....................

# arr1=np.array([[10,20,30],[30,20,10]])
# arr2=np.array([[20,50,60],[50,30,60]])

# b=np.array_split(arr1,3)  # here the "arr1" is the varaible and "3" is the how many parts you want to split
# print(b)
# print(b[1])   # slicing


# ....................... append ,delete,insert...............

# print(np.append(arr1,20))  # to add the value in last

# print(np.insert(arr1,2,[100,50],axis=1)) # to add in a 2d manner in its index  (variable,index,value)

# print(np.insert(arr1,2,[100,50]))    # to add the value in its special index    (variable,index,value)

#print(np.delete(arr1,2))              # delete in the index position



#......................... sort , search and filter .............

# arr2=np.array([[5,6,7,4,3,5],[5,3,8,4,2,8]])

# print(np.sort(arr2)) # to sort in assending order
# find=np.where(arr2%2==0)
# print(find)


# ..........................  other functions  .....................

# arr1=np.array([10,20,30,40,50,60,70,80,90])
# print(np.sum(arr1))
# print(np.max(arr1))
# print(np.min(arr1))
# print(np.size(arr1))
# print(np.mean(arr1))
# print(np.cumsum(arr1))      # add the before value to the value
# print(np.cumprod(arr1))     # sum the before value to the value


# to calculate the price of things and sum to total value

# a=[100,150,200,250,300]
# b=[10,50,30,20,5]
# price=np.array(a)
# quantity=np.array(b)

# #print(price,"\n",quantity)
# c=np.cumprod([price,quantity],axis=0)         # to multipy in axis wise value
# print(c[1].sum())                             # to sum all the value in index 1 

# .........statical function..............

# a=[10,20,50,30,40,60,70,50,90,80] 
# import statistics as st
# data=np.array(a)
# print(np.mean(data))       # sum of elemnt divided by no of elemet
# print(np.median(data))     # midele element after shorted 
# print(st.mode(data))       # most repeted number in the value
# print(type(data))
# print(np.std(a))           # diffrence between mean to max
# print(np.var(a))           # squre of standard deaviation


# price=np.array([100,120,130,140,150,160])
# sales1=np.array([10,20,30,40,50,60])
# sales2=np.array([50,20,10,5,3,1])

# print(np.corrcoef(price,sales1))   # cofficient of corelation when there is no negetive output (means if the price of the product increase then the sales also increase respectivelly)

# print(np.corrcoef(price,sales2))   # if the value is nagative then there is a negetive corelation



#......................................................pandas.............................................,...........

import pandas as pd

# a={"name":["dhaneswar","deepesh","abinash","alok"],
#    "roll no":[31,30,10,9],"marks":[500,400,300,200]}     # proces to create a data sheet using python
# data1=pd.DataFrame(a)           # convert the dictonary to data frame of pandas
# print(data1)

# data=pd.read_csv("customers-100.csv")   # import data from csv file
# print(data)

# data2=pd.read_excel("College_Data.xlsx")  # import data from excell file
# print(data2)

# data3=pd.read_excel("college_data_stu.xlsx")
# print(data3)

# print(data3.head(20))        # to print 1st 20 data
# print(data3.tail(20))        # to print last 20 data

# print(data3.info())
# b=data3.describe()
# print(b)                       # description about the data (mean,max,standard deaviation and etc)

# print(data3.isnull().sum())      #to find the sum of null value
# print(data3.isnull())            #to find the null value  (true = null value,false = not null)


# print(data3.shape)               # print the rows and columns of data
# print(data3.columns)             # prints all the colums name
# print(data3.dtypes)              #it gives the types of each column

# print(data3.loc[1])                # to print the single value of this document

# print(data3.tail(n=1))              # to print the last data
# print(data3.head(n=1))              # print the 1st data

# print(data3.loc[[0,99,999]])          # to print the specific data that we want by indexing

# print(data3.iloc[9])                   # to print the next element of that index
# print(data3.iloc[-1])                   # to acess the last row by using iloc
# print(data3.iloc[[0,99,999]])
# subset=data3.iloc[:,[2,4,-1]]
# print(subset.head())

# small_range=list(range(5))
# print(small_range)
# subset=data3.iloc[:,small_range]
# print(subset.head())                        # to find the data using iloc and head

# print(data3.iloc[42,0])

# print(data3.iloc[[0,99,999],[0,3,5]])       # print the 1st,100th and 1000th rows from 1st 4th and 6th column
# print(data3.iloc[10:15,[0,3,5]])            # print the that we are given 10 to 15 rows from 1st 4th and 6th column


import numpy as np
# data=pd.read_excel("student_data.xlsx")
# print(data)
# print(data["Name"].duplicated().sum())     # to find the duplicat value in names
# print(data.drop_duplicates("Name"))        # to remove the duplicate value
"""....................... handelling null value..........................."""
# print(data.isnull().sum())                   # to find the sum of null value
# print(data.isnull())                         # to find the null value
# print(data.dropna())                         # drops the data contaning null value
# print(data.replace(np.nan,300))              # replace the null value with 300
# data["sallery"]=data["sallery"].replace(np.nan,300)  
# print(data)                                          # replace the null value with 300 in the column sallery

# print(data.fillna(method="ffill"))                   # fill the null value with foreward fill
# print(data.fillna(method="bfill"))                   # fill the null value with backward fill

"""..........................column transfermation....................................."""
# import pandas as pd
# data=pd.read_excel("Employees.xlsx")
# print(data)
# print(data.isnull().sum())  
# data.loc[(data["Job Rate"]==1),"job pirorites"]=" not secure"      # for creating a new column and add the datas as per the givendata
# data.loc[(data["Job Rate"]>1),"job pirorites"]="secure" 
# data["full name"]=data["First Name"].str.capitalize() +" "+ data["Last Name"].str.capitalize()    #to add two columns and write in one table

# data["bonous"]=(data["Monthly Salary"]*100)/20    # for calculating a bonous on the bassis of the sallery in  new column


# print(data.head(20))


""" ............................group by..................................................."""
# import pandas as pd
# data=pd.read_excel("Employees.xlsx")
# print(data.head(10))
# print(data.isnull().sum())
# Department  Gender 
# data1=data.groupby(["Department","Gender"]).agg({"First Name":"count"})      # count the names on the basis of department with gender 
# print(data1)

"""......................... merge join and concartinate ......................................"""

# import pandas as pd
# data=pd.read_excel("Employees.xlsx")

# data1={"emp id":[101,102,103,104,105,106,107],
# "name":["deepal","deepesh","dhanus","dibya","alok","goutam","deepankar"],
# "age":[20,30,40,23,25,26,24]}                                   # creating a data 
# data2={"emp id":[101,102,103,104,105,106,107],
# "sallery":[30000,20000,40000,50000,60000,42000,80000]}

# df1=pd.DataFrame(data1)
# df2=pd.DataFrame(data2)                                      # convert data into data frames

# # print(df1)
# # print(df2)

# print(pd.merge(df1,df2,on="emp id"))                        # join the two dataframe on the basis of emp id

# data1={"emp id":[101,102,103,104,105,106,107],
# "name":["deepak","deepesh","dhanus","dibya","alok","goutam","deepankar"],
# "age":[20,30,40,23,25,26,24]}  

# data2={"emp id":[108,109,110,111,112,113,114],
# "name":["sneha","manisha","babaul","ruli","omm","tapas","shyam"],
# "age":[20,30,40,23,25,26,24]}  

# df1=pd.DataFrame(data1)
# df2=pd.DataFrame(data2)

# # print(pd.concat([df1,df2]))                                  # to concartinate two datasets

""" .............................compair ................................"""

# import pandas as pd

# data={"products":["mango","apple","banana","grapes","papaya"],
# "price":[100,250,50,60,20],
# "quantity":[100,200,500,300,200]}

# data1=pd.DataFrame(data)                               # converting data into data frames
# print(data1)

# data2=data1.copy()
# # print(data2)
# data2.loc[0,"price"]=120                                 # change the data value
# data2.loc[1,"price"]=190
# data2.loc[2,"price"]=40
# data2.loc[3,"price"]=100
# data2.loc[0,"quantity"]=150
# data2.loc[1,"quantity"]=300
# data2.loc[2,"quantity"]=300
# data2.loc[3,"quantity"]=100

# print(data2)
# print(data1.compare(data2))                                   # compair the data having changes
# print(data1.compare(data2,align_axis=0))                      # compair with respect to axis
# print(data1.compare(data2,keep_equal=True))                      # compair with respect to keys which one is changes
# print(data1.compare(data2,keep_shape=True))                      # compair all having changes or not changes
# print(data1.compare(data2,keep_shape=False))                      # compair all having changes 


"""......................pandas pivoting and melting dataframes....................................."""

# import pandas as pd
# data={"keys":["k1","k2","k3","k4"],
# "names":["asish","babul","deepak","deepesh"],
# "house":["bbsr","bdk","ctc","kdp"]}

# data1=pd.DataFrame(data)
# # print(data1)
# print(data1.pivot("keys","names","house"))

""" ..................................................math plotlib.........................................."""

""".......................py plot....................."""

# import matplotlib.pyplot as plt
# import pandas as pd

# x=[10,20,30,25,15]
# y=["part1","part2","part3","part4","part5"]
# color=["red","yellow","green","blue"]

# plt.bar(x,y)                                         # to plot a bargraph
# # plt.bar(x,y,colour="red")                          # to plot a bargraph with color
# # plt.bar(x,y,color=color)                           # to plot a bargraph with color with multiple colur format
# plt.xlabel("dn sales")                               # lebel name of x axis
# # plt.xlabel("dn sales",fontsize=10)                 # lebel name of x axis with font size
# plt.ylabel("report")                                 # lebel name of x axis
# # plt.ylabel("report",fontsize=10)                   # lebel name of x axis with font size
# plt.title("sales on january 2025")                   # lebel name of  pichart
# # plt.title("sales on january 2025",fontsize=10)     # lebel name of  pichart with font size

# plt.show()                                         # to show the result of pichart


"""# ORDERNUMBER             0
# QUANTITYORDERED         0
# PRICEEACH               0
# ORDERLINENUMBER         0
# SALES                   0
# ORDERDATE               0
# DAYS_SINCE_LASTORDER    0
# STATUS                  0
# PRODUCTLINE             0
# MSRP                    0
# PRODUCTCODE             0
# CUSTOMERNAME            0
# PHONE                   0
# ADDRESSLINE1            0
# CITY                    0
# POSTALCODE              0
# COUNTRY                 0
# CONTACTLASTNAME         0
# CONTACTFIRSTNAME        0
# DEALSIZE """ 
# data=pd.read_csv("Auto Sales data.csv")
# pd.DataFrame(data)                                                   # convert data into data frames
# # print(data)

# plt.bar(data["COUNTRY"],data["ORDERNUMBER"])
# plt.show()


import numpy as np

# v1 = np.array([2 + 3j])  # Convert to NumPy array
# v2 = np.array([4 + 5j])  # Convert to NumPy array

# print(np.dot(v1, v2))  # Correctly computes the dot product


"""      ............... bar plot......................"""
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
# data=pd.read_excel("orders_data.xlsx")
# df=pd.DataFrame(data)
# # print(df)

# # plt.bar(df["payment_mode"],df["total_bill"])
# group=df.groupby("payment_mode")["total_bill"].sum()                # to group the value in orer of (which,on the basis ,how)
# plt.bar(group.index,group.values)
# plt.show()
# # print(group)
# # plt.show()

""".............line plot..................."""
# x=["day1","day 2","day 3","day 4","day 5","day 6"]
# y=[500,600,210,250,100,900]
# plt.plot(x,y)                           # to create the line plot in between x and y axis
# # plt.plot(x,y,marker="0")              # for giving the marker in the point
# plt.show()


# for multiple datas
# x=["day1","day 2","day 3","day 4","day 5","day 6"]
# y=[500,600,210,250,100,900]
# y1=[700,500,100,290,50,800]

# plt.plot(x,y,color="red",label="day1",marker="*")            # data1
# plt.plot(x,y1,color="blue",label="day2",marker="d")          # data2
# plt.legend()
# plt.show()

# data=pd.read_excel("orders_data_last_10_days.xlsx")
# df=pd.DataFrame(data)

# # plt.plot(df["total_bill"],df["date"])
# group=df.groupby("date")["total_bill"].sum()
# print(group)
# plt.plot(group.index,group.values,marker="*")
# plt.show()


"""................ scatter plot........................"""

# import numpy as np
# x=np.random.randint(1,10,50)
# y=np.random.randint(2,100,50)
# # print(x)
# # print(y)
# plt.scatter(x,y,color="colours")
# plt.show()



""".................pie plot......................................."""

# brands=["apple","redmi","oppo","nokia","asus"]
# x=[40,20,10,15,15]

# plt.pie(x,labels=brands,autopct="%.2f")
# plt.show()

""" for using external data..."""
# data=pd.read_excel("orders_data_last_10_days.xlsx")
# df=pd.DataFrame(data)
# # print(df)
# group=df.groupby("payment_mode")["total_bill"].sum()
# # print(group)
# plt.pie(group,labels=group.index,autopct="%.2f")
# plt.show()

"""........................box plot......................""" 

# data=pd.read_excel("orders_data_last_10_days.xlsx")
# df=pd.DataFrame(data)
# # print(df)
# plt.boxplot(df["total_bill"])
# plt.show()


"""............................histogram plot......................."""


# import matplotlib.pyplot as plt
# import numpy as np

# # Generating random data
# data = np.random.randn(1000)  # 1000 random numbers from a normal distribution

# # Creating the histogram
# plt.hist(data, bins=30, edgecolor='black')

# # Adding labels and title
# plt.xlabel("Value")
# plt.ylabel("Frequency")
# plt.title("Histogram Example")

# # Display the plot
# plt.show()

""" ....outer data...."""
# data=pd.read_excel("orders_data_last_10_days.xlsx")
# df=pd.DataFrame(data)
# print(df)
# plt.hist(df["total_bill"],bins=20,edgecolor="black")
# plt.show()


""" ........................ violin plot.........................."""


""" .. using external values .."""
# data=pd.read_excel("orders_data_last_10_days.xlsx")
# df=pd.DataFrame(data)
# # print(df)
# plt.violinplot(df["total_bill"])
# plt.show()

"""   using local value  """
# x=[10,20,30,40,50,60,70,80,90,22,55,66,44,55,22,11,33,99,88,7]

# plt.violinplot(x,showmedians=True)
# plt.show()


"""...........................stem plot..............................."""

# data=[10,20,30,40,50,60,70,80,90]
# plt.stem(data)
# plt.show()

"""..run external data.."""

# data=pd.read_excel("orders_data_last_10_days.xlsx")
# df=pd.DataFrame(data)
# plt.stem(df["total_bill"])
# plt.show()

# data=pd.read_excel("orders_data_last_10_days.xlsx")
# df=pd.DataFrame(data)
# bill=(df.head(50))
# plt.stem(bill["total_bill"])            # using stem plot
# plt.plot(bill["total_bill"])            # using line plot
# plt.show()



""" ......................... stack plot............................."""

import matplotlib.pyplot as plt

# # Sample data
# time = [8, 10, 12]  # Time in hours
# study = [1, 2, 3]
# exercise = [0.5, 1, 1.5]
# entertainment = [0.5, 0.5, 1]

# # Create stack plot
# plt.stackplot(time, study, exercise, entertainment, labels=["Study", "Exercise", "Entertainment"], alpha=0.7)

# # Labels and legend
# plt.xlabel("Time (Hours)")
# plt.ylabel("Hours Spent")
# plt.title("Daily Activity Distribution")
# plt.legend()

# # Show plot
# plt.show()

"""...........................step plot.........................................."""


# days=["day1","day2","day3","day4","day5","day6"]
# y=[200,500,100,300,50,900]
# plt.step(days,y)
# plt.show()


"""................ to save the chats................"""

# days=["day1","day2","day3","day4","day5","day6"]
# y=[200,500,100,300,50,900]
# plt.step(days,y)
# plt.savefig("plot.png")
# plt.show()





"""..................................................     sea born   ......................................."""

# import seaborn as sea
# data={"days":["day1","day2","day3","day4","day5","day6"],
#       "nop":[10,20,15,20,30,50]}
# df=pd.DataFrame(data)
# sea.lineplot(data=data,x="days",y="nop",marker="d")
# plt.show()
# # print(df)