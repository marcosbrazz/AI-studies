__correct  = False

def minha_funcao():
    global __correct
    print("minha_funcao() chamada")
    __correct = True

def test_it():
    return __correct

if __name__!="__main__":
    print("Módulo test01 carregado com sucesso!")