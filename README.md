# Desafio 1 - Testes Unitários

Projeto feito para a atividade de testes unitários usando pytest.

## Arquivos

- `validador.py`: classe `Validador` com as validações de CEP, CPF e CNPJ.
- `test_validador.py`: testes unitários.
- `requirements.txt`: dependência usada no projeto.

## Como executar

Instale o pytest:

```bash
pip install -r requirements.txt
```

Depois execute:

```bash
pytest -v
```

## Validações

O CEP pode ser informado com 8 números ou no formato `XXXXX-XXX`.

O CPF pode ser informado com 11 números ou no formato `XXX.XXX.XXX-XX`. A validação também confere os dígitos verificadores.

O CNPJ pode ser informado com 14 números ou no formato `XX.XXX.XXX/XXXX-XX`. A validação também confere os dígitos verificadores.

Quando a entrada não é uma string, os métodos geram `ValueError`.

Os testes estão separados entre casos válidos, inválidos e entradas que não são texto. Também foram usados `fixture` e `parametrize`, conforme solicitado na atividade.
