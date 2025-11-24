import math

def forma_triangulo(a, b, c):
    """
    Verifica se três lados formam um triângulo.
    Retorna True ou False.
    """
    maior = max(a, b, c)
    soma_dos_outros = a + b + c - maior
    return maior < soma_dos_outros


def calcular_area(a, b, c):
    """
    Calcula a área de um triângulo usando a fórmula de Heron.
    Retorna o valor da área.
    """
    p = (a + b + c) / 2  # semi-perímetro
    area = math.sqrt(p * (p - a) * (p - b) * (p - c))
    return area


def main():
    print("=== Verificador de Triângulo ===")

    # Leitura dos valores (inteiros e positivos)
    while True:
        try:
            a = int(input("Digite o valor de a: "))
            b = int(input("Digite o valor de b: "))
            c = int(input("Digite o valor de c: "))

            if a <= 0 or b <= 0 or c <= 0:
                print("Os valores devem ser inteiros positivos. Tente novamente.\n")
                continue
            break
        except ValueError:
            print("Entrada inválida! Digite apenas números inteiros.\n")

    # Verificação
    if forma_triangulo(a, b, c):
        print("\nOs valores formam um triângulo!")
        area = calcular_area(a, b, c)
        print(f"A área do triângulo é: {area:.2f}")
    else:
        print("\nOs valores NÃO formam um triângulo.")
        print(f"Valores lidos: a={a}, b={b}, c={c}")


# Executar o programa
if __name__ == "__main__":
    main()
