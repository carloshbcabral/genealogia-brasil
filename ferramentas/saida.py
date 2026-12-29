(
    """Faz a saída dos scripts chegar com os acentos certos, """
    """também no Windows.\n"""
    """\n"""
    """No Windows, quando quem lê a saída é outro programa (o """
    """terminal do Claude, um "> lista.txt"), o Python escreve na\n"""
    """tabela de letras antiga do sistema. "Ofélia" chega """
    """quebrada, e um nome com letra que não existe nessa tabela, """
    """como\n"""
    """o polonês "Władysław", derruba o script no meio. No Mac e """
    """no Linux já sai certo, e nada muda.\n"""
    """\n"""
    """Todo script chama isto antes de começar:\n"""
    """\n"""
    """    if __name__ == "__main__":\n"""
    """        from saida import acentos\n"""
    """        acentos()\n"""
    """        main()\n"""
)

import sys


def acentos():
    for canal in (sys.stdout, sys.stderr):
        reconfigurar = getattr(canal, "reconfigure", None)
        if callable(reconfigurar):
            reconfigurar(encoding="utf-8", errors="replace")
