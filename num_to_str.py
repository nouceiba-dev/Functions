x = 1234
# if we make len(x) we find error because we use the function (len) only with string;so here we must use the function (str)to change integer to string like this:

len(str(x))
print(len(str(x)))

# ex:
pin_number = input("Enter your PIN number: \n")

print(len(pin_number))

# Check data types:

print(type(3)) # => < class 'int'>

print(type("3")) # => < class 'str'>

print(type(3.4)) # => < class 'float'>

print(type(True)) # => < class 'bool'>