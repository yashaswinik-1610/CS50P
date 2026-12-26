def main():
  Amount_Due = 50
  Accepted_Coins = [25, 10, 5]

  while Amount_Due > 0:
    print(f"Amount Due: {Amount_Due}")
    Insert_Coin = int(input("Insert Coin: "))
    if Insert_Coin in Accepted_Coins:
      Amount_Due -= Insert_Coin
  print(f"Change Owed: {Amount_Due}")
  
main()
