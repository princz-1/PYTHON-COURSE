# External Module

#API - https://dummyjson.com/products

#Check API and Process

# response = requests.get('https://dummyjson.com/products') NameError: name 'requests' is not defined
# status_code = response.status_code
# print(status_code)


import requests
response = requests.get('https://dummyjson.com/products')
status_code = response.status_code
print(status_code)


print("="*50)

import requests
response = requests.get('https://dummyjson.com/products')
status_code = response.status_code
# print(status_code)
if status_code  == 200:
    print("Processing API.............")
else:
    print("Processing API Failed")



