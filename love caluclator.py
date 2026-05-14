your_name=str(input("enter your name: ")).lower()
partner_name=str(input("enter partner name: ")).lower()
combine_str= your_name + partner_name
t = combine_str.count("t")
r = combine_str.count("r")
u = combine_str.count("u")
e = combine_str.count("e")
true =t + r + u + e
l = combine_str.count("l")
o = combine_str.count("o")
v = combine_str.count("v")
e = combine_str.count("e")
love= l + o + v + e
love_score= int(str(true)+ str(love))
if love_score<10 or love_score >90:
    print(f"your score is ",love_score, " and you go together like coke and mentos")
elif love_score>=40 and love_score<=50:
    print(f"your score is ",love_score,"and you are alrigth together")
else:
    print(f" your score is",love_score,"and you both are made for eachother")