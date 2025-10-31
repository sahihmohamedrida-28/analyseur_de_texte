import string

def nettoyer_texte(texte):
    for ch in ",;:!?":
        texte = texte.replace(ch, " ")
    return texte

def mots_texte(texte):
    texte_nettoye = nettoyer_texte(texte)
    return texte_nettoye.lower().split()

def frequences_mots_texte(texte):
    mots = mots_texte(texte)
    freq = {}
    for mot in mots:
        freq[mot] = freq.get(mot, 0) + 1
    return freq

def longueur_moyenne_mots(texte):
    mots = mots_texte(texte)
    if not mots:
        return 0
    return sum(len(m) for m in mots) / len(mots)

def mots_plus_moins_utilises(texte):
    freq = frequences_mots_texte(texte)
    max_occ = max(freq.values())
    min_occ = min(freq.values())
    plus = [mot for mot, occ in freq.items() if occ == max_occ]
    moins = [mot for mot, occ in freq.items() if occ == min_occ]
    return plus, moins

def detecter_palindromes(texte):
    mots = mots_texte(texte)
    return [m for m in mots if m == m[::-1] ]

def nombre_phrases(texte):
    phrases = [p.strip() for p in texte.replace('!', '.').replace('?', '.').split('.') if p.strip()]
    return len(phrases)

def longueur_moyenne_phrases(texte):
    phrases = [p.strip() for p in texte.replace('!', '.').replace('?', '.').split('.') if p.strip()]
    if not phrases:
        return 0
    return sum(len(p.split()) for p in phrases) / len(phrases)

def ponctuations_utilisees(texte):
    return set(ch for ch in texte if ch in ".!?,;:")

def stats_majuscules_minuscules(texte):
    mots = nettoyer_texte(texte).split()
    mots_minuscules = sum(1 for m in mots if m.islower())
    mots_majuscules = sum(1 for m in mots if m.isupper())
    return mots_minuscules, mots_majuscules

def phrase_plus_longue(texte):
    phrases = [p.strip() for p in texte.replace('!', '.').replace('?', '.').split('.') if p.strip()]
    if not phrases:
        return ""
    return max(phrases, key=lambda p: len(p.split()))

def top10_mots_texte(texte):
    freq = frequences_mots_texte(texte)
    return sorted(freq.items(), key=lambda x: x[1], reverse=True)[:10]

def diversite_vocabulaire(texte):
    mots = mots_texte(texte)
    if not mots:
        return 0
    return len(set(mots)) / len(mots)



texte = input("Entrez le texte à analyser(ne sautez pas la ligne):\n")

# Analyse lexicale
print("Nombre total de mots :", len(mots_texte(texte)))
print("Fréquence des mots :", frequences_mots_texte(texte))
print("Longueur moyenne des mots :", longueur_moyenne_mots(texte))
plus, moins = mots_plus_moins_utilises(texte)
print("Mots les plus utilisés :", plus)
print("Mots les moins utilisés :", moins)
print("Palindromes :", detecter_palindromes(texte))

#Analyse grammaticale
print("Nombre de phrases :", nombre_phrases(texte))
print("Longueur moyenne des phrases :", longueur_moyenne_phrases(texte))
print("Ponctuations utilisées :", ponctuations_utilisees(texte))
m_minus, m_maj = stats_majuscules_minuscules(texte)
print("Mots minuscules :", m_minus, "Mots majuscules :", m_maj)

# Rapports
print("Top 10 des mots :", top10_mots_texte(texte))
print("Phrase la plus longue :", phrase_plus_longue(texte))
print("Diversité du vocabulaire :", diversite_vocabulaire(texte))
