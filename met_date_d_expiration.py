from pykeepass import PyKeePass
from datetime import datetime, timezone

# =====================
# CONFIGURATION
# =====================
chemin_db = r'C:\Users\db.kdbx'  # mettre le chemin complet
mot_de_passe = 'password123'
nom_groupe_cible = "Archives"                     # nom exact du dossier à traiter

kp = PyKeePass(chemin_db, password=mot_de_passe)
now_aware = datetime.now(timezone.utc)

# Fonction récursive pour trouver un groupe par nom dans tous les sous-groupes
def find_group_recursive(root_group, target_name):
    if root_group.name == target_name:
        return root_group
    for subgroup in root_group.subgroups:
        result = find_group_recursive(subgroup, target_name)
        if result:
            return result
    return None

# Fonction récursive pour expirer toutes les entrées
def expire_entries(group):
    for entry in group.entries:
        entry.expires = True
        entry.expiry_time = now_aware
        # Forcer l’écriture dans le XML interne
        entry._kp = kp
        print(f"Entrée expirée : {entry.title}")
    for subgroup in group.subgroups:
        expire_entries(subgroup)

# Chercher le groupe cible depuis la racine
dossier_archive = find_group_recursive(kp.root_group, nom_groupe_cible)
if not dossier_archive:
    print(f"Dossier '{nom_groupe_cible}' non trouvé !")
    exit(1)

expire_entries(dossier_archive)
kp.save()
print(f"Toutes les entrées du dossier '{nom_groupe_cible}' et de ses sous-groupes ont été expirées.")
