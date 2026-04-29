# COPIE E COLE ESTE ENUNCIADO NO TERMINAL EM UM ARQUIVO .py. 
# Para executar no terminal use "python3 nome_arquivo.py"
# Use somente o Classroom e o GitHub. Uso do Google ou qualquer tipo de IA = zero!
# Link GitHub professor: https://github.com/profpatrickoli/1TRI-DesSistemas
# 1) (0,5 p) Crie variáveis para armazenar seu nome, nota da prova escrita, série e turma. Após isso, mostre no terminal uma mensagem personalizada se apresentando.

# 2) (0,5 p) Crie uma lista com 3 atividades que você gosta de fazer no final de semana.

# 3) (1,0 p) Crie uma condição que verifica se sua nota da prova é maior que a média 1,8.

# 4) (1,0 p) Crie uma função mostra no terminal a quantidade de litros de água que devem ser consumidos diariamente por uma pessoa. Depois execute a função colocando um peso como parâmetro.
# Para calcular, siga a fórmula: qtd_litros = 0,035 * peso.

# 5) (1,0 p) Crie um código que verifica se "estudar" existe na lista criada da questão 2. Use o laço de repetição que preferir.

# 6) (1,0 p) Crie um laço de repetição que conta de 1 a 128, mas ao invés de somar 1 no contador, multiplique-o por 2.
# 1)

nome = "Daniele"
nota = 2.2
serie = 3
turma = "DSC"
print("Oi, eu sou a ", nome ," minha nota da primeira prova é ", nota, "Estou estudando no ", serie,turma)

# 2)s

atividades = ["Assistir", "Dormir", "Estudar"]

def mostrar_atividades():
    print("Atividades favoritas:")
    for atividade in atividades:
        print(atividade)
mostrar_atividades()

# 3)

if (nota >= 1.8):
    print("A nota da Daniele foi acima da média")
else:
    print("Que nota baixa")

# 4)

qtd_litros = 0.035
peso = 49 

qtd_litros = 0.035 * 49

print("A quantidade litros de aguá necessário para um ser humano beber no dia é", qtd_litros, "litros")

# 5)

for atividade in atividades:
    if ("Estudar" == atividade):
        print("Estudar está na lista")
    else:
        print("Essa atividade não está na lista")

# 6)

contador = 1
while(contador<=128):
    print(contador)
    contador = contador * 2


  