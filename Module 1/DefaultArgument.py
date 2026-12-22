def greet(name, message ="Hi!"):
    return f"{message} {name}"

greeting = greet("John", "Welcome")
print(greeting)