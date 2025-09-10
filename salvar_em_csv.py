import csv 
from api import api_data

def save_csv():
    try: 
        with open ("data.csv", "w", newline='', encoding='utf-8') as file_csv:
            writer = csv.DictWriter(file_csv, fieldnames=api_data[0].keys())
            writer.writeheader()
            writer.writerows(api_data)
     
    except Exception as e:
        print(f"Error:{e}")
        
save_csv()