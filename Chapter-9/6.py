#Generator with files
#Suppose you have a large text file containing millions of lines.
#You can process one line at a time:
def read_large_file(filename):

    with open(filename, "r") as file:

        for line in file:
            yield line.strip()


for line in read_large_file("large_data.txt"):
    print(line)