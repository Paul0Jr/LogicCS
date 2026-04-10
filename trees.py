"""
    Uma árvore de decisão é um modelo que classifica uma entrada seguindo uma sequência de testes. 
    Cada nó interno é uma condição, cada ramo é uma resposta, e cada folha é uma classe 
Cada caminho da raiz até uma folha é uma regra: uma conjunção de condições que leva a uma classe.


Quando uma árvore classifica uma entrada como classe C, surgem duas perguntas naturais:

"Por que C?" → qual caminho foi seguido? (explicação)
"O que precisaria mudar para não ser C?" → (contrafactual)

A explicação abdutiva responde a primeira pergunta de forma mínima: 
    ela busca o menor subconjunto de condições da entrada que é suficiente para garantir a classificação — independente dos valores das outras features.
Formalmente, dado que a árvore classificou x como C, uma explicação abdutiva π é um subconjunto das condições de x tal que:

Para toda entrada x' que satisfaz π → árvore(x') = C

Ou seja, π é uma consequência lógica suficiente para a conclusão C. As condições em π forçam a classe C — isso é consequência lógica aplicada ao modelo.

Suponha que a entrada é: TEMPO - Sol; UMIDADE - 65%; VENTO - Fraco
A árvore segue o caminho: Tempo=Sol → Umidade ≤ 70 → Jogar
O caminho completo usa 2 condições. Mas a explicação abdutiva pergunta: qual subconjunto mínimo já garante "Jogar"?
Se Tempo=Sol e Umidade ≤ 70 juntos já são suficientes para forçar "Jogar" em qualquer entrada, então {Tempo=Sol, Umidade ≤ 70} é uma explicação abdutiva válida — o valor do Vento é irrelevante para a conclusão e pode ser descartado.
Essa é a diferença entre explicar o caminho (o que a árvore fez) e explicar a decisão (o que realmente a causou).
    
    """