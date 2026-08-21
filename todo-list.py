import json
import os
import tkinter as tk
from tkinter import messagebox

# Nome del file JSON dove salvare i dati
NOME_FILE = "mansioni.json"

# --- GESTIONE PERSISTENZA DATI (JSON) ---
def carica_attivita():
    """Carica le attività dal file JSON se esiste, altrimenti restituisce una lista vuota."""
    if os.path.exists(NOME_FILE):
        try:
            with open(NOME_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except json.JSONDecodeError:
            return []
    return []

def salva_attivita(attivita):
    """Salva la lista delle attività nel file JSON."""
    with open(NOME_FILE, "w", encoding="utf-8") as f:
        json.dump(attivita, f, indent=4, ensure_ascii=False)

# --- FUNZIONI DI LOGICA E INTERFACCIA ---
def aggiorna_lista_visiva():
    """Ricarica la Listbox visiva leggendo i dati dalla memoria."""
    listbox.delete(0, tk.END)
    for i, item in enumerate(lista_attivita):
        stato = "✔ " if item["completata"] else "☐ "
        listbox.insert(tk.END, f"{stato} {item['testo']}")
        # Se completata, evidenziamo in grigio chiaro
        if item["completata"]:
            listbox.itemconfig(i, fg="gray")

def aggiungi_attivita():
    """Aggiunge una nuova attività inserita nell'Entry."""
    testo = entry_attivita.get().strip()
    if not testo:
        messagebox.showwarning("Attenzione", "Inserisci prima un testo per l'attività!")
        return

    nuova_attivita = {"testo": testo, "completata": False}
    lista_attivita.append(nuova_attivita)
    salva_attivita(lista_attivita)
    aggiorna_lista_visiva()
    entry_attivita.delete(0, tk.END)

def segna_completata():
    """Cambia lo stato dell'attività selezionata da non completata a completata (e viceversa)."""
    try:
        indice = listbox.curselection()[0]
        lista_attivita[indice]["completata"] = not lista_attivita[indice]["completata"]
        salva_attivita(lista_attivita)
        aggiorna_lista_visiva()
    except IndexError:
        messagebox.showwarning("Attenzione", "Seleziona un'attività dalla lista!")

def elimina_attivita():
    """Rimuove l'attività selezionata."""
    try:
        indice = listbox.curselection()[0]
        del lista_attivita[indice]
        salva_attivita(lista_attivita)
        aggiorna_lista_visiva()
    except IndexError:
        messagebox.showwarning("Attenzione", "Seleziona un'attività da eliminare!")

# --- INIZIALIZZAZIONE DATI ---
lista_attivita = carica_attivita()

# --- CONFIGURAZIONE INTERFACCIA GRAFICA ---
root = tk.Tk()
root.title("Gestore Attività (To-Do List)")
root.geometry("450x480")
root.resizable(False, False)

# Titolo
lbl_titolo = tk.Label(root, text="📋 La Mia To-Do List", font=("Arial", 16, "bold"))
lbl_titolo.pack(pady=10)

# Frame Input (Casella di testo + Pulsante Aggiungi)
frame_input = tk.Frame(root)
frame_input.pack(pady=10, padx=20, fill="x")

entry_attivita = tk.Entry(frame_input, font=("Arial", 11))
entry_attivita.pack(side="left", fill="x", expand=True, padx=(0, 5))

btn_aggiungi = tk.Button(
    frame_input, 
    text="Aggiungi", 
    command=aggiungi_attivita, 
    bg="#2e7d32", 
    fg="white", 
    font=("Arial", 10, "bold")
)
btn_aggiungi.pack(side="right")

# Listbox con Scrollbar per visualizzare i task
frame_lista = tk.Frame(root)
frame_lista.pack(pady=10, padx=20, fill="both", expand=True)

scrollbar = tk.Scrollbar(frame_lista)
scrollbar.pack(side="right", fill="y")

listbox = tk.Listbox(
    frame_lista, 
    font=("Arial", 11), 
    selectmode=tk.SINGLE, 
    yscrollcommand=scrollbar.set,
    activestyle="none"
)
listbox.pack(side="left", fill="both", expand=True)
scrollbar.config(command=listbox.yview)

# Frame Pulsanti di Azione (Completa / Elimina)
frame_azioni = tk.Frame(root)
frame_azioni.pack(pady=15)

btn_completa = tk.Button(
    frame_azioni, 
    text="✔ Segna/Sblocca", 
    command=segna_completata, 
    font=("Arial", 10),
    padx=10
)
btn_completa.pack(side="left", padx=5)

btn_elimina = tk.Button(
    frame_azioni, 
    text="🗑 Elimina", 
    command=elimina_attivita, 
    bg="#c62828", 
    fg="white", 
    font=("Arial", 10, "bold"),
    padx=10
)
btn_elimina.pack(side="left", padx=5)

# Carichiamo visivamente i dati all'avvio
aggiorna_lista_visiva()

# Avvio applicazione
root.mainloop()