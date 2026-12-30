#Formatting, Escape Characters, Raw Strings
name, price = "Asha", 49.5
print(f"{name} paid {price:.2f}")     # Asha paid 49.50
print(f"{1234567:,}")                 # 1,234,567
print(f"{name:>10}|{name:<10}|")      # right/left aligned
print(f"{5 + 3 = }")                  # 5 + 3 = 8 (handy for debugging)