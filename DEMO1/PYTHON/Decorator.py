#decorator Function
def decor(func):
    def processwar(name):
        if name == "Gamana":
            print(f"{name} handle Python")
        else:
            return func(name)
    return processwar

@decor
def process(name):
    print(f"{name} handle Java")

process("Ayush")
process("Sharan")
process("Gamana")
process("Nikitha")
