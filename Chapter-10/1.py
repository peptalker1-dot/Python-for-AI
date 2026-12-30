#Advanced generator methods
#Generators also support:
#send(): Sends a value into a suspended generator.
def my_generator():

    value = yield "Ready"

    yield f"Received: {value}"


g = my_generator()

print(next(g))
print(g.send(100))