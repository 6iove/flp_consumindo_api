import csv 
from api import api_data

'''
salva a API em um arquivo .csv
'''

def save_csv():
    try: 
        # evita erros caso a api não retorne dado algum 
        if not api_data:
            print("No data available to save.")
            return
        with open ("data.csv", "w", newline='', encoding='utf-8') as file_csv:
            # escreve as chaves do dicionario como cabeçalho da coluna 
            writer = csv.DictWriter(file_csv, fieldnames=api_data[0].keys())
            writer.writeheader()
            # escreve as linhas 
            writer.writerows(api_data)
        print("File 'data.csv' saved succesfully!")
     
    except Exception as e:
        print(f"Error:{e}")
        
save_csv()