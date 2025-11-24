name=input("Enter name : ")
newm=name.split("=")
print(newm)
print("index   0   ",newm[0])

print("index    1   ",newm[1])

print("index   2   ",newm[2])


check=input("Enter number to check availability of name : ")
if check==newm[0]:
    print("yes")