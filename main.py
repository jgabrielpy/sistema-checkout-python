def calcular_pagamento(valor, forma_pagamento):

    if forma_pagamento == 1:
        desconto = valor * 0.10
        valor_final = valor - desconto

        print("\nPagamento à vista")
        print(f"Desconto aplicado: R$ {desconto:.2f}")

    elif forma_pagamento == 2:
        valor_final = valor

        print("\nPagamento parcelado")
        print("Nenhum desconto aplicado.")

    else:
        print("Forma de pagamento inválida.")
        return

    print(f"Valor final: R$ {valor_final:.2f}")

    if valor_final > 5000:
        print("Cliente ganhou um voucher de R$100 para próxima compra.")


valor_total = float(input("Digite o valor da compra: "))

print("\nFormas de pagamento")
print("1 - À vista")
print("2 - Parcelado")

forma_pagamento = int(input("Escolha a forma de pagamento: "))

calcular_pagamento(valor_total, forma_pagamento)