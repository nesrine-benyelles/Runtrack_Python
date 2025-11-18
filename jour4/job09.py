
note1 = float(input("Entrez la note 1 : "))
note2 = float(input("Entrez la note 2 : "))
note3 = float(input("Entrez la note 3 : "))
def moyenne(note1, note2, note3):
    return (note1 + note2 + note3) / 3
moyenne_generale=moyenne(note1, note2, note3)
if moyenne_generale >= 15 and moyenne_generale <= 20:
    print("Trés bon élève")
elif moyenne_generale >= 11 and moyenne_generale <= 14:
    print("Bon élève")
elif moyenne_generale >=8 and moyenne_generale <= 10:
    print("Elève moyen")
elif moyenne_generale >=0 and moyenne_generale <= 7:
    print("Elève devant faire des efforts")

    