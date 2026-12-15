#4. Regular Expressions (re)
#Regex finds patterns in text.
import re

text = "Call 98765-43210 or 91234-56789"

re.search(r"\d{5}-\d{5}", text).group()   # '98765-43210' (first match)
re.findall(r"\d{5}-\d{5}", text)          # both numbers
re.sub(r"\d", "#", "Room 42")             # 'Room ##'
re.match(r"^\w+@\w+\.\w+$", "a@b.com")    # matches -> valid-looking email