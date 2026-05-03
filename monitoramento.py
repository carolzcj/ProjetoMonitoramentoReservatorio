import colorama
from colorama import Fore, Style

# Inicializa o colorama (necessário especialmente para Windows)
colorama.init()

def monitorar_reservatorio():
    # Lista de níveis (situações)
    niveis = [ 
        "Muito baixo (crítico)", # Nível 1
        "Baixo", # Nível 2
        "Médio", # Nível 3
        "Alto", # Nível 4
        "Muito alto (alerta)" # Nível 5
    ]

    def obter_cor(nivel):
        """Retorna a cor correspondente ao nível informado."""
        if nivel == 1:
            return Fore.RED
        elif nivel == 2:
            return Fore.YELLOW
        elif nivel == 3:
            return Fore.GREEN
        elif nivel == 4:
            return Fore.CYAN 
        elif nivel == 5:
            return Fore.BLUE 
        else:
            return Fore.WHITE

    print("\n ~ Simulação de Monitoramento de Reservatório de Água ~ \n")

    # Simulação percorrendo os níveis da lista
    for i, mensagem in enumerate(niveis, start=1):
        cor = obter_cor(i)
        print(f"Nível {i}: {cor}{mensagem}{Style.RESET_ALL}")

    # Garante que o terminal volte ao padrão após a execução
    print("\n ~ Monitoramento Finalizado ~ \n")
    print(Style.RESET_ALL)

if __name__ == "__main__":
    monitorar_reservatorio()

