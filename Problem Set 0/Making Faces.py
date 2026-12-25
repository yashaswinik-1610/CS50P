def main():
  text = input("Enter a text: ")
  convert(text)

def convert(text):
  print(text.replace(":)", "😊").replace(":(", "☹"))

main()
