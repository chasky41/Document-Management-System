# main.py

from Document import Document
from Author import Author
from Corpus import Corpus
from datetime import datetime
import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext, filedialog
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import pandas as pd
import random
import os # Ajout pour le test 3.4

class CorpusGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("📊 Corpus Manager Pro - CHARAF - MOUHAMMED ")
        self.root.geometry("1400x850")
        self.root.configure(bg='#0f172a')
        
        self.corpus = Corpus("Mon Corpus Professionnel")
        
        # Couleurs professionnelles
        self.colors = {
            'primary': '#3b82f6',      # Bleu
            'secondary': '#8b5cf6',    # Violet
            'success': '#10b981',      # Vert
            'warning': '#f59e0b',      # Orange
            'danger': '#ef4444',       # Rouge
            'dark': '#0f172a',         # Bleu nuit
            'light': '#f1f5f9',        # Gris clair
            'white': '#ffffff',
            'gradient1': '#667eea',
            'gradient2': '#764ba2'
        }
        
        self.setup_styles()
        self.create_header()
        self.create_main_container()
        self.load_sample_data() # Appel de la fonction de chargement
        self.update_all_displays() # Mise à jour initiale

    def setup_styles(self):
        style = ttk.Style()
        style.theme_use('clam')
        
        # Style pour les onglets
        style.configure('TNotebook', background=self.colors['dark'], borderwidth=0)
        style.configure('TNotebook.Tab', 
                        background=self.colors['dark'], 
                        foreground=self.colors['light'], 
                        padding=[20, 10], 
                        font=('Segoe UI', 10, 'bold'))
        style.map('TNotebook.Tab', 
                  background=[('selected', self.colors['primary'])],
                  foreground=[('selected', self.colors['white'])])
        
        # Style pour les frames
        style.configure('Card.TFrame', background=self.colors['white'], relief='flat')
        style.configure('Dark.TFrame', background=self.colors['dark'])
        
        # Style pour les labels
        style.configure('Title.TLabel', 
                        background=self.colors['white'], 
                        foreground=self.colors['dark'], 
                        font=('Segoe UI', 11, 'bold'))
        style.configure('Header.TLabel', 
                        background=self.colors['dark'], 
                        foreground=self.colors['white'], 
                        font=('Segoe UI', 24, 'bold'))
        
        # Style pour les boutons
        style.configure('Primary.TButton', 
                        background=self.colors['primary'], 
                        foreground=self.colors['white'], 
                        borderwidth=0, 
                        focuscolor='none',
                        font=('Segoe UI', 10, 'bold'), 
                        padding=[20, 10])
        style.map('Primary.TButton', 
                  background=[('active', self.colors['secondary'])])
        
        style.configure('Success.TButton', 
                        background=self.colors['success'], 
                        foreground=self.colors['white'], 
                        borderwidth=0, 
                        font=('Segoe UI', 10, 'bold'), 
                        padding=[15, 8])
        
        style.configure('Warning.TButton', 
                        background=self.colors['warning'], 
                        foreground=self.colors['white'], 
                        borderwidth=0, 
                        font=('Segoe UI', 10, 'bold'), 
                        padding=[15, 8])

    def create_header(self):
        header = tk.Frame(self.root, bg=self.colors['dark'], height=100)
        header.pack(fill='x', side='top')
        
        # Titre avec gradient effect
        title_frame = tk.Frame(header, bg=self.colors['dark'])
        title_frame.pack(pady=20)
        
        tk.Label(title_frame, 
                 text="📊 CORPUS MANAGER",
                 font=('Segoe UI', 28, 'bold'), 
                 fg=self.colors['primary'], 
                 bg=self.colors['dark']).pack()
        
        tk.Label(title_frame,
                 text="Enterprise Document Management System",
                 font=('Segoe UI', 11),
                 fg=self.colors['light'],
                 bg=self.colors['dark']).pack()

    def create_main_container(self):
        main_container = tk.Frame(self.root, bg=self.colors['light'])
        main_container.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Notebook avec onglets
        notebook = ttk.Notebook(main_container, style='TNotebook')
        notebook.pack(fill='both', expand=True)
        
        # Onglets
        self.create_dashboard_tab(notebook)
        self.create_add_tab(notebook)
        self.create_view_tab(notebook)
        self.create_authors_tab(notebook)
        self.create_analytics_tab(notebook)
        self.create_data_management_tab(notebook)

    def create_dashboard_tab(self, notebook):
        tab = tk.Frame(notebook, bg=self.colors['light'])
        notebook.add(tab, text="🏠 Dashboard")
        
        # Cartes statistiques
        cards_frame = tk.Frame(tab, bg=self.colors['light'])
        cards_frame.pack(fill='x', padx=20, pady=20)
        
        self.create_stat_card(cards_frame, "📚 Documents", "0", self.colors['primary'], 0)
        self.create_stat_card(cards_frame, "👥 Auteurs", "0", self.colors['secondary'], 1)
        self.create_stat_card(cards_frame, "📝 Moy. Caractères", "0", self.colors['success'], 2)
        self.create_stat_card(cards_frame, "📅 Docs ce mois", "0", self.colors['warning'], 3)
        
        # Graphiques
        graph_frame = tk.Frame(tab, bg=self.colors['white'], relief='solid', borderwidth=1)
        graph_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        self.create_dashboard_charts(graph_frame)

    def create_stat_card(self, parent, title, value, color, col):
        card = tk.Frame(parent, bg=color, relief='flat', borderwidth=0)
        card.grid(row=0, column=col, padx=10, pady=10, sticky='ew')
        parent.columnconfigure(col, weight=1)
        
        tk.Label(card, text=title, 
                 font=('Segoe UI', 12, 'bold'),
                 fg=self.colors['white'],
                 bg=color).pack(pady=(15, 5))
        
        value_label = tk.Label(card, text=value, 
                              font=('Segoe UI', 32, 'bold'),
                              fg=self.colors['white'],
                              bg=color)
        value_label.pack(pady=(5, 15))
        
        # Stocker pour mise à jour
        if col == 0:
            self.stat_docs = value_label
        elif col == 1:
            self.stat_authors = value_label
        elif col == 2:
            self.stat_avg = value_label
        elif col == 3:
            self.stat_month = value_label

    def create_dashboard_charts(self, parent):
        fig = Figure(figsize=(12, 5), facecolor=self.colors['white'])
        
        # Graphique 1: Documents par auteur
        ax1 = fig.add_subplot(121)
        ax1.set_title('Documents par Auteur', fontsize=14, fontweight='bold', color=self.colors['dark'])
        ax1.set_facecolor(self.colors['light'])
        
        # Graphique 2: Timeline
        ax2 = fig.add_subplot(122)
        ax2.set_title('Publications par Mois', fontsize=14, fontweight='bold', color=self.colors['dark'])
        ax2.set_facecolor(self.colors['light'])
        
        fig.tight_layout(pad=3.0) # Empêche les titres de se chevaucher

        self.chart_canvas = FigureCanvasTkAgg(fig, parent)
        self.chart_canvas.get_tk_widget().pack(fill='both', expand=True, padx=20, pady=20)
        
        self.fig = fig
        self.ax1 = ax1
        self.ax2 = ax2

    def create_add_tab(self, notebook):
        tab = tk.Frame(notebook, bg=self.colors['light'])
        notebook.add(tab, text="➕ Ajouter")
        
        # Card container
        card = tk.Frame(tab, bg=self.colors['white'], relief='solid', borderwidth=1)
        card.pack(fill='both', expand=True, padx=40, pady=40)
        
        # Titre de la section
        tk.Label(card, text="📝 Nouveau Document",
                 font=('Segoe UI', 18, 'bold'),
                 fg=self.colors['dark'],
                 bg=self.colors['white']).pack(pady=20)
        
        # Formulaire
        form_frame = tk.Frame(card, bg=self.colors['white'])
        form_frame.pack(fill='both', expand=True, padx=40, pady=20)
        
        # Titre
        self.create_form_field(form_frame, "Titre du document", 0)
        self.titre_entry = ttk.Entry(form_frame, width=60, font=('Segoe UI', 11))
        self.titre_entry.grid(row=1, column=0, pady=(0, 20), sticky='ew')
        
        # Auteur
        self.create_form_field(form_frame, "Nom de l'auteur", 2)
        self.auteur_entry = ttk.Entry(form_frame, width=60, font=('Segoe UI', 11))
        self.auteur_entry.grid(row=3, column=0, pady=(0, 20), sticky='ew')
        
        # Date et URL sur la même ligne
        row_frame = tk.Frame(form_frame, bg=self.colors['white'])
        row_frame.grid(row=4, column=0, pady=(0, 20), sticky='ew')
        
        left_frame = tk.Frame(row_frame, bg=self.colors['white'])
        left_frame.pack(side='left', fill='both', expand=True, padx=(0, 10))
        self.create_form_field(left_frame, "Date (YYYY-MM-DD)", 0)
        self.date_entry = ttk.Entry(left_frame, width=30, font=('Segoe UI', 11))
        self.date_entry.grid(row=1, column=0, sticky='ew')
        self.date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))
        
        right_frame = tk.Frame(row_frame, bg=self.colors['white'])
        right_frame.pack(side='right', fill='both', expand=True, padx=(10, 0))
        self.create_form_field(right_frame, "URL", 0)
        self.url_entry = ttk.Entry(right_frame, width=30, font=('Segoe UI', 11))
        self.url_entry.grid(row=1, column=0, sticky='ew')
        
        # Texte
        self.create_form_field(form_frame, "Contenu du document", 5)
        self.texte_text = scrolledtext.ScrolledText(form_frame, width=60, height=12, 
                                                      font=('Consolas', 10), 
                                                      relief='solid', borderwidth=1)
        self.texte_text.grid(row=6, column=0, pady=(0, 20), sticky='ew')
        
        # Bouton
        btn_frame = tk.Frame(card, bg=self.colors['white'])
        btn_frame.pack(pady=20)
        
        ttk.Button(btn_frame, text="✅ Ajouter le Document", 
                   style='Primary.TButton',
                   command=self.ajouter_doc).pack()

    def create_form_field(self, parent, label_text, row):
        tk.Label(parent, text=label_text, 
                 font=('Segoe UI', 10, 'bold'), 
                 fg=self.colors['dark'], 
                 bg=self.colors['white'],
                 anchor='w').grid(row=row, column=0, sticky='w', pady=(0, 5))

    def create_view_tab(self, notebook):
        tab = tk.Frame(notebook, bg=self.colors['light'])
        notebook.add(tab, text="📚 Documents")
        
        # Barre d'outils
        toolbar = tk.Frame(tab, bg=self.colors['white'], relief='solid', borderwidth=1)
        toolbar.pack(fill='x', padx=20, pady=(20, 10))
        
        tk.Label(toolbar, text="Trier par:", 
                 font=('Segoe UI', 10, 'bold'), 
                 bg=self.colors['white'], 
                 fg=self.colors['dark']).pack(side='left', padx=20, pady=10)
        
        ttk.Button(toolbar, text="📅 Date", style='Success.TButton', 
                   command=self.afficher_par_date).pack(side='left', padx=5, pady=10)
        ttk.Button(toolbar, text="🔤 Titre", style='Success.TButton', 
                   command=self.afficher_par_titre).pack(side='left', padx=5, pady=10)
        ttk.Button(toolbar, text="🔄 Rafraîchir", style='Warning.TButton', 
                   command=self.afficher_tous).pack(side='left', padx=5, pady=10)
        
        # Liste des documents
        list_frame = tk.Frame(tab, bg=self.colors['white'], relief='solid', borderwidth=1)
        list_frame.pack(fill='both', expand=True, padx=20, pady=(0, 20))
        
        scrollbar = ttk.Scrollbar(list_frame)
        scrollbar.pack(side='right', fill='y')
        
        self.doc_listbox = tk.Listbox(list_frame, 
                                        yscrollcommand=scrollbar.set,
                                        font=('Consolas', 11),
                                        bg=self.colors['white'],
                                        fg=self.colors['dark'],
                                        selectbackground=self.colors['primary'],
                                        selectforeground=self.colors['white'],
                                        borderwidth=0,
                                        highlightthickness=0)
        self.doc_listbox.pack(fill='both', expand=True, padx=10, pady=10)
        scrollbar.config(command=self.doc_listbox.yview)
        
        self.doc_listbox.bind('<Double-Button-1>', self.voir_detail_doc)

    def create_authors_tab(self, notebook):
        tab = tk.Frame(notebook, bg=self.colors['light'])
        notebook.add(tab, text="👥 Auteurs")
        
        # Titre
        title_frame = tk.Frame(tab, bg=self.colors['white'], relief='solid', borderwidth=1)
        title_frame.pack(fill='x', padx=20, pady=(20, 10))
        
        tk.Label(title_frame, text="👥 Liste des Auteurs",
                 font=('Segoe UI', 18, 'bold'),
                 fg=self.colors['dark'],
                 bg=self.colors['white']).pack(pady=15)

        # Liste
        list_frame = tk.Frame(tab, bg=self.colors['white'], relief='solid', borderwidth=1)
        list_frame.pack(fill='both', expand=True, padx=20, pady=(0, 20))
        
        scrollbar = ttk.Scrollbar(list_frame)
        scrollbar.pack(side='right', fill='y')
        
        self.auteur_listbox = tk.Listbox(list_frame,
                                          yscrollcommand=scrollbar.set,
                                          font=('Consolas', 12),
                                          bg=self.colors['white'],
                                          fg=self.colors['dark'],
                                          selectbackground=self.colors['secondary'],
                                          selectforeground=self.colors['white'],
                                          borderwidth=0,
                                          highlightthickness=0)
        self.auteur_listbox.pack(fill='both', expand=True, padx=10, pady=10)
        scrollbar.config(command=self.auteur_listbox.yview)
        
        self.auteur_listbox.bind('<Double-Button-1>', self.voir_stats_auteur)
        
        # Bouton
        btn_frame = tk.Frame(tab, bg=self.colors['light'])
        btn_frame.pack(pady=10)
        ttk.Button(btn_frame, text="🔄 Rafraîchir", style='Primary.TButton', 
                   command=self.afficher_auteurs).pack()

    def create_analytics_tab(self, notebook):
        tab = tk.Frame(notebook, bg=self.colors['light'])
        notebook.add(tab, text="📊 Analytics")
        
        # Graphiques détaillés
        fig = Figure(figsize=(14, 8), facecolor=self.colors['light'])
        
        # 4 graphiques
        ax1 = fig.add_subplot(221)
        ax2 = fig.add_subplot(222)
        ax3 = fig.add_subplot(223)
        ax4 = fig.add_subplot(224)
        
        fig.tight_layout(pad=4.0)
        
        canvas = FigureCanvasTkAgg(fig, tab)
        canvas.get_tk_widget().pack(fill='both', expand=True, padx=20, pady=20)
        
        self.analytics_fig = fig
        self.analytics_axes = [ax1, ax2, ax3, ax4]
        
        # Bouton refresh
        btn_frame = tk.Frame(tab, bg=self.colors['light'])
        btn_frame.pack(pady=10)
        ttk.Button(btn_frame, text="🔄 Actualiser Analytics", 
                   style='Primary.TButton',
                   command=self.update_analytics).pack()

    def create_data_management_tab(self, notebook):
        tab = tk.Frame(notebook, bg=self.colors['light'])
        notebook.add(tab, text="💾 Gestion Données")
        
        # Section sauvegarde
        save_card = tk.Frame(tab, bg=self.colors['white'], relief='solid', borderwidth=1)
        save_card.pack(fill='x', padx=40, pady=20)
        
        tk.Label(save_card, text="💾 Sauvegarde et Chargement",
                 font=('Segoe UI', 18, 'bold'),
                 fg=self.colors['dark'],
                 bg=self.colors['white']).pack(pady=20)
        
        btn_frame = tk.Frame(save_card, bg=self.colors['white'])
        btn_frame.pack(pady=20)
        
        ttk.Button(btn_frame, text="💾 Sauvegarder Corpus (Pickle)", 
                   style='Success.TButton',
                   command=self.sauvegarder_corpus).pack(side='left', padx=10)
        ttk.Button(btn_frame, text="📂 Charger Corpus (Pickle)", 
                   style='Primary.TButton',
                   command=self.charger_corpus).pack(side='left', padx=10)
        ttk.Button(btn_frame, text="📊 Exporter CSV", 
                   style='Warning.TButton',
                   command=self.exporter_csv).pack(side='left', padx=10)
        
        # Section test (Point 3.4)
        test_card = tk.Frame(tab, bg=self.colors['white'], relief='solid', borderwidth=1)
        test_card.pack(fill='both', expand=True, padx=40, pady=20)
        
        tk.Label(test_card, text="🧪 Test de la Chaîne de Traitement (Point 3.4)",
                 font=('Segoe UI', 18, 'bold'),
                 fg=self.colors['dark'],
                 bg=self.colors['white']).pack(pady=20)
        
        self.test_text = scrolledtext.ScrolledText(test_card, 
                                                     width=80, height=20,
                                                     font=('Consolas', 10),
                                                     bg=self.colors['light'],
                                                     fg=self.colors['dark'],
                                                     relief='solid',
                                                     borderwidth=1)
        self.test_text.pack(fill='both', expand=True, padx=20, pady=20)
        
        test_btn_frame = tk.Frame(test_card, bg=self.colors['white'])
        test_btn_frame.pack(pady=20)
        
        ttk.Button(test_btn_frame, text="▶️ Tester Sauvegarde/Chargement", 
                   style='Primary.TButton',
                   command=self.tester_chaine).pack()

    # === MÉTHODES FONCTIONNELLES ===

    def ajouter_doc(self):
        try:
            titre = self.titre_entry.get().strip()
            auteur = self.auteur_entry.get().strip()
            date_str = self.date_entry.get().strip()
            url = self.url_entry.get().strip()
            texte = self.texte_text.get("1.0", tk.END).strip()
            
            if not all([titre, auteur, date_str, url, texte]):
                messagebox.showwarning("⚠️ Attention", "Tous les champs sont obligatoires!")
                return
            
            date = datetime.strptime(date_str, "%Y-%m-%d")
            doc = Document(titre, auteur, date, url, texte)
            self.corpus.add_doc(doc)
            
            # Vider les champs
            self.titre_entry.delete(0, tk.END)
            self.auteur_entry.delete(0, tk.END)
            self.url_entry.delete(0, tk.END)
            self.texte_text.delete("1.0", tk.END)
            self.date_entry.delete(0, tk.END)
            self.date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))
            
            self.update_all_displays()
            messagebox.showinfo("✅ Succès", f"Document '{titre}' ajouté avec succès!")
            
        except Exception as e:
            messagebox.showerror("❌ Erreur", f"Erreur lors de l'ajout: {str(e)}")

    def afficher_tous(self):
        self.doc_listbox.delete(0, tk.END)
        # Tri par ID par défaut
        docs_sorted = sorted(self.corpus.id2doc.items())
        for id_doc, doc in docs_sorted:
            self.doc_listbox.insert(tk.END, 
                 f"[{id_doc:03d}] {doc.titre[:50]:50s} | {doc.auteur:20s} | {doc.date.strftime('%Y-%m-%d')}")

    def afficher_par_date(self):
        self.doc_listbox.delete(0, tk.END)
        # Utilise la méthode de Corpus
        docs_sorted = self.corpus.get_docs_sorted_by_date()
        for doc in docs_sorted:
            # On doit retrouver l'ID (un peu moins efficace, mais ok pour une GUI)
            doc_id = [id for id, d in self.corpus.id2doc.items() if d == doc][0]
            self.doc_listbox.insert(tk.END,
                f"[{doc_id:03d}] {doc.date.strftime('%Y-%m-%d')} | {doc.titre[:50]:50s} | {doc.auteur}")

    def afficher_par_titre(self):
        self.doc_listbox.delete(0, tk.END)
        # Utilise la méthode de Corpus
        docs_sorted = self.corpus.get_docs_sorted_by_title()
        for doc in docs_sorted:
            doc_id = [id for id, d in self.corpus.id2doc.items() if d == doc][0]
            self.doc_listbox.insert(tk.END,
                f"[{doc_id:03d}] {doc.titre[:50]:50s} | {doc.auteur:20s}")

    def voir_detail_doc(self, event):
        selection = self.doc_listbox.curselection()
        if not selection:
            return
        
        try:
            text = self.doc_listbox.get(selection[0])
            id_doc = int(text.split(']')[0].replace('[', ''))
            doc = self.corpus.id2doc[id_doc]
        except (IndexError, ValueError, KeyError):
            messagebox.showerror("❌ Erreur", "Impossible de récupérer le document.")
            return

        win = tk.Toplevel(self.root)
        win.title(f"📄 {doc.titre}")
        win.geometry("700x600")
        win.configure(bg=self.colors['white'])
        
        # Header
        header = tk.Frame(win, bg=self.colors['primary'])
        header.pack(fill='x')
        tk.Label(header, text=doc.titre,
                 font=('Segoe UI', 16, 'bold'),
                 fg=self.colors['white'],
                 bg=self.colors['primary']).pack(pady=15)
        
        # Contenu
        content = tk.Frame(win, bg=self.colors['white'])
        content.pack(fill='both', expand=True, padx=20, pady=20)
        
        info = f"""📝 Titre: {doc.titre}
👤 Auteur: {doc.auteur}
📅 Date: {doc.date.strftime('%Y-%m-%d')}
🔗 URL: {doc.url}
📊 Taille: {len(doc.texte)} caractères
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Contenu:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
{doc.texte}
"""
        
        text_widget = scrolledtext.ScrolledText(content, wrap=tk.WORD,
                                                font=('Segoe UI', 10),
                                                bg=self.colors['light'],
                                                relief='solid',
                                                borderwidth=1)
        text_widget.pack(fill='both', expand=True)
        text_widget.insert("1.0", info)
        text_widget.config(state='disabled')

    def afficher_auteurs(self):
        self.auteur_listbox.delete(0, tk.END)
        auteurs_sorted = sorted(self.corpus.authors.items(),
                                key=lambda x: x[1].ndoc, reverse=True)
        for nom, auteur in auteurs_sorted:
            self.auteur_listbox.insert(tk.END,
                f"👤 {nom:30s} | 📚 {auteur.ndoc:3d} document(s)")

    def voir_stats_auteur(self, event):
        selection = self.auteur_listbox.curselection()
        if not selection:
            return
        
        try:
            text = self.auteur_listbox.get(selection[0])
            nom = text.split('|')[0].replace('👤', '').strip()
            auteur = self.corpus.authors[nom]
        except (IndexError, KeyError):
            messagebox.showerror("❌ Erreur", "Impossible de récupérer l'auteur.")
            return

        taille_totale = sum(len(doc.texte) for doc in auteur.production.values())
        taille_moy = taille_totale / auteur.ndoc if auteur.ndoc > 0 else 0
        
        stats = f"""👤 Auteur: {auteur.name}
📚 Nombre de documents: {auteur.ndoc}
📊 Taille moyenne: {taille_moy:.0f} caractères
📝 Taille totale: {taille_totale} caractères
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Documents publiés:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""
        # Tri des documents de l'auteur par date
        docs_sorted = sorted(auteur.production.items(),
                             key=lambda x: x[1].date, reverse=True)
        
        for id_doc, doc in docs_sorted:
            stats += f"  [{id_doc:03d}] {doc.date.strftime('%Y-%m-%d')} - {doc.titre}\n"
            
        messagebox.showinfo(f"📊 Statistiques - {nom}", stats)

    # === AJOUT/COMPLÉTION ===
    # La méthode suivante était coupée. La voici complétée.
    def update_dashboard_stats(self):
        # Mise à jour des cartes stats
        self.stat_docs.config(text=str(self.corpus.ndoc))
        self.stat_authors.config(text=str(self.corpus.naut))
        
        avg_len = 0
        docs_month = 0
        
        if self.corpus.ndoc > 0:
            avg_len = sum(len(doc.texte) for doc in self.corpus.id2doc.values()) / self.corpus.ndoc
            
            # Docs ce mois
            now = datetime.now()
            docs_month = sum(1 for doc in self.corpus.id2doc.values()
                             if doc.date.year == now.year and doc.date.month == now.month)
        
        self.stat_avg.config(text=f"{int(avg_len)}")
        self.stat_month.config(text=str(docs_month))
            
        # Mise à jour graphiques dashboard
        self.ax1.clear()
        self.ax2.clear()
        
        # Graph 1: Top auteurs
        if self.corpus.naut > 0:
            authors_data = [(a.name, a.ndoc) for a in self.corpus.authors.values()]
            authors_data.sort(key=lambda x: x[1], reverse=True)
            top_authors = authors_data[:5]
            
            names = [a[0] for a in top_authors]
            counts = [a[1] for a in top_authors]
            
            self.ax1.barh(names, counts, color=self.colors['primary'])
            self.ax1.set_xlabel('Nombre de documents')
            self.ax1.set_title('Top 5 Auteurs', fontweight='bold')
            self.ax1.invert_yaxis() # Le plus productif en haut
        else:
            self.ax1.text(0.5, 0.5, "Pas de données", horizontalalignment='center', verticalalignment='center')
            self.ax1.set_title('Top 5 Auteurs', fontweight='bold')

        # Graph 2: Timeline
        dates = [doc.date for doc in self.corpus.id2doc.values()]
        if dates:
            df_dates = pd.DataFrame(dates, columns=['date'])
            df_dates.set_index('date', inplace=True)
            # Regroupe par mois. 'ME' = Month-End
            monthly_counts = df_dates.resample('ME').size()
            monthly_counts.plot(kind='line', ax=self.ax2, color=self.colors['secondary'], marker='o')
            self.ax2.set_xlabel('Mois')
            self.ax2.set_ylabel('Nb. Documents')
        else:
            self.ax2.text(0.5, 0.5, "Pas de données", horizontalalignment='center', verticalalignment='center')
        
        self.ax2.set_title('Publications par Mois', fontweight='bold')
        self.chart_canvas.draw()

    # === AJOUT/COMPLÉTION ===
    # Méthodes manquantes pour les onglets Analytics et Gestion
    
    def update_analytics(self):
        """Met à jour les 4 graphiques de l'onglet Analytics."""
        
        ax1, ax2, ax3, ax4 = self.analytics_axes
        ax1.clear()
        ax2.clear()
        ax3.clear()
        ax4.clear()

        # Données
        authors_data = sorted([(a.name, a.ndoc) for a in self.corpus.authors.values()], key=lambda x: x[1], reverse=True)
        doc_lengths = [len(doc.texte) for doc in self.corpus.id2doc.values()]
        dates = [doc.date for doc in self.corpus.id2doc.values()]

        # 1. Top 5 Auteurs (Barres)
        if authors_data:
            top_authors = authors_data[:5]
            names = [a[0] for a in top_authors]
            counts = [a[1] for a in top_authors]
            ax1.bar(names, counts, color=self.colors['primary'])
            ax1.set_title('Top 5 Auteurs Productifs', fontweight='bold')
            ax1.set_ylabel('Nb. Documents')
        else:
            ax1.text(0.5, 0.5, "Pas de données", ha='center')
            ax1.set_title('Top 5 Auteurs Productifs', fontweight='bold')

        # 2. Distribution Taille Documents (Histogramme)
        if doc_lengths:
            ax2.hist(doc_lengths, bins=20, color=self.colors['success'])
            ax2.set_title('Distribution Taille Documents', fontweight='bold')
            ax2.set_xlabel('Nb. Caractères')
            ax2.set_ylabel('Fréquence')
        else:
            ax2.text(0.5, 0.5, "Pas de données", ha='center')
            ax2.set_title('Distribution Taille Documents', fontweight='bold')

        # 3. Publications Mensuelles (Ligne)
        if dates:
            df_dates = pd.DataFrame(dates, columns=['date']).set_index('date')
            monthly_counts = df_dates.resample('ME').size()
            monthly_counts.plot(kind='line', ax=ax3, color=self.colors['warning'], marker='.')
            ax3.set_title('Publications Mensuelles (Timeline)', fontweight='bold')
            ax3.set_ylabel('Nb. Documents')
        else:
            ax3.text(0.5, 0.5, "Pas de données", ha='center')
            ax3.set_title('Publications Mensuelles (Timeline)', fontweight='bold')

        # 4. Documents par Auteur (Camembert)
        if authors_data:
            # Regroupe les "autres" pour la lisibilité
            top_5_names = [a[0] for a in authors_data[:5]]
            top_5_counts = [a[1] for a in authors_data[:5]]
            
            others_count = sum(a[1] for a in authors_data[5:])
            if others_count > 0:
                top_5_names.append('Autres')
                top_5_counts.append(others_count)

            ax4.pie(top_5_counts, labels=top_5_names, autopct='%1.1f%%',
                    startangle=90, colors=plt.cm.Paired.colors)
            ax4.set_title('Documents par Auteur (Camembert)', fontweight='bold')
        else:
            ax4.text(0.5, 0.5, "Pas de données", ha='center')
            ax4.set_title('Documents par Auteur (Camembert)', fontweight='bold')
        
        self.analytics_fig.tight_layout(pad=4.0)
        self.analytics_fig.canvas.draw()


    def update_all_displays(self):
        """Fonction utilitaire pour tout rafraîchir."""
        self.afficher_tous()
        self.afficher_auteurs()
        self.update_dashboard_stats()
        self.update_analytics()

    def sauvegarder_corpus(self):
        """Sauvegarde le corpus entier avec Pickle."""
        filepath = filedialog.asksaveasfilename(
            defaultextension=".pkl",
            filetypes=[("Pickle files", "*.pkl"), ("All files", "*.*")],
            title="Sauvegarder le corpus"
        )
        if not filepath:
            return
        
        try:
            self.corpus.save_pickle(filepath)
            messagebox.showinfo("✅ Succès", f"Corpus sauvegardé avec succès sous:\n{filepath}")
        except Exception as e:
            messagebox.showerror("❌ Erreur", f"Impossible de sauvegarder le fichier: {e}")

    def charger_corpus(self):
        """Charge un corpus depuis un fichier Pickle."""
        filepath = filedialog.askopenfilename(
            defaultextension=".pkl",
            filetypes=[("Pickle files", "*.pkl"), ("All files", "*.*")],
            title="Charger un corpus"
        )
        if not filepath:
            return
            
        try:
            # La méthode load_pickle est statique et retourne une nouvelle instance
            self.corpus = Corpus.load_pickle(filepath)
            self.update_all_displays()
            messagebox.showinfo("✅ Succès", f"Corpus '{self.corpus.nom}' chargé avec succès !")
        except Exception as e:
            messagebox.showerror("❌ Erreur", f"Impossible de charger le fichier: {e}")

    def exporter_csv(self):
        """Exporte les données au format CSV."""
        filepath = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")],
            title="Exporter en CSV"
        )
        if not filepath:
            return
            
        try:
            self.corpus.save_dataframe(filepath)
            messagebox.showinfo("✅ Succès", f"Corpus exporté en CSV sous:\n{filepath}")
        except Exception as e:
            messagebox.showerror("❌ Erreur", f"Impossible d'exporter le fichier: {e}")

    def log_test(self, message):
        """Ajoute un message au journal de test (Point 3.4)."""
        self.test_text.insert(tk.END, f"[{datetime.now().strftime('%H:%M:%S')}] {message}\n")
        self.test_text.see(tk.END) # Auto-scroll
        self.root.update_idletasks() # Force la mise à jour de l'UI

    def tester_chaine(self):
        """
        Point 3.4: Teste l'ensemble de la chaîne de sauvegarde et chargement.
        """
        self.test_text.delete("1.0", tk.END)
        test_filename = "corpus_test_temp.pkl"
        
        try:
            # 1. Sauvegarde
            self.log_test(f"Début du test. Sauvegarde du corpus actuel ({self.corpus.ndoc} docs) vers '{test_filename}'...")
            self.corpus.save_pickle(test_filename)
            self.log_test("Sauvegarde terminée avec succès.")
            
            # 2. Effacement
            self.log_test("Effacement du corpus en mémoire...")
            original_doc_count = self.corpus.ndoc
            self.corpus = Corpus("Corpus Vide Temporaire")
            self.update_all_displays()
            self.log_test(f"Corpus en mémoire effacé. (Documents actuels: {self.corpus.ndoc})")
            
            # 3. Chargement
            self.log_test(f"Chargement du corpus depuis '{test_filename}'...")
            self.corpus = Corpus.load_pickle(test_filename)
            self.update_all_displays()
            self.log_test(f"Chargement terminé. (Documents actuels: {self.corpus.ndoc})")
            
            # 4. Vérification
            if self.corpus.ndoc == original_doc_count:
                self.log_test("✅ SUCCÈS: Le nombre de documents correspond.")
                self.log_test("Toute la chaîne de traitement est opérationnelle.")
            else:
                self.log_test(f"❌ ÉCHEC: Le nombre de documents ne correspond pas (Attendu: {original_doc_count}, Obtenu: {self.corpus.ndoc}).")
        
        except Exception as e:
            self.log_test(f"❌ ERREUR FATALE pendant le test: {e}")
            
        finally:
            # 5. Nettoyage
            if os.path.exists(test_filename):
                os.remove(test_filename)
                self.log_test(f"Fichier de test '{test_filename}' supprimé.")

    def load_sample_data(self):
        """Charge des données fictives pour la démonstration."""
        
        # Noms et textes fictifs
        auteurs = ["Alice Dupont", "Bob Martin", "Claire Durand", "David Petit"]
        textes = [
            "L'intelligence artificielle transforme notre monde.",
            "Le machine learning est un sous-domaine de l'IA.",
            "Python est le langage de prédilection pour la data science.",
            "Visualiser les données est crucial pour comprendre les tendances.",
            "Le traitement du langage naturel (NLP) fait des progrès rapides.",
            "Les réseaux de neurones sont inspirés du cerveau humain."
        ]
        titres = [
            "Révolution de l'IA", "Avenir du ML", "Python en 2025", 
            "Dataviz", "Progrès du NLP", "Deep Learning"
        ]
        
        for i in range(15):
            auteur = random.choice(auteurs)
            titre = f"{random.choice(titres)} Vol. {i+1}"
            texte = " ".join(random.sample(textes, 3))
            date = datetime.now() - pd.to_timedelta(random.randint(1, 365), 'd')
            url = f"http://example.com/doc/{i+1}"
            
            self.corpus.add_doc(Document(titre, auteur, date, url, texte))

# === AJOUT/COMPLÉTION ===
# Bloc d'exécution principal pour lancer l'application

if __name__ == "__main__":
    root = tk.Tk()
    app = CorpusGUI(root)
    root.mainloop()