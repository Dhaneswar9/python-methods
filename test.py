import pandas as pd

# data=[["harry",34],["sunny",20],["rocky",92]]
# df=pd.DataFrame(data,columns=["name","marks"])
# print(df)

# data={"name":["dhanus","lippak","pranab","deepak"],
#       "rollno":[20,30,21,22]}
# df=pd.DataFrame(data)
# print(df)

"""...................EDA process........................"""
# data=pd.read_excel("data.xlxs.xlsx")
# df=pd.DataFrame(data)
# print(df)
# print(df.head())
# print(df.tail())
# print(df.info())
# print(df.describe())
# print(df.columns)
# print(df.shape)

""".............. data selection and filtering technique.............."""

# import pandas as pd

# data=pd.read_excel("film_data.xlsx")
# df=pd.DataFrame(data)
# print(df.head())
# print(df.describe) # descibe all the values
# print(df.info())
# print(df.describe())  # give infermation about mean max etc
# print(df[["actor","year"]])
# print(df.loc[7,'imdb'])
# print(df.iloc[7,5])

# print(df.loc[0:5,["actor","film","box office (in cr)"]])   # to print sequence of data with slicing

"""find whoseimdb scroe is greater than 7  ?"""
# print(df[df["imdb"]>7])

""" find the only actor name whose imdb score is greater than 9  ?"""
# print(df[df["imdb"]>9]["actor"])

"""find whoseimdb scroe is greater than 7 and the fim is greater than 2020  ?"""
# print(df[(df["imdb"]>7) & (df["year"]>2020)])

"""find whoseimdb scroe is greater than 7 and the fim is greater than 2020 using (querry) key word ?"""
# print(df.query("imdb > 7 and year > 2020")



"""....................... data cleaning and pree processsing....................."""

import pandas as pd
df=pd.read_csv("1745501008647-data_cleaning_sample.csv")
# print(df)
# print(df.isnull())       # returns truee where null value is found
# print(df.isnull().sum()) #count how many null values column wise
# print(df.dropna())         # drop the row having atlist one null value
# print(df.dropna(axis=1))     # drop the column having atlist  oone nulll value
# print(df.fillna(0))          # fill 0 where the value is null

"""  fill the missing value in age as the mean of age"""
# print(df["Age"].fillna(df["Age"].mean()))   

# print(df.fillna(method="bfill"))  # backward fill method (fills the previous value)
# print(df.fillna(method="ffill"))  # foreward fill method (fills the next value)

# print(df.duplicated())   # return true where duplicate value is found
# print(df.drop_duplicates())  # drops all thhe row having duplicate value




"""....................... data transfomation....................."""

import pandas as pd
df=pd.read_excel("film_data.xlsx")
# print(df)
# print(df.sort_values("year"))   # sort acoding to year in acending order
# print(df.sort_values(["year","imdb"]))   # sort acoding to year and imdb score in acending order

# mmake a  fresh data sheet
df2=df.sort_values(["year","imdb"]).copy()
# print(df2)
# df2.reset_index(drop=True)# change with old index value and return a view
# df2.reset_index(drop=True,inplace=True)# change with old index value and save it
# print(df2)

"""................................. grouping and aggrigation........................."""
import pandas as pd

df = pd.DataFrame({
    "Department": ["HR", "HR", "IT", "IT", "Marketing", "Marketing", "Sales", "Sales"],
    "Team": ["A", "A", "B", "B", "C", "C", "D", "D"],
    "Gender": ["M", "F", "M", "F", "M", "F", "M", "F"],
    "Salary": [85, 90, 78, 85, 92, 88, 75, 80],
    "Age": [23, 25, 30, 22, 28, 26, 21, 27],
    "JoinDate": pd.to_datetime([
        "2020-01-10", "2020-02-15", "2021-03-20", "2021-04-10",
        "2020-05-30", "2020-06-25", "2021-07-15", "2021-08-01"
    ])
})  
# print(df)
# print(df.groupby("Department")["Salary"].mean())        # minimum sallery of all department

# print(df.groupby("Department")["Salary"].agg(["mean","max","min"]))    # minimum ,max and avrage sallery of all deppartment

# print(df.groupby("Team")["Salary"].agg(
#     avg_score="mean",
#     high_score="max"
# ) )                             # change the name of the coloum of your own choice
# a=df["Team Avg"] = df.groupby("Team")["Salary"].transform("mean")    # add one column in this table which contain value of mean

# print(df.groupby("Team").filter(lambda x: x["Salary"].mean() > 85))    # filter those rowwho are greatter than minimum salery of 85 



""" ......................................merging.........................................."""


import pandas as pd

employees = pd.DataFrame({
    "EmpID": [1, 2, 3],
    "Name": ["Alice", "Bob", "Charlie"],
    "DeptID": [10, 20, 30]
})

departments = pd.DataFrame({
    "DeptID": [10, 20, 40],
    "DeptName": ["HR", "Engineering", "Marketing"]
})

# print(employees)
# print(departments)
# print(pd.merge(employees,departments ,on="DeptID"))  # inner join  (concider only the given  infermation)

# print(pd.merge(employees,departments ,on="DeptID",how="left"))  # left  join (concider only right infermation)

# print(pd.merge(employees,departments ,on="DeptID",how="right"))  # right  join (concider to right infermation)

# print(pd.merge(employees,departments ,on="DeptID",how="outer"))  # outer  join  (concider all infermation )

"""....concat...."""

df1 = pd.DataFrame({"Name": ["Alice", "Bob"]})
df2 = pd.DataFrame({"Name": ["Charlie", "David"]})

# print(pd.concat([df1, df2],axis=1))    # normal concat

# print(pd.concat([df1, df2],axis=1))   # horizontal concat
# print(pd.concat([df1, df2],axis=0))   # vertical concat  / normal concat



df1 = pd.DataFrame({"Name": ["Alice", "Bob"],"age":[20,25]})
df2 = pd.DataFrame({"Name": ["Charlie", "David"],"score":[254,245]})

# print(pd.concat([df1,df2]))    # concat vartically
# print(pd.concat([df1,df2],axis=1))    # concat horizontally




"""........................................ matplotlib.pyplot..........................................."""


import matplotlib.pyplot as plt
import numpy as np

"""................line chart...................."""

"""...single graph...."""
# years = [1990, 1992, 1994, 1996, 1998, 2000, 2003, 2005, 2007, 2010]
# runs =  [500, 700, 1100, 1500, 1800, 1200, 1700, 1300, 900, 1500]

# plt.plot(years, runs)
# plt.xlabel("years")
# plt.ylabel("runs")
# plt.title("run acoding to year")
# plt.show()

"""...multiple graph.."""


# kohli = [0, 0, 500, 800, 1100, 1300, 1500, 1800, 1900, 2100]
# sehwag = [0, 300, 800, 1200, 1500, 1700, 1600, 1400, 1000, 0]

# plt.plot(years, kohli, label="Virat Kohli")
# plt.plot(years, sehwag, label="Virender Sehwag")

# plt.xlabel("Year")
# plt.ylabel("Runs Scored")
# plt.title("Performance Comparison")
# plt.legend()
# plt.show()

"""...graph with colour and lebels and legends"""

# kohli = [0, 0, 500, 800, 1100, 1300, 1500, 1800, 1900, 2100]
# sehwag = [0, 300, 800, 1200, 1500, 1700, 1600, 1400, 1000, 0]
# years = [1990, 1992, 1994, 1996, 1998, 2000, 2003, 2005, 2007, 2010]
# runs =  [500, 700, 1100, 1500, 1800, 1200, 1700, 1300, 900, 1500] 

# plt.plot(years, runs, color="red", label="tendulkar")
# plt.plot(years, kohli, color="green", label="kohli")
# plt.plot(years, sehwag, color="blue", label="virendra sehwag")

# plt.xlabel("years")
# plt.ylabel("runs")
# plt.legend()
# plt.show()


"""........bar plot........"""

"..single plot..."

# years = [1990, 1992, 1994, 1996, 1998, 2000, 2003, 2005, 2007, 2010]
# runs =  [500, 700, 1100, 1500, 1800, 1200, 1700, 1300, 900, 1500] 

# plt.bar(years,runs,label="tendulkar",color="red")
# plt.xlabel("years")
# plt.ylabel("runs")
# plt.title("tendulkar runs acoding to years")
# plt.legend()
# plt.show()

"""... multiple plot..."""

# kohli = [0, 0, 500, 800, 1100, 1300, 1500, 1800, 1900, 2100]
# sehwag = [0, 300, 800, 1200, 1500, 1700, 1600, 1400, 1000, 0]
# years = [1990, 1992, 1994, 1996, 1998, 2000, 2003, 2005, 2007, 2010]
# runs =  [500, 700, 1100, 1500, 1800, 1200, 1700, 1300, 900, 1500] 

# plt.bar(years,runs,label="tendulkar",color="red", width=1)
# plt.bar(years,kohli,label="koholi",color="blue",width=0.75)
# plt.bar(years,sehwag,label="sehwag",color="green",width=0.5)

# plt.xlabel("years")
# plt.ylabel("runs")
# plt.title("runs comparisson per year")
# plt.legend()
# plt.show()


"""multiple plot with perfection"""

# kohli = [0, 0, 500, 800, 1100, 1300, 1500, 1800, 1900, 2100]
# sehwag = [0, 300, 800, 1200, 1500, 1700, 1600, 1400, 1000, 0]
# years = [1990, 1992, 1994, 1996, 1998, 2000, 2003, 2005, 2007, 2010]
# sachin =  [500, 700, 1100, 1500, 1800, 1200, 1700, 1300, 900, 1500] 

# x=np.arange(len(years))
# width=0.25

# plt.bar(x-width,kohli,width=width,label="kokoli")
# plt.bar(x,sehwag,width=width,label="sehwag")
# plt.bar(x+width,sachin,width=width,label="sachin")

# plt.xlabel("years")
# plt.ylabel("runs")
# plt.title("run comparisson table")

# plt.legend()
# plt.show()

"""...............pie chart....................."""
# # Data
# labels = ["Sachin", "Sehwag", "Kohli", "Yuvraj"]
# runs = [18000, 8000, 12000, 9500]

# plt.title("Career Runs of Indian Batsmen")
# plt.pie(runs, labels=labels,autopct="%.2f")
# plt.show()


"""............stack plot..............."""

# day=[1,2,3,4,5,6,7]
# tv=[4,2,3,6,5,1,3]
# studying=[5,2,3,6,1,5,2]
# playing=[2,5,6,3,4,1,5]
# sleeping=[8,9,5,6,7,4,8]

# labels=["tv","studying","playing","sleeping"]
# colors=["red","yellow","green","blue"]

# plt.stackplot(day,tv,studying,playing,sleeping,labels=labels,colors=colors,alpha=0.4)
# plt.legend(loc="upper right")
# plt.title("data of a student in 1 week")
# plt.xlabel("day")
# plt.ylabel("Hours / day")
# plt.show()

""" ... histogram plot...."""

# age=[1,2,3,5,4,6,9,8,7,4,1,10,20,50,60,30,50,40,80,5,5,69,58,25,23,26,65,69,68,67,45,48,75,85,95,25,35,15,95,96,86,76,42,62,]

# bins=[10,30,50,90,100]
# plt.hist(age,bins=bins,edgecolor="black")
# plt.title("data of pass rate in exam")
# plt.xlabel("marks")
# plt.ylabel("no of students")
# plt.show()

""" ... scatter plot....."""


# time=[1,2,3,4,5,6,7,8,9]
# marks=[10,30,20,40,50,68,90,80,90]

# colour=['red'if score<40 else'green'for score in marks]

# plt.scatter(time,marks,c=colour)
# plt.grid(True)
# plt.xlabel("hours per day")
# plt.ylabel("marks obtain")
# plt.title("student marks acoding to student")
# plt.show()

""".... sub plots...."""

#subplot(column no,row no,plcte no)
""".2 graph."""
# y2015=[100,200,500,400,600,900,100]
# y2016=[300,500,600,900,100,200,500]

# month=["jan","mar","may","jul","aug","oct","dec"]

# plt.subplot(1,2,1)
# plt.plot(month,y2015)
# plt.title("data in 2015")
# plt.xlabel("month")
# plt.ylabel("sales in tons")

# plt.subplot(1,2,2)
# plt.plot(month,y2016)
# plt.title("data in 2016")
# plt.xlabel("month")
# plt.ylabel("sales in tons")
# plt.show()

""".4 graphs at a page."""

# y2015=[100,200,500,400,600,900,100]
# y2016=[300,500,600,900,100,200,500]
# y2017=[200,300,500,600,800,900,200]
# y2018=[200,500,800,900,700,500,600]

# month=["jan","mar","may","jul","aug","oct","dec"]

# plt.subplot(2,2,1)
# plt.plot(month,y2015)
# plt.title("data in 2015")
# plt.xlabel("month")
# plt.ylabel("sales in tons")
# plt.grid(True)


# plt.subplot(2,2,2)
# plt.plot(month,y2016)
# plt.title("data in 2016")
# plt.xlabel("month")
# plt.ylabel("sales in tons")
# plt.grid(True)


# plt.subplot(2,2,3)
# plt.plot(month,y2017)
# plt.title("data in 2017")
# plt.xlabel("month")
# plt.ylabel("sales in tons")
# plt.grid(True)


# plt.subplot(2,2,4)
# plt.plot(month,y2015)
# plt.title("data in 2018")
# plt.xlabel("month")
# plt.ylabel("sales in tons")
# plt.tight_layout()
# plt.grid(True)

# plt.show()