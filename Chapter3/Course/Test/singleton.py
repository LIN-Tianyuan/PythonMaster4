import tools

s1 = tools.str_tool
s2 = tools.str_tool

print(s1)
print(s2)

# Les deux adresses sont identiques: c'est le même objet.
# Parce qu'un module n'est importé qu'une seule fois.
# L'objet est créé au premier import, ensuite on réutilise toujours le même.