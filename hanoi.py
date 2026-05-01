from hanoi_vision import *

v = Visualisation_hanoi([[5, 4, 3, 2, 1],[],[]])
hanoi = [[5, 4, 3, 2, 1],[],[]]

def bouge(x,y):
    if hanoi[y] != []:
        if hanoi[x][-1] > hanoi[y][-1]:
            print('tu ne peux pas placer un disque sur un autre disque plus petit que celui-ci')
            return None
    if hanoi[x] == []:
        print("tu ne peux pas déplacer un disque qui n'existe pas")
        return None
    hanoi[y].append(hanoi[x].pop())
    v.mise_a_jour(hanoi)
    

def deplace2pions(depart, arrivee, intermediaire):
    bouge(depart, intermediaire)
    bouge(depart, arrivee)
    bouge(intermediaire, arrivee)


def deplaceNpions(n, depart, arrivee, intermediaire):
    if n==2:
        deplace2pions(depart, arrivee, intermediaire)
    else:
        deplaceNpions(n-1, depart, intermediaire, arrivee)
        bouge(depart, arrivee)
        deplaceNpions(n-1, intermediaire, arrivee, depart)

deplaceNpions(5, 0, 2, 1)