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
                return s[x] != '0'
           if not s[x:].isdigit():
                  return False                    
           break
    return True

main()
#RULES :
# All number plates must start with at least two letters.
# Number plates may contain a maximum of 6 characters (letters or numbers) and a minimum of 2 characters
#Numbers cannot be used in the middle of a plate; they must come at the end. For example, AAA222 would be an acceptable … vanity plate; AAA22A would not be acceptable. The first number used cannot be a ‘0’.
#No periods, spaces, or punctuation marks are allowed.