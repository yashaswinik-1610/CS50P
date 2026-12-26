text = input("Input: ")

for char in text:
  if char.lower() == "a" or char.lower() == "e" or char.lower() == "i" or char.lower() == "o" or char.lower() == "u":
    text = text.replace(char, "")

print("Output: ", text)
