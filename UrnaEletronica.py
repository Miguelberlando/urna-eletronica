
CandUm = 0
CandDois = 0
CandTres = 0
BR = 0
NULO = 0

print("As opções são:")
print('1. Fulano')
print('2. Ciclano')
print('3. Beltrano')
print('4. Branco')
print('5. Nulo')
print('6. Encerrar')

while True:
    voto = int(input("Digite o número correspondente ao seu voto: "))

    if voto == 6:
        print("Votação Encerrada.")
        break
    elif voto == 1:
        CandUm += 1
    elif voto == 2:
        CandDois += 1
    elif voto == 3:
        CandTres += 1
    elif voto == 4:
        BR += 1
    elif voto == 5:
        NULO += 1
    else:
        print("Número Inválido, insira um outro entre 1 e 6.")

TOTAL = CandUm + CandDois + CandTres + BR + NULO


print("O total de votos foi de", TOTAL, "votos.")
print("O resultado percentual por candidato é de:")
print("Candidato 'Fulano':", CandUm, "voto(s).-", f"{(CandUm / TOTAL) * 100: .2f}%")
print("Candidato 'Ciclano':", CandDois, "voto(s).-", f"{(CandDois / TOTAL) * 100: .2f}%")
print("Candidato 'Beltrano':", CandTres, "voto(s) -", f"{(CandTres / TOTAL) * 100: .2f}%")

    
print("A porcentagem de votos Nulos foi de:", f"{(NULO / TOTAL) * 100: .2f}%")
print("A porcentagem de votos Brancos foi de:", f"{(BR / TOTAL) * 100: .2f}%")

maior = max(CandUm, CandDois, CandTres)

if maior == CandUm:
        VENCEDOR = 'Fulano'
        PVENC = (CandUm / TOTAL) * 100
elif maior == CandDois:
        VENCEDOR = 'Ciclano'
        PVENC = (CandDois / TOTAL) * 100
elif maior == CandTres:
        VENCEDOR = 'Beltrano'
        PVENC = (CandTres / TOTAL) * 100


if [CandUm, CandDois, CandTres].count(maior) > 1:
        print("Houve um empate entre os candidatos!")
else:
        print("O Candidato vencedor foi", VENCEDOR, "com", f"{PVENC:.2f}%", "dos votos")


     



