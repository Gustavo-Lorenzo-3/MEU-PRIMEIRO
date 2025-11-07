
print("Bem-vindo ao programa de palavras difíceis")



meme_dict = {
            "CRINGE": "Algo vergonhoso ou constrangedor",
            "STALKEAR": "Investigar a vida de alguém online",
            }       
        


word = input("Digite uma palavra moderna que você não entende (escreva todo a palavra em letras maiúsculas): ")



if word in meme_dict.keys():
    print(" O que devemos fazer se a palavra for encontrada?")
else:
    print("O que devemos fazer se a palavra não for encontrada?")

input()

print("Beleza")
