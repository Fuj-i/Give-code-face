transfer_amount = float(input("Enter transfer amount (GH₵): "))

if transfer_amount <= 0:
    print("\nInvalid transaction!")
    print("Please enter an amount greater than GH₵0.")

else:
    if transfer_amount <= 100:
        transaction_fee = 1.00

    elif transfer_amount > 100 and transfer_amount <= 500:
        transaction_fee = 2.00

    elif transfer_amount > 500 and transfer_amount <= 1000:
        transaction_fee = 5.00

    else:
        transaction_fee = 10.00

    total_amount = transfer_amount + transaction_fee

    print("\n========== TRANSACTION SUMMARY ==========")
    print("Transfer Amount: GH₵", format(transfer_amount, ".2f"))
    print("Transaction Fee: GH₵", format(transaction_fee, ".2f"))
    print("-----------------------------------------")
    print("Total Amount: GH₵", format(total_amount, ".2f"))
    print("Transaction successful!")
    print("=========================================")
