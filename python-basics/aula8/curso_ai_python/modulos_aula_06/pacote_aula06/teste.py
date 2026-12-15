import pacote_aula06

def outra_funcao():
    #global pacote_aula06.__pacote_correct
    print("outra_funcao() chamada")
    pacote_aula06.__pacote_correct = True

def _test_it():
    return pacote_aula06.__pacote_correct

if __name__!="__main__":
    print("Módulo teste carregado com sucesso!")
