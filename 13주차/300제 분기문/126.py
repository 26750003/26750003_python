## 126

A = input("우편번호: ")
A = A[:3]
if A in ["010", "011", "012"]:
    print("강북구")
elif A in ["014", "015", "016"]:
    print("도봉구")
else:
    print("노원구")
