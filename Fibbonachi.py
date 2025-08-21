END = 120

a = 0
b = 1
for i in range(0, END):
    new = a + b
    a = b
    b = new
print(f"After {END} steps, we hit {new}.\nquitting...")