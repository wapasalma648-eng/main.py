import json

# Simulation de la lecture du texte d'un CV (Phase 2 terminée)
cv_text_exemple = """
Jean Dupont. Diplôme : Bac+3 en Ressources Humaines. 
Compétences : LinkedIn, Excel, Sourcing. 
Langues : Français et Anglais. Expérience dans le secteur Automobile.
"""

# 1. Charger les critères depuis ton fichier JSON
with open('criteria.json', 'r') as f:
    criteria = json.load(f)

# 2. Logique de scoring
def calculate_score(text, criteria):
    score = 0
    matches = []
    
    # Vérification Formation
    for word in criteria['formation']:
        if word.lower() in text.lower():
            score += 40
            matches.append(f"Formation ({word})")
            break

    # Vérification Langues
    for lang in criteria['langues']:
        if lang.lower() in text.lower():
            score += 20
            matches.append(f"Langue ({lang})")
            break

    # Vérification Outils
    for tool in criteria['outils']:
        if tool.lower() in text.lower():
            score += 20
            matches.append(f"Outil ({tool})")
            break

    return score, matches

# 3. Affichage du résultat
final_score, details = calculate_score(cv_text_exemple, criteria)
print(f"Analyse terminée pour le candidat.")
print(f"Score : {final_score}/100")
print(f"Critères trouvés : {details}")
