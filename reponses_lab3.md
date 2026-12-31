# LAB 3 - Blockchain / preuve de travail

## Exercice 1

Une execution de difficulté 2 a donné :

| Bloc | nonce | Temps (s) | Hash |
|---|---:|---:|---|
| 1 | 363 | 0.003415 | `00e66c8deff75e90050eaf02e2ded52f0f815284a9dddc1a4c70665638a944d0` |
| 2 | 238 | 0.004524 | `000416acee1bd8ab7fdbcfbfcf95c98e88de97c37ac6d416eaa251353651e586` |
| 3 | 12 | 0.000140 | `008d5cb882eb745c10893e49b444cf4424933a5e37cce1d88b687764e1e46c31` |

Temps moyen : 0.002693 s. Chaîne valide : `True`.

Une execution de difficulté 3 a donné :

| Bloc | nonce | Temps (s) | Hash |
|---|---:|---:|---|
| 1 | 4778 | 0.153429 | `000a33e0a0efd49498c398d184e461eec1e443ff01e4187dd64cfbc94aec6e35` |
| 2 | 2301 | 0.032176 | `0001e2ad416d03645554f7469a54ecf7ce32f1e4c99e7cb9faafc829fd1475ab` |
| 3 | 8998 | 0.175298 | `0009b9a17966ecc420e47dd52799f48723a8bb4a36fe98681a564445820e62b6` |

Temps moyen : 0.120301 s. Les trois hash commencent par `000`.

### Trois executions avec difficulté 2

| Execution | Temps moyen (s) |
|---|---:|
| 1 | 0.002282 |
| 2 | 0.004252 |
| 3 | 0.002231 |

Moyenne : 0.002922 s.

### Trois executions avec difficulté 3

| Execution | Temps moyen (s) |
|---|---:|
| 1 | 0.037689 |
| 2 | 0.080373 |
| 3 | 0.023357 |

Moyenne : 0.047140 s.

### Trois executions avec difficulté 4

| Execution | Temps moyen (s) |
|---|---:|
| 1 | 0.408866 |
| 2 | 0.561896 |
| 3 | 0.949627 |

Moyenne : 0.640130 s.

Graphique : `temps_moyen_mining.png`. La difficulté augmente beaucoup le temps moyen attendu. Le temps n'est pas strictement croissant à chaque bloc parce que la recherche du nonce est aléatoire : certaines executions trouvent rapidement un nonce, d'autres nécessitent davantage d'essais.

Pour d zéros hexadécimaux, P = 16^-d = 2^-4d. Le nombre moyen d'essais est son inverse :

- d=2 : P=1/256 ; 256 essais
- d=3 : P=1/4096 ; 4096 essais
- d=4 : P=1/65536 ; 65536 essais

Modifier la transaction du bloc 1 rend `checkChainValid()` fausse. La transaction fait partie des données calculées dans `calculateHash()`, donc le hash enregistré n'est plus égal au hash recalculé. Le bloc suivant référence aussi l'ancien hash.

## Exercice 2

- Premier caractère 0 : P=1/16.
- Deux premiers caractères `00` : P=1/256.
- Trois premiers caractères `000` : P=1/4096.
- Formule générale : P(n)=16^-n.
- 500000 essais/s avec difficulté 4 : 65536/500000 = 0.131072 s en moyenne.

Graphique : `probabilite_hash.png`.

## Exercice 3

- Modification du bloc 2 : les blocs 2, 3 et 4 sont recalculés, ou plus précisément blocs 2, 3 et 4 dans une chaîne à 5 blocs (les blocs après le bloc modifié). Pour dire les blocs suivants après index 2 : 3, 4 et 5. Temps à 2 s/bloc : 6 s.
- Blockchain de 100 blocs modifiée au bloc 25 : 75 blocs, du numéro 25 au 99, sont recalculés. Temps : 75*10=750 s.

## Exercice 4

- Divisible par 5 : nonce=4, hash=40, 5 essais.
- Divisible par 7 : nonce=6, hash=42, 7 essais.

## Exercice 5

Chaîne originale :

| Bloc | previousHash | Hash | Divisible par 4 |
|---|---:|---:|---|
| 1 | 0 | 18 | Non |
| 2 | 18 | 47 | Non |
| 3 | 47 | 69 | Non |
| 4 | 69 | 7 | Non |
| 5 | 7 | 27 | Non |

Après transaction du bloc 3 = 40 :

| Bloc | previousHash | Nouveau hash |
|---|---:|---:|
| 3 | 47 | 91 |
| 4 | 91 | 29 |
| 5 | 29 | 49 |

Les blocs concernés sont 3, 4 et 5. Modifier un bloc change son hash ; les liens `previousHash` des blocs suivants deviennent donc obsolètes et leurs hashes doivent être recalculés.

## Exercice 6

Résultats obtenus :

| Bloc | previousHash | nonce | hash |
|---|---:|---:|---:|
| 0 | 0 | 0 | 10 |
| 1 | 10 | 1 | 32 |
| 2 | 32 | 0 | 54 |

Soldes nets : A=5, B=-5, C=0.

Un solde négatif indique seulement que les sorties dépassent les entrées dans les transactions fournies ; le programme ne vérifie aucune autorisation ni aucun solde initial.

La chaîne est valide avant modification et invalide après la modification du montant du bloc 1. Après modification, il faut recalculer le nonce et le hash du bloc 1, mettre à jour le `previousHash` du bloc 2, recalculer son nonce/hash, puis faire de même pour le bloc suivant.

SHA-256 diffère du hash simplifié notamment par sa taille de sortie beaucoup plus grande (256 bits), sa résistance cryptographique élevée et son caractère pratiquement impossible à inverser ou à trouver facilement une collision. Le hash simplifié est seulement une opération modulaire sur des entiers.
