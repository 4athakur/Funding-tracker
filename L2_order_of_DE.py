import requests,json,time
from config import absolute_common_items
symbols=absolute_common_items()

# K6dvDJBRynNpJeigFR04goFJMwyTgrsRyUjbhoFrPmvrnbyXJyqlAVtALXcP

import hashlib
import hmac
import requests
import time

base_url = 'https://api.india.delta.exchange'
api_key = 'a207900b7693435a8fa9230a38195d'
api_secret = '7b6f39dcf660ec1c7c664f612c60410a2bd0c258416b498bf0311f94228f'

def generate_signature(secret, message):
    message = bytes(message, 'utf-8')
    secret = bytes(secret, 'utf-8')
    hash = hmac.new(secret, message, hashlib.sha256)
    return hash.hexdigest()

# Get open orders
method = 'GET'
timestamp = str(int(time.time()))
path = '/v2/orders'
url = f'{base_url}{path}'
query_string = '?product_id=1&state=open'
payload = ''
signature_data = method + timestamp + path + query_string + payload
signature = generate_signature(api_secret, signature_data)

req_headers = {
  'api-key': api_key,
  'timestamp': timestamp,
  'signature': signature,
  'User-Agent': 'python-rest-client',
  'Content-Type': 'application/json'
}

query = {"product_id": 1, "state": 'open'}

response = requests.request(
    method, url, data=payload, params=query, timeout=(3, 27), headers=req_headers
)

# Place new order
method = 'POST'
timestamp = str(int(time.time()))
path = '/v2/orders'
url = f'{base_url}{path}'
query_string = ''
payload = "{\"order_type\":\"limit_order\",\"size\":3,\"side\":\"buy\",\"limit_price\":\"0.0005\",\"product_id\":16}"
signature_data = method + timestamp + path + query_string + payload
signature = generate_signature(api_secret, signature_data)

req_headers = {
  'api-key': api_key,
  'timestamp': timestamp,
  'signature': signature,
  'User-Agent': 'rest-client',
  'Content-Type': 'application/json'
}

response = requests.request(
    method, url, data=payload, params={}, timeout=(3, 27), headers=req_headers
)


import requests
headers = {
  'api-key': 'YW0KFe5AS5ov72pcfvoZJpdSB4hSeN',
  'signature': '****',
  'timestamp': '****'
}

r = requests.get('https://api.india.delta.exchange/v2/wallet/transactions/download', params={

}, headers = headers)

print(r.json())
#------------------------------Fetching l2 order details from Delta Exchange-------------------
# while 1:
#  for i in symbols:
#   headers = { 'Accept': 'application/json'}
#   r = requests.get(f'https://api.india.delta.exchange/v2/l2orderbook/{i+'USD'}', params={'depth':1
#   }, headers = headers)
#   data=r.json()
#   with open("d.json",'a+') as f:
#     json.dump(data,f,indent=4)
#   print(i,"Price is: ", data['result']['sell'][0]['price'])
# time.sleep(30)

#--------------------------------------------------------------------------



