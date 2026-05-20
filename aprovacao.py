print("Digite 4 notas:")
nota1 = float(input("Nota 1: "))
nota2 = float(input("Nota 2: "))
nota3 = float(input("Nota 3: "))
nota4 = float(input("Nota 4: "))

media = (nota1 + nota2 + nota3 + nota4) / 4

if media >= 7:
    print("Media:", round(media, 2))
    print("APROVADO")
else:
    print("Media:", round(media, 2))
    prova_final = float(input("Nota da prova final: "))
    nova_media = (media + prova_final) / 2

    if nova_media >= 5:
        print("Nova media:", round(nova_media, 2))
        print("APROVADO")
    else:
        print("Nova media:", round(nova_media, 2))
        print("REPROVADO")
