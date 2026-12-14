READ = 1
WRITE = 2
EXECUTE = 4

user_permissions = 0
print("Початковий стан:", user_permissions, bin(user_permissions))

user_permissions = user_permissions | READ | WRITE
print("Крок 1 (надано READ і WRITE):", user_permissions, bin(user_permissions))

can_execute = (user_permissions & EXECUTE) != 0
print("Крок 2 (є право EXECUTE?):", can_execute)

user_permissions = user_permissions & ~WRITE
print("Крок 3 (вилучено WRITE):", user_permissions, bin(user_permissions))

user_permissions = user_permissions ^ READ
print("Крок 4 (перемкнуто READ):", user_permissions, bin(user_permissions))