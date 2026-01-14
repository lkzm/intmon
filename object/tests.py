from django.test import TestCase
import requests
import json
# Create your tests here.
re = requests.get('https://monitoringapi.solaredge.com/sites/list?sortProperty=name&sortOrder=ASC&api_key=8C7TZM8QF8J7I4BSTHCKVIRGX3ES9MUJ')
print(re)
re_status = re.status_code
a=[]
if not a:
    print("List is empty")
if re_status == 200:
    data = re.json()
    print(data)



#luko.hristev@smartelectrix.bg