import requests 
import pandas as pd

url_api = "https://jsonplaceholder.typicode.com/comments"
'''
requisição na api jsonplaceholder
tranforma a reposta em json
facilita trabalhar com o pandas 
'''
response = requests.get(url_api)
api_data = response.json()
