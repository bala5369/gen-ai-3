'''read and write a json file using python code of a persons details'''
import json
person ={
    "Name": "bala vardhan",
    "Age": 21,
    "City": "Kadapa",
    "Hobbies":["reading","playing","sleep"],
    "Address":{
        "Door.no.":4-1-60,
        "Street":"Nr.palli",
        "Pincode": 516215,
        "State":"Andhra Pradesh",
    },
    "Marks":[85,95,90,None]}
with open("bala_data.json","w", encoding="utf-8")as file :
    json.dump(person,file,indent=2)
print("person details saved to bala_data.json")
print()
