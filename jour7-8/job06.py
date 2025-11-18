def arrondir_notes(liste_notes):
    notes_arrondis=[]
    for i in liste_notes: 
         if i < 40:
            notes_arrondis.append(i)
         else:
             prochain_multiple = ((i // 5) + 1) * 5
             if prochain_multiple - i <3:
                 notes_arrondis.append(prochain_multiple)
             else :
                 notes_arrondis.append(i)
    return notes_arrondis

print(arrondir_notes([84,29,57,99,38,77]))
        