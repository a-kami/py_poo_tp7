from datetime import datetime
import copy

# Mixins
class ValidationMixin:
    def valider_titre(self, titre):
        if not titre or not titre.strip():
            raise ValueError("Le titre ne peut pas être vide")
        return True

class HistoriqueMixin:
    def __init__(self):
        self._historique = []
    
    def sauvegarder_etat(self, action, donnees):
        self._historique.append({
            "date": datetime.now(),
            "action": action,
            "donnees": copy.deepcopy(donnees)
        })
    
    def afficher_historique(self):
        print(f"Historique ({len(self._historique)} entrées):")
        for entree in self._historique:
            date_str = entree["date"].strftime("%d/%m/%Y %H:%M")
            print(f"  [{date_str}] {entree['action']}")
            if "description" in entree["donnees"]:
                desc = entree["donnees"]["description"]
                if desc:
                    print(f"      Description: {desc[:50]}...")

class JournalisationMixin:
    def journaliser(self, message):
        timestamp = datetime.now().strftime("%H:%M:%S")
        print(f"[JOURNAL {timestamp}] {message}")

# Classe principale
class Tache(ValidationMixin, HistoriqueMixin, JournalisationMixin):
    def __init__(self, titre, description=""):
        # Initialiser HistoriqueMixin
        HistoriqueMixin.__init__(self)
        
        # Validation
        self.valider_titre(titre)
        
        # Attributs
        self.titre = titre
        self.description = description
        self.date_creation = datetime.now()
        
        # Journalisation et historique
        self.journaliser(f"Création tâche: '{titre}'")
        self.sauvegarder_etat("Création", {
            "titre": titre,
            "description": description
        })
    
    def mettre_a_jour(self, nouvelle_description):
        # Journalisation
        self.journaliser(f"Mise à jour tâche: '{self.titre}'")
        
        # Sauvegarde de l'état actuel avant modification
        self.sauvegarder_etat("Mise à jour", {
            "titre": self.titre,
            "description": self.description  # ancienne description
        })
        
        # Mise à jour
        self.description = nouvelle_description
    
    def afficher(self):
        print(f"\nTâche: {self.titre}")
        print(f"Créée le: {self.date_creation.strftime('%d/%m/%Y')}")
        print(f"Description: {self.description or 'Aucune'}")
        print("-" * 40)

# Exemple d'utilisation
if __name__ == "__main__":
    # Création d'une tâche
    tache = Tache(
        "Rédiger rapport",
        "Rédiger le rapport trimestriel pour la direction"
    )
    tache.afficher()
    
    # Mise à jour
    tache.mettre_a_jour(
        "Rédiger le rapport trimestriel incluant les nouveaux KPIs"
    )
    
    # Nouvelle mise à jour
    tache.mettre_a_jour(
        "Rapport final avec annexes et recommandations"
    )
    
    # Affichage de l'historique
    tache.afficher_historique()
    
    # Test validation
    print("\n=== Test validation ===")
    try:
        tache_invalide = Tache("", "Sans titre")
    except ValueError as e:
        print(f"Erreur attendue: {e}")
    
    try:
        tache_invalide = Tache("   ", "Titre vide")
    except ValueError as e:
        print(f"Erreur attendue: {e}")