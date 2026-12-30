MONTHS = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
]
while True: 
    try: 
        date = input("Date : ")
        if "/" in date:
                mon,day,yr = date.split("/")
                mon = int(mon)
                day = int(day)
                yr = int(yr)
                if 1 <= mon <= 12 and 1 <= day <= 31:
                            print(f"{yr}-{mon:02}-{day:02}")
                            break
                else:
                    pass             
        elif "," in date :
                mon,day,yr = date.replace(",","").split()
                mon = MONTHS.index(mon.title())+1
                yr = int(yr)
                day = int(day)
                if 1<= day <=31:
                    
                    print(f"{yr}-{mon:02}-{day:02}")
                else:
                    pass
                    
        else:
            continue
            
    except (ValueError, EOFError, IndexError):
        pass