username = "manali"
def func():
    username = "manu"
print(username) #This will print manali only

username = "manali"
def func():
    #username = "manu"
    print(username)
print(username) #This will print manali only
func()

x = 99
def func2(y):
    z = x + y
    return z #return z means send the value stored in z back to wherever the function was called.
result = func2(1)
print(result)