def converter_dias(idade_em_dias):
    anos = idade_em_dias // 365
    dias_restantes = idade_em_dias % 365
    meses = dias_restantes // 30
    dias = dias_restantes % 30
    return anos, meses, dias


def main():
    while True:
        try:
            dias_totais = int(input("Digite sua idade em dias: "))
            if dias_totais < 0:
                print("Por favor, digite um número positivo.")
                continue
            break
        except ValueError:
            print("Entrada inválida! Digite um número inteiro.")

    anos, meses, dias = converter_dias(dias_totais)

    print("\nResultado:")
    print(f"{dias_totais} dias equivalem a:")
    print(f"{anos} ano(s), {meses} mês(es) e {dias} dia(s).")


# Executa o programa
if __name__ == "__main__":
    main()

