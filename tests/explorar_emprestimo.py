"""
EXPLORACAO (nao e um caso de teste): descobre a partir de qual entrada o site aprova
um emprestimo de 1000,00. Rodar com:  python -m pytest tests/explorar_emprestimo.py -s
"""
import pytest

from pages.emprestimo_page import EmprestimoPage

ENTRADAS = ["0.00", "50.00", "100.00", "150.00", "199.99", "200.00", "250.00", "400.00"]


@pytest.mark.parametrize("entrada", ENTRADAS)
def test_explorar(driver, base_url, cliente_com_duas_contas, entrada):
    origem, _ = cliente_com_duas_contas
    pagina = EmprestimoPage(driver, base_url).abrir()
    pagina.solicitar("1000.00", entrada, origem)
    print(f"\nEMPRESTIMO 1000.00 | entrada {entrada} -> status={pagina.status()!r} | {pagina.mensagem()!r}")