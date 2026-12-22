import string
def check_password(pwd):
    score=0
    tips = []
    if len(pwd)>=8:
        score+=1
    else:
        tips.append("Use at least 8 characters")
    if any(c.islower() for c in pwd):
        score +=1
    else:
        tips.append("Add a lower case letter")
    if any(c.issuper() for c in pwd):
        score +=1
    else:
        tips.append("Add a upper case letteer")
    if any(c.isdigit() for c in pwd):
        score +=1
    else:
        tips.append("Add a digit")
    if any(c in string.punctuation for c in pwd):
        score +=1
    else:
        tips.append("Add a special character")
    level = {5:"Strong",4:"Good",3:"Medium"}
    return score,level.get(score,"Weak"),tips
pwd = input("Enter Password:")
score,level,tips=check_password(pwd)
print("Score:",score,"/5->",level)
for t in tips:
    print("-",t)