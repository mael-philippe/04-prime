"""
Programme pour vérifier si un nombre est premier
"""

def isprime(number):
    '''
    Vérifie si un nombre est premier
    '''
    #exclusion des nombres 0 et 1
    if number in [0,1]:
        print ("0 and 1 are not prime")
        return False
    #vérification des nombres
    for i in range (2, number, 1):
        if number % i == 0:
            print(number, "=", i ,"*", number // i, ": False")
            return False
    #démarcation des nombres premiers dans l'affichage du terminal
    print (number, ": True")
    return True

def main():
    '''
    Essaie la fonction précédente pour les nombres de 0 à 99
    '''
    #test de la fonction isprime() des nombres compris en 0 et 99
    for n in range(100):
        isprime(n)
print()


if __name__ == "__main__":
    main()
