'''converted JSON -> python'''

import json
json_data='{"name":"bala","age":22,"skills":["python","sql"]}'
data=json.loads(json_data)
print("name:",data["name"])
print("name:",data["skills"])