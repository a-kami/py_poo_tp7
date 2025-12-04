import json
from datetime import datetime

# Mixins
class Serializable:
    def to_json(self):
        return json.dumps(self.__dict__, ensure_ascii=False, default=str)
    
    @classmethod
    def from_json(cls, json_str):
        return cls(**json.loads(json_str))

class Historisable:
    def __init__(self):
        self.historique = []
    
    def enregistrer_etat(self, action="Modification"):
        self.historique.append({
            "date": datetime.now(),
            "action": action,
            "etat": self.__dict__.copy()
        })

class Journalisable:
    def journaliser(self, message):
        print(f"[JOURNAL] {datetime.now()}: {message}")

class Horodatable:
    def horodater(self):
        return {"horodatage": datetime.now(), "objet": self.__class__.__name__}

class ExportableCSV:
    def to_csv(self):
        headers = self.__dict__.keys()
        values = self.__dict__.values()
        return ",".join(map(str, headers)) + "\n" + ",".join(map(str, values))

# Classes métiers
class Contrat(Serializable, Historisable, Journalisable, Horodatable):
    def __init__(self, id, description):
        Historisable.__init__(self)
        self.id = id
        self.description = description
        self.enregistrer_etat("Création")
    
    def modifier(self, nouvelle_desc):
        self.journaliser(f"Modification contrat {self.id}")
        self.enregistrer_etat("Modification")
        self.description = nouvelle_desc

class Commande(Serializable, Historisable, ExportableCSV):
    def __init__(self, numero, client, montant):
        Historisable.__init__(self)
        self.numero = numero
        self.client = client
        self.montant = montant
        self.enregistrer_etat("Création")
    
    def changer_montant(self, nouveau_montant):
        self.enregistrer_etat("Changement montant")
        self.montant = nouveau_montant

# Exemple d'utilisation
if __name__ == "__main__":
    print("=== CONTRAT ===")
    contrat = Contrat(1, "Initial")
    contrat.modifier("Révisé")
    contrat.modifier("Final")
    
    print(f"JSON: {contrat.to_json()}")
    print(f"Horodatage: {contrat.horodater()}")
    print(f"Historique: {len(contrat.historique)} entrées")
    
    print("\n=== COMMANDE ===")
    commande = Commande(100, "Client A", 1500)
    commande.changer_montant(1800)
    
    print(f"CSV:\n{commande.to_csv()}")
    print(f"JSON: {commande.to_json()}")
    
    # Test sérialisation/desérialisation
    print("\n=== TEST SERIALISATION ===")
    json_contrat = contrat.to_json()
    contrat_recree = Contrat.from_json(json_contrat)
    print(f"Contrat recréé: ID={contrat_recree.id}, Desc={contrat_recree.description}")