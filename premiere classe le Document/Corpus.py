import pandas as pd
import pickle

class Corpus:
    def __init__(self, nom):
        self.nom = nom
        self.authors = {}
        self.id2doc = {}
        self.ndoc = 0
        self.naut = 0
    
    def add_doc(self, doc):
        self.id2doc[self.ndoc] = doc
        
        # Gérer l'auteur
        if doc.auteur not in self.authors:
            from Author import Author
            self.authors[doc.auteur] = Author(doc.auteur)
            self.naut += 1
        
        self.authors[doc.auteur].add(self.ndoc, doc)
        self.ndoc += 1
    
    def show_by_date(self, n=None):
        docs_sorted = sorted(self.id2doc.values(), key=lambda x: x.date, reverse=True)
        for doc in docs_sorted[:n]:
            print(doc)
    
    def show_by_title(self, n=None):
        docs_sorted = sorted(self.id2doc.values(), key=lambda x: x.titre)
        for doc in docs_sorted[:n]:
            print(doc)
    
    def __repr__(self):
        return f"Corpus '{self.nom}': {self.ndoc} docs, {self.naut} auteurs"
    
    def save(self, filename):
        # Sauvegarde pickle
        with open(f"{filename}.pkl", "wb") as f:
            pickle.dump(self, f)
        
        # Sauvegarde DataFrame
        data = []
        for id_doc, doc in self.id2doc.items():
            data.append({
                'id': id_doc,
                'titre': doc.titre,
                'auteur': doc.auteur,
                'date': doc.date,
                'url': doc.url,
                'texte': doc.texte
            })
        df = pd.DataFrame(data)
        df.to_csv(f"{filename}.csv", index=False)
        print(f"Corpus sauvegardé: {filename}")
    
    @staticmethod
    def load(filename):
        with open(f"{filename}.pkl", "rb") as f:
            corpus = pickle.load(f)
        print(f"Corpus chargé: {corpus}")
        return corpus