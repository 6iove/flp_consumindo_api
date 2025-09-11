import pandas as pd
from api import api_data
import matplotlib.pyplot as plt

'''
processa os dados da API usando pandas e gera um gráfico com os resultados 
'''

# converte os dados de json para dataframe
df = pd.DataFrame(api_data)

# conta os numeros de comentarios por post e gera um grafico
df["postId"].value_counts().plot(kind="line")

plt.title("Number of comments by Post ID")
plt.xlabel("Post ID")
plt.ylabel("Comments")

plt.show()

