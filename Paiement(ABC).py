
from abc import ABC, abstractmethod


# Classe abstraite
class Paiement(ABC):
    def __init__(self, montant):
        self._montant = float(montant)

    @abstractmethod
    def payer(self):
        pass


# Sous-classe CarteBancaire
class CarteBancaire(Paiement):
    def __init__(self, montant, numero, cvv):
        super().__init__(montant)
        self.numero = numero
        self.cvv = cvv

    def payer(self):
        return f"Paiement de {self._montant} € par Carte Bancaire confirmé."


# Sous-classe PayPal
class PayPal(Paiement):
    def __init__(self, montant, email, token_api):
        super().__init__(montant)
        self.email = email
        self.token_api = token_api

    def payer(self):
        return f"Paiement de {self._montant} € par PayPal confirmé."


# Sous-classe Crypto
class Crypto(Paiement):
    def __init__(self, montant, portefeuille, reseau):
        super().__init__(montant)
        self.portefeuille = portefeuille
        self.reseau = reseau

    def payer(self):
        return f"Paiement de {self._montant} € par Crypto ({self.reseau}) confirmé."


# Fonction utilitaire
def traiter_paiements(liste):
    for paiement in liste:
        print(paiement.payer())


# Programme principal
if __name__ == "__main__":

    paiements = [
        CarteBancaire(200, "123456789", "123"),
        CarteBancaire(350, "987654321", "456"),

        PayPal(150, "alice@gmail.com", "TOKEN123"),
        PayPal(250, "bob@gmail.com", "TOKEN456"),

        Crypto(100, "WALLET001", "BTC"),
        Crypto(300, "WALLET002", "ETH")
    ]

    traiter_paiements(paiements)
