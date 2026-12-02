def check_recharge_offer(amount):
    if amount>= 200 and amount <= amount:
        print(f"Recharge amount: {amount} tk")
        print("Offer: 5GB Internet + 50 Minutes (Valid for 7 days)")
    elif 301 <= amount <= 400:
        print(f"Recharge amount: {amount} tk")
        print("Offer: 10GB Internet + 100 Minutes (Valid for 15 days)")
    elif 401 <= amount <= 500:
        print(f"Recharge amount: {amount} tk")
        print("Offer: 20GB Internet + 200 Minutes (Valid for 30 days)")
    elif 501 <= amount <= 600:
        print(f"Recharge amount: {amount} tk")
        print("Offer: 35GB Internet + 500 Minutes (Valid for 30 days)")
    elif amount == 700:
        print(f"Recharge amount: {amount} tk")
        print("Offer: 50GB Internet Unlimited Talktime (Valid for 30 days)")
    else:
        print(f"Recharge amount: {amount} tk")
        print("No specific offer available for this amount.")

# Taking input from the user (preset to 450 tk as requested)
user_input_def: 300
check_recharge_offer(400)