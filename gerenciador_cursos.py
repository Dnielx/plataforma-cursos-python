
def adicionar_curso(dicionario):
    novo_curso = int(input("Escreva a quantidade de cursos: "))
    nome_curso = input("Escreva o nome do curso: ")
    dicionario[f"{nome_curso}"] = novo_curso
    print(f"adionado com sucesso :{nome_curso}:{novo_curso}")
    return dicionario

def remover_curso(dicionario):
    print(f"{formacoes_dsa}")
    remover = input("Digite o nome do curso que deseja remover: ")
    if remover in dicionario:
        del dicionario[remover]
        print(f"Curso '{remover}' removido com sucesso!")
    else:
        print("Curso não encontrado no dicionário.")
    return dicionario

formacoes_dsa = {"Formação Cientista de Dados": 6, "Formação Analista de Dados": 4, "Formação Engenheiro de Dados": 5}
print("Plataforma de Cursos")
while True:
    print("\nDigite: adicionar | remover | ver cursos | sair")
    op = input ("qual sua escolha? : ").strip().lower()
    
    if op not in ("adicionar", "remover", "ver cursos", "sair"):
        print("Opção inválida! Escolha apenas: 'adicionar', 'remover' ou 'ver cursos'.")
        continue
    if op == "adicionar":
        formacoes_dsa = adicionar_curso(formacoes_dsa)
    elif op == "remover":
        formacoes_dsa = remover_curso(formacoes_dsa)
    elif op == "ver cursos":
        for chave, valor in formacoes_dsa.items():
            print(chave, ":", valor)
    elif op == "sair":
        print("Até a proxima")
        break
        