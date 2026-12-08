#Самостійна робота №2
#Дисципліна:** Алгоритмізація та основи програмування
#Виконав:** студент групи Б2F501ЗОН26 213з Honcharenko Oleh

READ = 1
WRITE = 2
EXECUTE = 4

user_permissions = 0
print(user_permissions, bin(user_permissions))

user_permissions |= READ | WRITE
print(user_permissions, bin(user_permissions))

can_execute = bool(user_permissions & EXECUTE)
print(can_execute)

user_permissions &= ~WRITE
print(user_permissions, bin(user_permissions))

user_permissions ^= READ
print(user_permissions, bin(user_permissions))
