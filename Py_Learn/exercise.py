def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    start_string = s[:2].isalpha()
    has_6max = 2<= len(s) <= 6
    is_alphanumetic = s.isalnum()
    if not(start_string and has_6max and is_alphanumetic):
           return False
    
    for x in range(len(s)):
           if s[x].isdigit():
                if s[x] == '0':
                    return False
                if not s[x:].isdigit():
                     return False                    
                break

    
    return True

main()
