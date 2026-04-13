
# GRAFICO DE ROSCA - DUNUTS - distribuição de produtos por valor 

#IMPORTAÇÔES NESCESSÁRIAS
import matplotlib.pyplot as plt
import pandas as pd
import matplotlib.patches as mpatches

# 1- leitura de DADOS 
df = pd.read_excel('produtos.xlsx')

# 2- Configuração de CORES
cores = ["#99d6ff","#7fbcf8","#76a3f7","#5162fd"]

# 3- CRIAÇÃO DE FIGURA - Cria figura e eixo para o gráfico com tamanho de 9X7 Polegadas
fig, ax = plt.subplots(figsize=(9, 7))

# 4- DESENHO DO GRAFICO 
wedges, texts, autotexts = ax.pie(
    df['Valor'],  
    autopct='%1.1f%%',
    colors=cores,
    startangle=140,
    pctdistance=0.75,
    wedgeprops= dict(edgecolor='white', linewidth=3, width=0.6))


# 5-Texto central com o valor total 
 #calcula a soma de todos os valores. 
 
total = df['Valor'].sum()
#insere o texto no centro do grafico

ax.text(0, 0, f'Total\nR${total:,.0f}', ha='center', va='center', fontsize=14, fontweight='bold')
    
# 6 - Titulo e exportação
ax.set_title('Distribuição de Produtos por Valor', fontsize=16, fontweight='bold')

# ajusta layout para evitar corte: 
plt.tight_layout()

#PNG 
plt.savefig('grafico_donut.png', dpi=150)

#EXIBIÇÃO 
print(df)

plt.show()