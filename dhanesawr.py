"""#menu card for hotel

menu={
    'coffe':90,
    'pizza':120,
    'meal':90,
    'pasta':60,

}
print("welcome to our resturant")

print("pizza:120\npasta:60\nmeal:90\ncoffe:90")
total_order=0
item_1=input("enter your ist order:")
if item_1 in menu:
    total_order+=menu[item_1]
    print("your item ",item_1,"has been added")
else:
    print("please order something avalaible in our menu")
next_one=input("do you want to order something else (yes/no)")
if next_one=="yes":
    item_2=input("enter your second order")
    if item_2 in menu:
        total_order+=menu[item_2]
        print(item_2,"has been added to your order")
    else:
        print("plesse order something that are avalsible in our menu")
else:
    print("your total amount of order is to pay",total_order)
"""

#fuctions
# name="my name is dhaneswar"
# print(name.endswith("war"))
# print(name.endswith("or"))
# print(name.capitalize())
# print(name.replace("d","D"))
# print(name.find("d"))
# print(name.count("a"))    
 

"""dictonary"""

name={
    "nsme":["dhaneswar","biswal"],
    "sec":"ds",
    "sub":{
        "math":60,
        "phy":50,
        "py":20,
    },
    "age":20,
    "height":6,
}
# print(name.keys())
# print(name.values())
# print(name.items())
# print(name.get("sub"))
"""name.update({"address":"chandbali"})
print(name)"""
# update with variable
"""c={"collage":"gita"}
name.update(c)
print(name)"""


#...............................................................qustion and answer........................................................
import random
name="apple", "bicycle", "cherry", "dolphin", "elephant", "flamingo", "guitar", "honey", "igloo", "jacket", "kiwi", "lemon", "mountain", "notebook", "orange", "pencil", "quilt", "robot", "sunflower", "tiger", "umbrella", "vase", "window", "xylophone", "yacht", "zebra", "apricot", "basketball", "candle", "drum", "eagle", "fountain", "glove", "hat", "insect", "jelly", "kitchen", "lighthouse", "music", "necklace", "ocean", "penguin", "quasar", "ruler", "snowflake", "television", "unicorn", "violin", "whistle", "xenon", "yogurt", "zoo", "anchor", "bridge", "cactus", "desk", "envelope", "fish", "grape", "heron", "island", "joker", "kiwi", "leaf", "mango", "notebook", "octopus", "puzzle", "quiche", "rose", "spider", "teapot", "ufo", "vortex", "whale", "x-ray", "yarn", "zucchini"


qustion=(" ","which is the national bird of india","which is the national flag of india ","which is the fastest animal in the world","fastest car in the world","which is known as the silver city of india","which is known as the pink city of india","which is known as the future of india","who is the precident of india in 2024","who is the pm of odisha in 2024")


amount=0
print("....................................play and win cash.....................................")
answer=("","peacock","tiranga","cheeta","bugati","Cuttack","Jaipur","Bangalore","Droupadi Murmu","Naveen Patnaik")
for i in range(1,10):


    print(i,"your qustion is",qustion[i])
    print("  choose the answer from a,b,c,d: ")

    
    a=random.choice(name)
    print("  a.",a)
    b=random.choice(name)
    print("  b.",b)
    c=answer[i]
    print("  c.",c)
    d=random.choice(name)
    print("  d.",d)
    choice1=input("  enter the answer : ")
    if(choice1=='c' or choice1==answer[i]):
        print("  congratulation you won !   ")
        print("!!!you own!!!=100000")
        amount=amount+100000
        print("you totaly won =",amount)
        choice=input("enter the choice to continue if yes press (y or Y) if no press any other key : ")
        if(choice=='y'or'Y'):
            i=i+1
        else:
            print("your wining amount is ",amount)
    else:   
        print("    !  you failed    !")
        print(" ")
        break


if(amount!=0):
    print("........! congralution  !........")
    print("")
    print("your wining amount is =",amount)
    print(" ")
    print("........thanks for playing......")
else:
    print("better luck next time.........")




        
    
   

    
