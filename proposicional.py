#Se João estudou e não estava com sono, então passou na prova e tirou nota alta

# Proposições
estudou = True
sono = False


#Lógica
antecedente = estudou and not sono

passou_na_prova = antecedente
tirou_nota_alta = antecedente

consequente = passou_na_prova or tirou_nota_alta

regra_valida = not antecedente or consequente

# Resultados
print("=== Lógica Proposicional ===\n")
print(f"João estudou?            {estudou}")
print(f"Estava com sono?         {sono}")
print(f"Passou na prova?         {passou_na_prova}")
print(f"Tirou nota alta?         {tirou_nota_alta}")
print(f"Regra válida?            {regra_valida}")


parte1 = "João estudou" if estudou else "João não estudou"
parte2 = "não estava com sono" if not sono else "estava com sono"
parte3 = "passou na prova" if passou_na_prova else "não passou na prova"
parte4 = "tirou nota alta" if tirou_nota_alta else "não tirou nota alta"

frase = f"Se {parte1} e {parte2}, então {parte3} e {parte4}."

print(f"\n{frase}")