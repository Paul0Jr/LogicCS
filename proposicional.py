#Se João estudou e não estava com sono, então passou na prova e tirou nota alta
#        ES && (NOT SO) => V && !F = F
#        ES && (SO) => V && V = V
#        NOT(ES) && SO =>  F && V = F
#        NOT(ES) && NOT(SO) = F && !V = F

# Proposições
estudou = False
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


""" 
============================================================
TABELA DE VALORAÇÃO
 Regra: SE (estudou AND NOT com_sono) → (passou OR nota_alta)
 ============================================================

  estudou | com_sono | NOT sono | E ∧ ¬S | passou | nota_alta | P ∨ N
 ---------|----------|----------|--------|--------|-----------|-------
   False  |  False   |   True   | False  | False  |   False   | False
   False  |   True   |  False   | False  | False  |   False   | False
    True  |  False   |   True   |  True  |  True  |    True   |  True
    True  |   True   |  False   | False  | False  |   False   | False
============================================================
"""

""""
ESTUDOU |   NOT ESTUDOU  |  ESTUDOU E NOT ESTUDOU
 TRUE           FALSE                FALSE
 FALSE          TRUE                 FALSE
  
        Nenhuma interpretação viável
"""

""" 
E
STUDOU |   SONO   |  NOT SONO  | ESTUDOU -> NOT SONO
 TRUE       FALSE       TRUE              TRUE
 FALSE      TRUE        FALSE             FALSE
 FALSE      FALSE       TRUE              TRUE
 FALSE      TRUE        FALSE             TRUE

        I(p) = F e I(q) = F, então (P->!Q) = T

"""