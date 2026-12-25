answer = input("What is the answer for 'Great Question of Life, the Universe and Everything' ?")

match answer:
  case "42" | "Forty-Two" | "Forty Two" | "FortyTwo" | "forty-two" | "forty two" | "fortytwo":
    print("Yes")
  case _:
    print("No")
