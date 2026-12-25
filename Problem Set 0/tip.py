def main():
  dollar = dollar_to_float(input("How much was the meal? "))
  percent = percent_to_float(input("What percentage would you like to tip? "))
  tip = dollar * percent
  print(f"Leave ${tip:.2f}")

def dollar_to_float(dollar):
  dollar = dollar.removeprefix("$")
  return float(dollar)

def percent_to_float(percent):
  percent = percent.removesuffix("%")
  return float(percent)/100

main()
