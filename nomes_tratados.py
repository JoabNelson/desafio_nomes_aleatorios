with open ("nomes_ficticios.txt", "r", encoding="utf-8" ) as arquivos_nomes:
    nomes = arquivos_nomes.readlines()

with open ("nomes_organizados.txt", "w", encoding="utf-8") as arquivo_saida:
    for nome in sorted(nomes):
        arquivo_saida.write(nome.lower() + "\n" )
    
    print("nome feito com sucesso!!!")