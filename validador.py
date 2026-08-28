class Validador:

    def validar_cep(self, cep):
        self._verificar_texto(cep)

        if len(cep) == 8:
            return cep.isdigit()

        if len(cep) == 9:
            return cep[5] == "-" and cep[:5].isdigit() and cep[6:].isdigit()

        return False

    def validar_cpf(self, cpf):
        self._verificar_texto(cpf)

        if len(cpf) == 14:
            if cpf[3] != "." or cpf[7] != "." or cpf[11] != "-":
                return False
            cpf = cpf.replace(".", "").replace("-", "")
        elif len(cpf) != 11:
            return False

        if not cpf.isdigit() or len(set(cpf)) == 1:
            return False

        digito1 = self._calcular_digito(cpf[:9])
        digito2 = self._calcular_digito(cpf[:9] + digito1)

        return cpf[-2:] == digito1 + digito2

    def validar_cnpj(self, cnpj):
        self._verificar_texto(cnpj)

        if len(cnpj) == 18:
            if cnpj[2] != "." or cnpj[6] != "." or cnpj[10] != "/" or cnpj[15] != "-":
                return False
            cnpj = cnpj.replace(".", "").replace("/", "").replace("-", "")
        elif len(cnpj) != 14:
            return False

        if not cnpj.isdigit() or len(set(cnpj)) == 1:
            return False

        pesos1 = [5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]
        pesos2 = [6, 5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]

        digito1 = self._calcular_digito(cnpj[:12], pesos1)
        digito2 = self._calcular_digito(cnpj[:12] + digito1, pesos2)

        return cnpj[-2:] == digito1 + digito2

    def _verificar_texto(self, valor):
        if not isinstance(valor, str):
            raise ValueError("O valor deve ser um texto.")

    def _calcular_digito(self, numero, pesos=None):
        if pesos is None:
            pesos = range(len(numero) + 1, 1, -1)

        soma = 0
        for digito, peso in zip(numero, pesos):
            soma += int(digito) * peso

        resto = soma % 11
        if resto < 2:
            return "0"

        return str(11 - resto)
