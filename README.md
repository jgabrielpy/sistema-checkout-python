# Sistema de Checkout em Python

Mini sistema de checkout desenvolvido em Python para simular regras básicas de pagamento em compras.

## Funcionalidades
- Pagamento à vista com desconto
- Pagamento parcelado
- Cálculo de valor final
- Geração de voucher para compras acima de determinado valor

## Tecnologias Utilizadas
- Python

## Objetivo
Praticar lógica de programação, regras de negócio e organização de código utilizando funções.

## Exemplo de Execução

### Compra à vista com desconto

```bash
Digite o valor da compra: 100

Formas de pagamento
1 - À vista
2 - Parcelado

Escolha a forma de pagamento: 1

Pagamento à vista
Desconto aplicado: R$ 10.00
Valor final: R$ 90.00
```

---

### Compra parcelada sem desconto

```bash
Digite o valor da compra: 500

Formas de pagamento
1 - À vista
2 - Parcelado

Escolha a forma de pagamento: 2

Pagamento parcelado
Nenhum desconto aplicado.
Valor final: R$ 500.00
```

---

### Compra com geração de voucher

```bash
Digite o valor da compra: 6000

Formas de pagamento
1 - À vista
2 - Parcelado

Escolha a forma de pagamento: 1

Pagamento à vista
Desconto aplicado: R$ 600.00
Valor final: R$ 5400.00

Cliente ganhou um voucher de R$100 para próxima compra.
```