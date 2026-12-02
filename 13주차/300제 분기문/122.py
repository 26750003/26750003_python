## 122

S = input("score: ")
S = int(S)
if 81 <= S <= 100:
    print("grade is A")
elif 61 <= S <= 80:
    print("grade is B")
elif 41 <= S <= 60:
    print("grade is C")
elif 21 <= S <= 40:
    print("grade is D")
else:
    print("grade is E")
