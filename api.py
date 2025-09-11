import requests 

url_api = "https://jsonplaceholder.typicode.com/comments"
'''
requisição na api jsonplaceholder
tranforma a reposta em json
facilita trabalhar com o pandas 
'''
# envia requisição get
response = requests.get(url_api)
# apenas converte para json caso a requisição seja bem sucedida
if response.status_code == 200:
    api_data = response.json()
else:
    api_data=[]
    print(f"Error accessing API: {response.status_code}")
