import requests

url = "https://opendata.aemet.es/opendata/api/valores/climatologicos/inventarioestaciones/todasestaciones/"

querystring = {"api_key":"eyJhbGciOiJIUzI1NiJ9.eyJzdWIiOiJsYXVzaW9yMTk5OUBnbWFpbC5jb20iLCJqdGkiOiJhYmIwOTc0Zi0wODMwLTQ5MGYtYTE0Zi1mODFjOGE2ODI5ZjYiLCJleHAiOjE3OTI5MTIzNzUsImlzcyI6IkFFTUVUIiwiaWF0IjoxNzg0MjcyMzc1LCJ1c2VySWQiOiJhYmIwOTc0Zi0wODMwLTQ5MGYtYTE0Zi1mODFjOGE2ODI5ZjYiLCJyb2xlIjoiIn0.ki5-xvhrrpmWcoB4B46_Drg_BBWoo-p5M6SDkso7fHY"}

headers = {
    'cache-control': "no-cache"
    }

response = requests.request("GET", url, headers=headers, params=querystring)

print(response.text)