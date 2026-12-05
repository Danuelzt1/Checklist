conteudos = []
print("Checklist\n")
print("-----------------\n")

# Exibe os conteúdos cadastrados e suas respectivas numerações.
for indice, conteudo in enumerate(conteudos, start=1):
    print(indice, conteudo)
print(f"Total de conteúdos: {len(conteudos)}.")

while True:
    
    # Normaliza os textos para identificar duplicidades
    # sem modificar a escrita original dos conteúdos.
    conteudos_comparacao = [] 
    
    for conteudo in conteudos:
        conteudos_comparacao.append(conteudo.casefold())
    
    escolha = input("Deseja adicionar mais alguma coisa? (S ou N) \n").strip().upper()
    
    if escolha == "S":
        
        # Repete o cadastro até que o usuário informe
        # um conteúdo válido e não duplicado.
        while True:
            novo_conteudo = input("Digite o que deseja adicionar: \n").strip()
            
            # Impede o cadastro de conteúdos vazios e mantém
            # o usuário no processo de cadastro.
            if not novo_conteudo:
                print("Digite algum valor válido.")
                continue
            
            # Permite o cadastro apenas de conteúdos que ainda não existem na lista.
            if novo_conteudo.casefold() not in conteudos_comparacao:
                conteudos.append(novo_conteudo)
                print("Conteúdo adicionado com sucesso!")
                break
            else: 
                print("Já existe isso salvo! Digite novamente.")
                
    elif escolha == "N":
        break
        
    else:
        print("Digite S ou N.")

for indice, conteudo in enumerate(conteudos, start=1):
    print(indice, conteudo)

print(f"Total de conteúdos: {len(conteudos)}.")