import time
from salvar_em_csv import save_csv
import json

'''
calcula tempo de execução da criação do arquivo 'data.csv'
'''

begin = time.perf_counter()

save_csv()

end = time.perf_counter()

# subtrai o tempo inicial pelo final, obtendo o tempo total da execução e arredonda para 4 casas decimais 
total_time = round(end - begin, 4)

print(f"Execution time: {total_time} seconds")

# cria arquivo json
with open("tempo_execucao.json", "w") as f: 
    # serializa o dict, ou converte os dados de forma que possam ser armazenados, em json
    json.dump({"execution_time": total_time}, f)