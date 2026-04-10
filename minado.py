""" 
Cada número no tabuleiro é uma premissa — ele te diz exatamente quantas minas existem nas células vizinhas.
A partir dessas premissas, você pode deduzir com certeza onde há minas e onde é seguro clicar. 
Essa dedução é exatamente consequência lógica: as premissas forçam a conclusão.

Dedução:
O número 1 diz: exatamente uma das 8 células vizinhas é mina. Isso é uma premissa. Sozinha, ela não permite concluir nada com certeza.
Agora imagine que 7 dessas 8 vizinhas já foram abertas e são seguras. Sobra apenas uma célula fechada. Aí temos:

Premissa 1: exatamente 1 vizinha é mina
Premissa 2: 7 das 8 vizinhas são seguras
Conclusão: a célula restante é mina ⊨

Isso é consequência lógica — não há como as premissas serem verdadeiras e a conclusão ser falsa.
O caso oposto — célula segura
[1][1][1]
[?][?][?]
Se o 1 da esquerda tem apenas uma célula fechada vizinha, e já sabemos que essa célula é mina (por outra dedução), 
então todas as outras vizinhas fechadas desse 1 são seguras. As premissas forçam a conclusão de segurança — também consequência lógica.

Lógica Insuficiente
Às vezes nenhuma dedução é possível — as premissas são compatíveis com mais de uma configuração de minas. 
Aí não há consequência lógica e o jogador é forçado a chutar, assumindo um risco. 
Isso mostra o limite da lógica dedutiva: sem premissas suficientes, não há conclusão forçada.
"""