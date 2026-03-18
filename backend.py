print("hello world")

print("Hello from Buyanaa")

line = []
while True:
    c = int(input("choice 1-3:"))
    if c == 1:
        line.append("marry")
        print(line)
    elif c == 2:
        line.append("kill")
        print(line)
        break
    elif c == 3:
        line.append("kiss")
        print(line)
    else:
        print("invalide choice")
        break