#A implica B, se A é verdadeiro então B é verdadeiro

"""Argumento:
   Premissa1: Se está quente, então Pedro vai à praia
   Premissa2: Se Pedro vai à praia, então ele toma sorvete
   Premissa3: Está quente

   Conclusão:  Portanto, Pedro toma sorvete """


esta_quente        = None
vai_a_praia        = True 
toma_sorvete       = None   

if vai_a_praia:
    esta_quente = True

if vai_a_praia:
    toma_sorvete = True

print("\n  CONCLUSÃO:")
p1 = "está quente" if esta_quente else "não está quente"
p2 = "vai à praia" if vai_a_praia else "não vai à praia"
p3 = "toma sorvete" if toma_sorvete else "não toma sorvete"
print(f"  Como {p1} e {p2}, portanto Pedro {p3}.")
print("=" * 52)