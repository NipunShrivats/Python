
file = open("mast.txt", "r")
data = file.read()
print("->", data.upper())

if "live" in data:
    print("Its present")