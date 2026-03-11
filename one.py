'''python code to JSON converstion'''

import json
data= {
    "Name":"vijay",
    "Age" : 65,
    "Skills": ["C","C++","Golang"]
}
json_data= json.dumps(data)
print("JSON converted/ stringified data:", json_data)