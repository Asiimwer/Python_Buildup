#Here we are learning how to read and write files
#We use r to read f = open(filename,r) and we use w to right and a to append to file

with open('meeting.txt', 'rt',encoding='utf-8') as f:
    content = f.read()
    print(content)

#To write into the file 
with open('meeting.txt','at',encoding='utf-8') as k:
    k.write("9. This was written in python to confirm it works \n")

with open('meeting.txt', 'rt',encoding='utf-8') as f:
    content = f.read()
    print(content)
    
#This below iterrates through the file conten
w = open('meeting.txt', 'rt',encoding='utf-8')
for line in w:
    print(line, end='')