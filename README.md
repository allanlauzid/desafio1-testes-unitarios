# Desafio 1 - Testes Unitários

Projeto da atividade de testes unitários com `pytest`.

O projeto valida:

* CEP
* CPF
* CNPJ

As validações aceitam os formatos com e sem pontuação e, no caso de CPF e CNPJ, verificam os dígitos.

Entradas que não são `string` geram `ValueError`.

Os testes usam `fixture` e `parametrize` e estão separados entre casos válidos, inválidos e entradas que não são texto.
