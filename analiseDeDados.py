import pandas as pd

dados = {
    'Nome': ['Davi', 'Laura', 'Bruno', 'Marina', 'Carlos'],
    'Idade': [25, 30, 22, 28, 35],
    'Cidade': ['SP', 'RJ', 'BH', 'SP', 'RJ'],
    'Salario': [3000, 4000, 2800, 3500, 4500]
}

df = pd.DataFrame(dados)

print(df.head(3))

print(df.columns)

print(df.info())

df_sp = df[df['Cidade'] == 'SP']
print(df_sp)

df['Salario_Ajustado'] = df['Salario'] * 1.10

print(df)

df_Salario_Maior = df[df['Salario'] > 3500]
print(df_Salario_Maior)

df_Salario_Maior = df[df['Salario'] > 3500]

df_Salario_Maior_Ordenado = df_Salario_Maior.sort_values(by='Salario_Ajustado', ascending=False)

print(df_Salario_Maior_Ordenado[['Nome', 'Salario_Ajustado']])


df_idade = df[df['Idade'] < 30]
df_Ordem = df_idade.sort_values(by='Nome', ascending=True)
print(df_Ordem[['Nome', 'Idade']])

df_rj = df[df['Cidade'] == 'RJ']

df_ajustado = df_rj.sort_values(by='Salario_Ajustado', ascending=True)
print(df_ajustado[['Nome', 'Cidade', 'Salario_Ajustado']])

df_SaoPaulo = df[df['Cidade'] == 'SP']

df_media = df_SaoPaulo['Salario'].mean()
print(f'A média de salário das pessoas de SP é: R$ {df_media:.2f}')

def classificar_idade(idade):
    if idade <= 25:
        return 'Jovem'
    elif 26 <= idade <= 35:
        return 'Adulto'
    else:
        return 'Senior'
    
    
df['Faixa_idade'] = df['Idade'].apply(classificar_idade)  
print(df) 



df['media_salario'] = df['Salario'].mean().round(2)
print(df)

media_por_cidade = df.groupby('Cidade')['Salario'].mean()
print(media_por_cidade)

 
df_qtd_pessoas = df.groupby('Cidade')['Nome'].count().reset_index()
print(df_qtd_pessoas)

df_media_geral = df['Salario_Ajustado'].mean().round(2)
df_filtro_media = df[df['Salario_Ajustado'] > df_media_geral]
print(df_filtro_media[['Nome', 'Salario_Ajustado']])

df_ordenar_faixa = df.sort_values(by='Faixa_idade', ascending=True)
print(df[['Nome', 'Idade', 'Faixa_idade']])

df['Bonus'] = df['Salario_Ajustado'] * 0.05
print(df)