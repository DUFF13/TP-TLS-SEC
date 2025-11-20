# TP de crypto TLS-SEC -- 2025/2026

## Pré-requis : installation de pycryptodome
1) Préparez-vous un [environnement virtuel python](https://docs.python.org/3/library/venv.html) (venv) avec la commande `python -m venv /path/to/new/virtual/environment`
2) Utilisez l'environnement nouvellement créer avec la commande
`source /path/to/new/virtual/environment/bin/activate`
3) Installez le paquet [pycryptodome](https://pycryptodome.readthedocs.io/) avec la commande `pip install pycryptodome`

## Consignes générales
Quand votre nom est donné dans un challenge, donnez votre nom sans accent, avec les potentiels espaces et tirets.

Par exemple, "De Tôtô" devient "De Toto".

La casse importe peu, elle est gérée par le script python.

## Exercice 1 (sqrt)
0) Générez le challenge avec `python gen_chall.py`.
1) Résoudre le challenge pour récupérer le flag sans utiliser les fichiers `primes` et `secret.py`.

## Exercice 2 (SCA)
1) Résoudre le challenge sans utiliser le fichier `secret.py`. Pour scripter les interactions avec le challenge, l'utilisation de [`subprocess`](https://docs.python.org/3/library/subprocess.html) est recommandée :
```py
from subprocess import Popen, STDOUT, PIPE

server = Popen('python server.py', shell=True, stdin=PIPE, stdout=PIPE, stderr=STDOUT)
stdin, stdout = server.stdin, server.stdout

print(stdout.readline()) # Lire une ligne sur stdout
stdin.write(b'test\n')   # Écrire une ligne sur stdin 
stdin.flush()            # Flush stdin. Penser à finir la ligne précédemment écrite par \n.
```

## Exercice 3 (MITM)
1) Schématiser brièvement un échange de secret basé sur le protocole Diffie-Hellman.
2) Lire le challenge "Background Reading" de la [section Elliptic Curves sur cryptohack](https://cryptohack.org/challenges/ecc/) et adapter le schéma initial à l'utilisation des courbes elliptiques.
3) A l'aide du fichier `ECC.py`, procédez à une attaque Machine-In-The-Middle entre Alice et Bob pour récupérer le flag. 

## Exercice 4 (Meet-In-The-Middle)
1) Pour quelle raison le DES et Triple-DES ont été utilisés mais pas le Double-DES ?
2) Lire le procéder de génération du challenge (`gen_chall.py`). On remarquera que des clefs particulièrement courtes sont utilisées. Là où cette réutilisation paraît absurde dans notre cas, il est intéressant de noter que l'entropie est coûteuse pour le matériel. Des cryptosystèmes ont alors pour but de minimiser l'entropie nécessaire pour leur bonne sécurité. Une réutilisation de l'entropie peut aussi être faite, bien que parfois dangereuse.
3) Donner la complexité d'une attaque par brute-force classique et la complexité d'une attaque par brute-force avec le compromis temps/mémoire du Meet-In-The-Middle.
4) Après avoir générer le challenge avec `python gen_chall.py`, récupérez à l'aide d'un script l'ensemble des clefs possibles pour le challenge donné.
