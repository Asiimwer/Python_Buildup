#To satrt a dictionary you use dictionary name : {key: value}
#To search up an item use dictionary name {item}
dict = {}
dict[1] ='One'
dict[2] = 'Two'
dict[3] = 'Three'
dict[4] = 'Four'
print(dict)

#to print certain values
print(dict[1])
print(1 in dict)
print(dict.get('One'))

#This below gives you the keys
for key in dict :
    print(key)
#This below prints out the values . And dict.key() prints out the keys
print (dict.values())

#This below is to print the keys and values
for key in sorted(dict.keys()) :
    print(key,':',dict[key])
#This below lets you print all of the items in tuples.
print(dict.items())

#The del function to delete
del dict[1]
print(dict)