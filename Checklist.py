conteudo = ["Adição", "Subtração", "Multiplicação", "Divisão", "Fração"]
print("Checklist")
print("Matemática")

for indice, conteudos in enumerate(conteudo, start=1):
    print(indice, conteudos)
print(f"Total de conteúdos: {len(conteudo)}.")

while True:
    escolha = input("Deseja adicionar mais alguma coisa? (S ou N) \n").upper().strip()
    
    if escolha == "S":
        novo_conteudo = input("Digite o que deseja adicionar: \n").strip()
        if novo_conteudo not in conteudo:    
            conteudo.append(novo_conteudo)
        
        elif novo_conteudo in conteudo:
            print("Já existe isto salvo! Digite novamente.")
            
        elif escolha == "N":
            break
        
    else:
        print("Digite S ou N.")

for indice, conteudos in enumerate(conteudo, start=1):
    print(indice, conteudos)
print(f"Total de conteúdos: {len(conteudo)}.")