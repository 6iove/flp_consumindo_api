import pandas as pd
from api import api_data
import matplotlib.pyplot as plt
import json

'''
processa os dados da API usando pandas e gera um gráfico com os resultados 
'''
# converte os dados de json para dataframe
df = pd.DataFrame(api_data)

'''
estatistica básica
'''
total_comments = len(df)
unique_posts = df["postId"].nunique() # quantos postid unicos tem
avg_comments_per_post = df["postId"].value_counts().mean() # retorna quantos comentarios cada postid recebeu
avg_comment_length = df["body"].str.len().mean() # retorna a quantidade de caracteres e faz a media (mean)
# conta os numeros de comentarios por post e gera um grafico

'''
linha: numero de comentarios por post
'''

df["postId"].value_counts().plot(kind="line")

plt.title("Number of comments per Post ID")
plt.xlabel("Post ID")
plt.ylabel("Comments")

plt.show()

'''
histograma: caractere por comentario 
'''

# bins = caixas
df["body"].str.len().plot(kind="hist", bins=20, edgecolor="black")

plt.title("Comments length")
plt.xlabel("Characters")
plt.ylabel("Frequency")

plt.show()

'''
barras: 10 emails mais comentados
'''

df["email"].value_counts().head(10).plot(kind="bar")

plt.title("10 E-mails that are most commented")
plt.xlabel("E-mail")
plt.ylabel("Number of comments")
# gira os rótulos para caberem e ajusta layout
plt.xticks(rotation=45, ha="right")
plt.tight_layout()

plt.show()

'''
grafico do tempo de execução
'''

try:
    with open("tempo_execucao.json", "r") as f:
        exe_time = json.load(f)["execution_time"]
        
    plt.bar(["Execution salvar_csv"], [exe_time])
    plt.title("Execution time (save_csv)")
    plt.ylabel("Seconds")
    
    plt.show()

except FileNotFoundError:
    print("Error: File not found!")