import pytest

from validador import Validador


@pytest.fixture
def validador():
    return Validador()


class TestCEP:
    @pytest.mark.parametrize("cep", [
        "01001000",
        "01001-000",
        "20040020",
        "20040-020",
        "50030230",
        "50030-230",
    ])
    def test_cep_valido(self, validador, cep):
        assert validador.validar_cep(cep) is True

    @pytest.mark.parametrize("cep", [
        "0100100",
        "010010000",
        "01001_000",
        "01001 000",
        "0100A-000",
        "01001/000",
        "010010-00",
        "",
    ])
    def test_cep_invalido(self, validador, cep):
        assert validador.validar_cep(cep) is False

    @pytest.mark.parametrize("valor", [
        None,
        1001000,
        10001000,
        True,
    ])
    def test_cep_nao_texto(self, validador, valor):
        with pytest.raises(ValueError):
            validador.validar_cep(valor)


class TestCPF:
    @pytest.mark.parametrize("cpf", [
        "52998224725",
        "529.982.247-25",
        "11144477735",
        "111.444.777-35",
    ])
    def test_cpf_valido(self, validador, cpf):
        assert validador.validar_cpf(cpf) is True

    @pytest.mark.parametrize("cpf", [
        "5299822472",
        "529982247256",
        "529.982.247/25",
        "529.982.247-2A",
        "52998224724",
        "529.982.247-24",
        "00000000000",
        "11111111111",
        "",
    ])
    def test_cpf_invalido(self, validador, cpf):
        assert validador.validar_cpf(cpf) is False

    @pytest.mark.parametrize("valor", [
        None,
        52998224725,
        11144477735,
        True,
    ])
    def test_cpf_nao_texto(self, validador, valor):
        with pytest.raises(ValueError):
            validador.validar_cpf(valor)


class TestCNPJ:
    @pytest.mark.parametrize("cnpj", [
        "11222333000181",
        "11.222.333/0001-81",
        "04252011000110",
        "04.252.011/0001-10",
    ])
    def test_cnpj_valido(self, validador, cnpj):
        assert validador.validar_cnpj(cnpj) is True

    @pytest.mark.parametrize("cnpj", [
        "1122233300018",
        "112223330001811",
        "11.222.333-0001/81",
        "11.222.333/0001-8A",
        "11222333000180",
        "11.222.333/0001-80",
        "00000000000000",
        "11111111111111",
        "",
    ])
    def test_cnpj_invalido(self, validador, cnpj):
        assert validador.validar_cnpj(cnpj) is False

    @pytest.mark.parametrize("valor", [
        None,
        11222333000181,
        4252011000110,
        True,
    ])
    def test_cnpj_nao_texto(self, validador, valor):
        with pytest.raises(ValueError):
            validador.validar_cnpj(valor)
