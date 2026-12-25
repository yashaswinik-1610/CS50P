x = int(input("Enter x: "))
y = int(input("Enter y: "))
z = input("Enter z (+, -, *, /): ")


if z == "+" :
  print("Expression: ", float(x + y))
elif z == "-" :
  print("Expression: ", float(x - y))
elif z == "*" :
  print("Expression: ", float(x * y))
elif z == "/" :
  print("Expression: ", float(x / y))
else:
  print("Invalid input")
