#Simple spam detection
message = "Congratulations! You won a free prize"

if "free" in message.lower():
    print("Possible spam message")

else:
    print("Message looks normal")