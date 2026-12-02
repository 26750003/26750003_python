## 127

L = input("주민등록번호: ")
L = L.split("-")[1]
if L[0] == "1" or L[0] == "3":
    print("남자")
else:
    print("여자")
