import json
import sys
import requests

if len(sys.argv)!=2:
    sys.exit("Invalid Entry ")
search_term = sys.argv[1].replace("_"," ")
url = "https://emoji.family/api/emojis"
response = requests.get(url, params={"search": search_term})
data = response.json()

if data: 
    print(data[0]["emoji"])
else: 
    print("No emoji found")  