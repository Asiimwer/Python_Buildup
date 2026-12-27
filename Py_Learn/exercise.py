camel_case = input("Input word : ")
new_format = ""
for letter in camel_case:
    if letter.isupper():
        new_format += "_" + letter.lower()
    else: 
        new_format += letter

snake_case = new_format
print(snake_case)
 