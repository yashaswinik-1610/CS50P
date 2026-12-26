camel_case = input("camelCase: ")

print("snale_case: ", end = " ")

for char in camel_case:
  if char.isupper():
    print("_", end = "")
    print(char.lower(), end = "")
  else:
    print(char, end = "")
    
print()
