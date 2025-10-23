class Author:
    def __init__(self, name):
        self.name = name
        self.ndoc = 0
        self.production = {}
    
    def add(self, doc_id, document):
        self.production[doc_id] = document
        self.ndoc += 1
    
    def __str__(self):
        return f"Auteur: {self.name}, {self.ndoc} document(s)"
    
    def stats(self):
        if self.ndoc == 0:
            return "Aucun document"
        
        taille_totale = sum(len(doc.texte) for doc in self.production.values())
        taille_moyenne = taille_totale / self.ndoc
        
        print(f"Auteur: {self.name}")
        print(f"Nombre de documents: {self.ndoc}")
        print(f"Taille moyenne: {taille_moyenne:.0f} caractères")