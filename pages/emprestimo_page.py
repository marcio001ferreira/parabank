"""Page Object da tela Request Loan do ParaBank."""
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait

ESPERA = 10


class EmprestimoPage:
    VALOR = (By.ID, "amount")
    ENTRADA = (By.ID, "downPayment")
    CONTA = (By.ID, "fromAccountId")
    BOTAO = (By.CSS_SELECTOR, "input[value='Apply Now']")
    STATUS = (By.ID, "loanStatus")
    MENSAGENS = ("loanRequestApproved", "loanRequestDenied", "requestLoanError")

    def __init__(self, driver, base_url):
        self.driver = driver
        self.base_url = base_url

    def abrir(self):
        self.driver.get(self.base_url + "/requestloan.htm")
        # a lista de contas e carregada por JavaScript
        WebDriverWait(self.driver, ESPERA).until(
            lambda d: len(Select(d.find_element(*self.CONTA)).options) >= 1
        )
        return self

    def solicitar(self, valor, entrada, conta):
        campo = self.driver.find_element(*self.VALOR)
        campo.clear()
        campo.send_keys(valor)
        campo = self.driver.find_element(*self.ENTRADA)
        campo.clear()
        campo.send_keys(entrada)
        Select(self.driver.find_element(*self.CONTA)).select_by_visible_text(str(conta))
        self.driver.find_element(*self.BOTAO).click()

    def status(self, espera=ESPERA):
        """Texto do status ('Approved' ou 'Denied'). Vazio se o site nao responder."""
        try:
            return WebDriverWait(self.driver, espera).until(
                lambda d: d.find_element(*self.STATUS).text.strip()
            )
        except TimeoutException:
            return ""

    def mensagem(self):
        """Texto da mensagem visivel (aprovado, negado ou erro), para citar no relatorio."""
        for id_ in self.MENSAGENS:
            for elemento in self.driver.find_elements(By.ID, id_):
                if elemento.is_displayed():
                    return elemento.text.strip()
        return ""