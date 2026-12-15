#String Methods
text = "  Hello, World  "

text.strip()                # 'Hello, World'  (removes outer spaces)
text.lower()                # '  hello, world  '
text.upper()                # '  HELLO, WORLD  '
text.replace("World", "Py") # '  Hello, Py  '
text.find("World")          # 8  (index, or -1 if not found)

"a,b,c".split(",")          # ['a', 'b', 'c']
"-".join(["a", "b", "c"])   # 'a-b-c'

"python".startswith("py")   # True
"abc123".isalnum()          # True
"hello world".title()       # 'Hello World'
"hello".count("l")          # 2