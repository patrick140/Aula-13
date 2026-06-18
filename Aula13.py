import pandas as pd

df = pd.read_excel('Vendas_empresas.xlsx')

# Mostrar todas as colunas
pd.set_option('display.max_columns', None)

# (Opcional) Mostrar todas as linhas também
pd.set_option('display.max_rows', None)
Qualitativas = df[[]]
QuantitativasDiscretas = df[["ID_Funcionario", "Idade", "Salario", "Vendas_Mes", "Horas_Extras"]]
QuantitativasContinuas = df[[]]
#Para controle com uma serie/coluna
Sumo_vendas_Meta_Alcancada = df[df["Meta_Alcancada"] == "Sim"]["Vendas_Mes"].sum()
#Para controle com 2 ou mais colunas
Sumo_vendas_Meta_Alcancada_Salario = df[(df["Meta_Alcancada"] == "Sim") & (df["Salario"] > 5000)]["Vendas_Mes"].sum()
#Media_Vendas_meta_Alcancada =
Funcionarios_Meta_Alcancada = df[df["Meta_Alcancada"] == "Sim" ]["Nome"]


print(Sumo_vendas_Meta_Alcancada)
print(Sumo_vendas_Meta_Alcancada_Salario)