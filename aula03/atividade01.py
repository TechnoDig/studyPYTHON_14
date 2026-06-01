#Levantamento para comportamento dos valores obtidos com a venda dos produtos, considerando o total arrecadado das vendas de cada item. 
#Faixa dos menores valores de venda; 
#Qual valor representa o padrão central das vendas; 
#A partir de que faixa estão os produtos com maior representatividade financeira. 

#Análise de custos de produtos, valor de compra, imposto, frete taxa operacional
#
import pandas as pd
import numpy as np
#pip install numpy
#numpy é para cálculos 

df_planilhas_moveis = pd.read_csv('C:\\Users\\lilli.valle\\Documents\\BigData\\CRIAR, MANIPULAR E ANALISAR\AULA_03\\aula03\\planilha_moveis.csv')

#Criar outra coluna de faixa dos menores valores de venda
df_planilhas_moveis['Total (R$)'] = ( # se deixar o mesmo nome (df_planilhas_custos) vai ser substituído
    df_planilhas_moveis['Preco'] * 
    df_planilhas_moveis['Vendidos']  
)

#print(df_planilhas_moveis.head()) 

#estrutura array é de ganho computacional
array_total = np.array(df_planilhas_moveis['Total (R$)'])
# print(array_custo_total)

# Medidas de Posição
# Calculando o Quartil
#  Quartil está dentro do conceito de Quantil
q1 = np.quantile(array_total, 0.25 ) #array é ganho computacional
q2 = np.quantile(array_total, 0.50 )
q3 = np.quantile(array_total, 0.75 )

print('\nMédias de Posição (Quartil)')
print(50*'-')

print(f'Quartil 1 representa a faixa de 25% de arrecadação: {q1:.2f}')
print(f'Quartil 2 representa a faixa de 50% de arrecadação (valor padrão central das vendas): {q2:.2f}')
print(f'Quartil 3 representa a faixa de 75% de arrecadação (produtos com maior representatividade financeira): {q3:.2f}')

print(50*'-')
print(50*'-')
# Filtro de dataframe
print('\nProdutos com menor representatividade financeira está abaixo de 25%: ')
#df_menores = df_planilhas_custos[df_planilhas_custos['Custo Total (R$)'] < q1]
print(df_planilhas_moveis[df_planilhas_moveis['Total (R$)'] < q1])

print(100*'-')
print('\nProdutos com maior representatividade financeira está acima de 75%: ') 
print(df_planilhas_moveis[df_planilhas_moveis['Total (R$)'] > q3])