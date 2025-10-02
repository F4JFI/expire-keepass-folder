from pykeepass import PyKeePass

# =====================
# CONFIGURATION
# =====================
chemin_db = r'C:\Users\db.kdbx'  # mettre le chemin complet
mot_de_passe = 'password123'
nom_groupe_cible = "Archives"                     # nom exact du dossier à traiter
# =====================

# Ouvrir la base KeePass
kp = PyKeePass(chemin_db, password=mot_de_passe)

# Fonction pour trouver un groupe récursivement
def find_group_recursive(root_group, target_name):
    if root_group.name == target_name:
        return root_group
    for subgroup in root_group.subgroups:
        result = find_group_recursive(subgroup, target_name)
        if result:
            return result
    return None

# Fonction pour enlever l'expiration de toutes les entrées d'un groupe et de ses sous-groupes
def remove_expiration(group):
    for entry in group.entries:
        if entry.expires:
            entry.expires = False  # désactive l’expiration
            # Ne pas toucher à expiry_time pour éviter l'erreur
            print(f"Expiration retirée : {entry.title}")
    for subgroup in group.subgroups:
        remove_expiration(subgroup)

# Trouver le groupe cible
dossier_archive = find_group_recursive(kp.root_group, nom_groupe_cible)
if not dossier_archive:
    print(f"Dossier '{nom_groupe_cible}' non trouvé !")
    exit(1)

# Retirer l'expiration de toutes les entrées
remove_expiration(dossier_archive)

# Sauvegarder les modifications
kp.save()
print(f"Toutes les expirations du dossier '{nom_groupe_cible}' et de ses sous-groupes ont été retirées.")