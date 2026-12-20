import re

# Une expresson régulière est une chaîne qui décrit une règle de syntaxe.
# On l'utilise souvent pour rechercher, extraire ou remplacer du texte qui corrspond
# à un motif(régle).
s1 = 'python alex python alex python alex'

# re.match cherche seulement au début de la chaîne.
# s1 commence par python: ça marche.
# span() donne la position.
# group() donne le texte trouvé.
result = re.match('python', s1)
print(result)
print(result.span())
print(result.group())