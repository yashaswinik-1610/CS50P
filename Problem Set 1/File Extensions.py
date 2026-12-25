name = input("Enter a file name: ").strip().lower()

if name.endswith(".gif"):
  print("Image/gif")
elif name.endswith(".jpg"):
  print("Image/jpg")
elif name.endswith(".jpeg"):
  print("Image/jpeng")
elif name.endswith(".png"):
  print("Image/png")
elif name.endswith(".pdf"):
  print("application/pdf")
elif name.endswith(".txt"):
  print("text/plain")
elif name.endswith(".zip"):
  print("application/zip")
else:
  print("application/octet-stream")
