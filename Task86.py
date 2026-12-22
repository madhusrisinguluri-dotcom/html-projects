maths=int(input("Enter maths marks: "))
jv=int(input("Enter java marks: "))
ds=int(input("Enter data structure marks: "))
os=int(input("Enter operating system: "))
wt=int(input("Enter web technologies: "))
total=maths+jv+ds+os+wt
avg = total / 5
if avg >= 90:
    grade = "A"
elif avg >= 75:
    grade = "B"
elif avg >= 60:
    grade = "C"
elif avg >= 35:
    grade = "D"
else:
    grade = "F"
result = "Pass" if avg >= 35 else "Fail"
print("Total =", total)
print("Average =", avg)
print("Grade =", grade)
print("Result =", result)