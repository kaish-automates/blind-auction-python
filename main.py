import art
print(art.logo)

user_name = input("What is your name?: \n")
bid_amount = float(input("What is your bid?: $ \n"))
more_bidders = input("Are there any other bidders? Type 'yes' or 'no'. \n").lower()

records = {user_name : bid_amount}

bidders_coming = True
while bidders_coming:
    if more_bidders == "yes":
        print("\n" * 100)
        user_name = input("What is your name?: \n")
        bid_amount = float(input("What is your bid?: $ \n"))
        records[user_name] = bid_amount
        more_bidders = input("Are there any other bidders? Type 'yes' or 'no'. \n").lower()
    else:
        bidders_coming = False

highest_bid = 0
winner = ""
for entries in records:
    bids = records[entries]
    if bids > highest_bid:
        highest_bid = bids
        winner = entries

print(f"The winner is {winner} with a bid of ${highest_bid}")