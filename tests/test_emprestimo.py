"""
Fluxo: EMPRESTIMO  (CT08)
ENTRADA_MINIMA: AJUSTAR com o valor descoberto em tests/explorar_emprestimo.py.
"""
from decimal import Decimal

import pytest

from pages.emprestimo_page import EmprestimoPage
from pages.evidencia import print_tela

VALOR_EMPRESTIMO = "1000.00"
ENTRADA_MINIMA = Decimal("200.00")  # <- AJUSTAR depois da exploracao

CASOS = [
    (Decimal("0.00"), False, "zero"),
    (ENTRADA_MINIMA - Decimal("0.01"), False, "logo_abaixo_do_minimo"),
    (ENTRADA_MINIMA, True, "no_minimo"),
]


@pytest.mark.parametrize(
    "entrada, deve_aprovar, nome", CASOS, ids=[c[2] for c in CASOS]
)
def test_ct08_emprestimo_com_entrada_abaixo_do_exigido(
    driver, base_url, cliente_com_duas_contas, entrada, deve_aprovar, nome
):
    origem, _ = cliente_com_duas_contas
    # Dado um cliente com saldo suficiente para a entrada
    pagina = EmprestimoPage(driver, base_url).abrir()
    # Quando pede um emprestimo de 1000,00 com a entrada do caso
    pagina.solicitar(VALOR_EMPRESTIMO, f"{entrada:.2f}", origem)
    status = pagina.status()
    mensagem = pagina.mensagem()
    aprovado = status.lower() == "approved"
    if aprovado != deve_aprovar:
        print_tela(driver, f"ct08_entrada_{nome}")
    detalhe = f"entrada {entrada}: status={status!r}; mensagem={mensagem!r}"
    # Entao o site responde e nega abaixo do minimo (ou aprova no minimo)
    assert status, f"o site nao respondeu ao pedido de emprestimo ({detalhe})"
    assert aprovado == deve_aprovar, detalhe