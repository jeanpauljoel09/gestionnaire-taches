import json
import os
import datetime

#Creer Tache
def creer_tache(titre, priorite,terminee = False):
  tache = {}
  tache["titre"] = input("Entrer le titre de la tache : ")
  tache["priorite"] = input("Entrer la priorité de la tache : ")
  tache["terminee"] = terminee
  tache["date_creation"] =  str(datetime.date.today())
  return tache

#Sauvegarder la tache
def sauvegarder(taches):
  try:
    with open("taches.json", "w") as file:
      json.dump(taches, file, indent = 4)
  except Exception as e :
    print("Erreur : impossible de sauvegarder le fichier - " + str(e))  

#charger

def charger():
  if not os.path.exists("taches.json"):
    print("Aucun fichier trouvé - liste vide")
    return []
  with open("taches.json", "r") as file:
    taches = json.load(file)
    return taches
  
#Afficher une tache
def afficher_tache(tache):
    statut = "✓ Terminée" if tache["terminee"] else "En cours"
    print("Nom : " + tache["titre"] + " | Priorité : " + tache["priorite"] + " | " + statut + " | " + tache["date_creation"])

#Afficher toutes les taches
def afficher_toutes(taches):
    for i, tache in enumerate(taches):
        print(str(i + 1) + ". ", end="")
        afficher_tache(tache)
  
    

#Actions

def marquer_terminee(taches):
  afficher_toutes(taches)
  numero = input("Selectionnez le numero de la tache : ")
  taches[int(numero) -1]["terminee"] = True

def supprimer(taches):
  afficher_toutes(taches)
  numero = input("Numéro de la tâche à supprimer : ")
  taches.pop(int(numero) - 1)

def statistiques(taches):
  total = len(taches)
  terminee = 0
  for tache in taches:
    if tache["terminee"] == True:
      terminee += 1
  non_terminee = total - terminee
  return total, terminee, non_terminee

#Affichage Menu
def menu(taches):
  while True:
    print("===== Gestionnaire de tâches =====")
    print("1. Afficher toutes les tâches")
    print("2. Ajouter une tâche")
    print("3. Marquer une tâche comme terminée")
    print("4. Supprimer une tâche")
    print("5. Statistiques")
    print("6. Quitter")
    choix = input("Choix :")
    
    if choix == "1":
      afficher_toutes(taches)
      continue
    elif choix == "2":
      tache = creer_tache("", "")
      taches.append(tache)
      print("Tâche ajoutée avec succès !")
      continue
    elif choix == "3":
      marquer_terminee(taches)
      continue
    elif choix == "4":
      supprimer(taches)
      continue
    elif choix == "5":
      total, terminee, non_terminee = statistiques(taches)
      print("Total : " + str(total))
      print("Terminées : " + str(terminee))
      print("Non terminées : " + str(non_terminee))
      continue
    elif choix == "6" :
      break
    else :
      print("Erreur : Vueillez entrez un numero entre 1 et 6 !")
    

taches = charger()
menu(taches)
sauvegarder(taches)