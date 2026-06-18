name=input("enter your name:")
marathi=int(input("enter marathi marks :"))
english=int(input("enter english marks:"))
maths=int(input("enter  math marks :"))
history=int(input("enter history marks : "))
geography=int(input("enter your geograpy marks:"))
total=marathi+english+maths+history+geography
percentage=(total/500)*100
if percentage>=90:
    grade="A+"
elif percentage>=80:
    grade="A"
elif percentage>=70:
    grade="B"
elif percentage>=60:
    grade="C"
elif percentage>=35:
    grade="D"
else:
    grade="F"

print("-----student report card-----")
print("student name=",name)
print("total marks=",total)
print("percentage=",percentage)
print("grade=",grade)
