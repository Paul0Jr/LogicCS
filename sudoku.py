''' 
Como representar o Sudoku em lógica?
Criamos variáveis proposicionais do tipo:

P(linha, coluna, valor) = "a célula (linha, coluna) contém o valor"

Num Sudoku 4×4 com valores 1 a 4, isso gera variáveis como P(1,1,3) = "a célula da linha 1, coluna 1 contém o 3".
As regras viram cláusulas lógicas:
Cada regra do Sudoku é codificada como uma restrição lógica:

Cada célula tem pelo menos um valor — P(i,j,1) ∨ P(i,j,2) ∨ P(i,j,3) ∨ P(i,j,4)
Cada célula tem no máximo um valor — se tem o 1, não tem o 2: ¬P(i,j,1) ∨ ¬P(i,j,2)
Cada linha tem cada valor exatamente uma vez
Cada coluna tem cada valor exatamente uma vez
Cada quadrante 2×2 tem cada valor exatamente uma vez
As células já preenchidas viram fatos fixos: P(1,2,3) = verdadeiro

Resolver = satisfazer
Juntando todas essas cláusulas numa grande fórmula em CNF (forma normal conjuntiva),
o problema do Sudoku vira: existe uma atribuição de verdadeiro/falso que satisfaz todas as cláusulas ao mesmo tempo?
Um solver SAT encontra essa atribuição — e ela corresponde à solução do puzzle.
'''