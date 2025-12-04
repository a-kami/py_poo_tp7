from datetime import datetime
import json

class Horodatable:
    def horodatage(self): print(f"[LOG] {datetime.now()}")

class Validable:
    def valider(self):
        if not getattr(self, "titre", None): raise ValueError("Pas de titre")
        print("Validation OK")

class Serializable:
    def to_json(self): return json.dumps(self.__dict__)

class Historisable:
    def __init__(self): self.historique = []
    def ajouter(self, action): self.historique.append(f"{datetime.now()}: {action}")

class Document(Horodatable, Validable, Serializable, Historisable):
    def __init__(self, titre, contenu):
        Historisable.__init__(self)
        self.titre, self.contenu = titre, contenu
        self.ajouter("Document créé")
    
    def sauvegarder(self):
        self.horodatage()
        self.valider()
        print(f"Sauvegardé: {self.titre}")
        self.ajouter("Sauvegardé")

# Test rapide
d = Document("Test", "Contenu")
d.sauvegarder()
print(d.to_json())