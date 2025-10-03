import tkinter as tk

from tkinter import messagebox

from contactManager import contactManager, contact

from typing import Optional

manager = contactManager.loadJson("contacts.json")

# Fonctions

def validate_input(P):
    try:
        if P == "" or P == ".":
            return True
        int(P)
        return True
    except ValueError:
        return False
    

def refresh():
    listbox.delete(0, tk.END)
    for c in manager.list():
        mail = c.mail 
        adresse = c.adresse 

        if mail == None or adresse == None: 
            listbox.insert(tk.END, f"{c.nom} → {c.numero}")
            
        elif mail == None:
            listbox.insert(tk.END, f"{c.nom} → {c.numero} → {Optional[adresse]}")
            
        elif adresse == None:
            listbox.insert(tk.END, f"{c.nom} → {c.numero} → {mail} ")
           
        else:
                listbox.insert(tk.END, f"{c.nom} → {c.numero} → {mail} → {adresse}")
             

def addContact():
    nom = entryNom.get().strip()
    numero = entryNumero.get().strip()
    mail = entryMail.get().strip()
    adresse = entryAdresse.get().strip()

    if not numero or not nom:
        messagebox.showinfo('erreur', 'Nom et Numéro requis bien vouloir reesayer.')
        return

    if manager.has(nom):
        messagebox.showwarning('erreur', 'Ce nom existe deja dans le gestionnaire de contacts')
        return
    if not mail:
        manager.add(contact(nom, numero,  adresse))
    elif not adresse:
        manager.add(contact(nom, numero,  mail))       
    elif not mail and not adresse:
        manager.add(contact(nom, numero))     
    else : 
        manager.add(contact(nom, numero, mail, adresse))
    

    manager.saveJson("contacts.json")
    refresh()
    entryNom.delete(0, tk.END)
    entryNumero.delete(0, tk.END)
    entryMail.delete(0, tk.END)
    entryAdresse.delete(0, tk.END)

def deleteContact():
    selection = listbox.curselection()
    if not selection:
        messagebox.showerror("erreur" ,"veuillez selectionner un contact à supprimer")
    contactToDelete = listbox.get(selection[0])
    nom = contactToDelete.split("→")[0].strip()
    manager.remove(nom)
    manager.saveJson('contacts.json')
    refresh()

def modifierContact():
    selection = listbox.curselection()
    if not selection:
        messagebox.showerror("erreur" ,"veuillez selectionner un contact à modifier")
        return
    
    contactToModify = listbox.get(selection[0])
    nom = contactToModify.split("→")[0].strip()

    newNumber = entryNumero.get().strip()
    newMail = entryMail.get().strip()
    newAdress = entryAdresse.get().strip()

    if not newNumber and not newMail and not newAdress:
         messagebox.showwarning("Erreur", "Entrez une info pour modifier le contact.")
         return
    manager.update(nom, numero = newNumber, mail=newMail, adresse = newAdress)
    manager.saveJson('contacts.json')
    refresh()

# ------------ Fenetre ----------->

window = tk.Tk()
window.title('contact manager')
window.geometry("600x400")

#formulaire

frameForm = tk.Frame(window)
frameForm.pack(pady=10)

# ----- entry et label ------->

#Nom 
tk.Label(frameForm, text="nom: ").grid(row=0, column=0)
entryNom = tk.Entry(frameForm)
entryNom.grid(row=0, column=1, columnspan=5, padx=5)

#numero

vCmd = (frameForm.register(validate_input), '%P')
tk.Label(frameForm, text="numéro: ").grid(row=1, column=0)
entryNumero = tk.Entry(frameForm,validate="key", validatecommand=vCmd)
entryNumero.grid(row=1, column=1, columnspan=5, padx=5)

#mail
tk.Label(frameForm, text="mail: ").grid(row=2, column=0)
entryMail = tk.Entry(frameForm)
entryMail.grid(row=2, column=1, columnspan=5, padx=5)


#adresse
tk.Label(frameForm, text="adresse: ").grid(row=3, column=0)
entryAdresse = tk.Entry(frameForm)
entryAdresse.grid(row=3, column=1, columnspan=5, padx=5)

# boutons

frameBtn = tk.Frame(window)
frameBtn.pack(pady=10)

tk.Button(frameBtn, text="Ajouter", command=addContact).grid(row=0, column=0, padx=5)
tk.Button(frameBtn, text="Modifier", command=modifierContact).grid(row=0, column=1, padx=5)
tk.Button(frameBtn, text="Supprimer", command=deleteContact).grid(row=0, column=2, padx=5)

# listes des contacts

listbox = tk.Listbox(window, width=50, height=10)
listbox.pack(pady=10,fill=tk.BOTH, expand=True)

#charger les contacts au demarrage
refresh()

window.mainloop()

