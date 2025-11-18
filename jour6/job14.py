def my_long_word(min_length, sentence):
    # Retirer la ponctuation simple
    for punct in ",.;:!?":
        sentence = sentence.replace(punct, "")
    
    words = sentence.split()
    long_words = []

    for word in words:
        # Compter la longueur du mot **sans utiliser len()**
        count = 0
        for _ in word:
            count += 1
        
        if count > min_length:
            long_words.append(word)

    return " ".join(long_words)


# Exemple d'utilisation
phrase = "La peur est le chemin vers le côté obscur, la peur mène à la colère, la colère mène à la haine, la haine mène à la souffrance"
print(my_long_word(3, phrase))
