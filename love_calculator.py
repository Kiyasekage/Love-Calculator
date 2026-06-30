print("Welcome to Love Calculator")
name1 = input("Please input your name : ").lower()
name2 = input("Please input your partner's name : ").lower()
partner = [str(strings) for strings in name1]+[str(stringss) for stringss in name2]
count = 0
true_count = 0
love_count = 0
true = ['t','r','u','e']
love = ['l','o','v','e']
for letter in partner:
    if letter in true:
        true_count+=1
    if letter in love:
        love_count+=1
love_score = int(str(true_count)+str(love_count))
if love_score<10 or love_score>85:
    print(f"Your score is {love_score}, you go together like coke and mentos")
elif 40<love_score<70:
    print(f"Your score is {love_score}, you are alright together")
else:
    print(f"Your score is {love_score}")

