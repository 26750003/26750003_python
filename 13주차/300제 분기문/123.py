## 123

C = {"달러": 1167, "엔": 1.096, "유로": 1268, "위안": 171}
U = input("입력: ")
num, currency = U.split()
print(float(num) * C[currency], "원")
