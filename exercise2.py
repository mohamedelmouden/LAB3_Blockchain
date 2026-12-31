import math
import matplotlib.pyplot as plt


probabilities = []
for difficulty in range(1, 13):
    probability = (1 / 16) ** difficulty
    probabilities.append(probability)
    print(f"n={difficulty}: P={probability:.12e}, essais moyens={1/probability:.0f}")

print(f"d=2: P=1/256={1/256:.6f}, essais moyens=256")
print(f"d=3: P=1/4096={1/4096:.9f}, essais moyens=4096")
print(f"d=4: P=1/65536={1/65536:.12f}, essais moyens=65536")
print(f"d=4, 500000 essais/s: temps moyen={65536/500000:.6f} s")

plt.figure(figsize=(8, 5))
plt.plot(range(1, 13), probabilities, marker='o')
plt.xlabel('Nombre de zéros (difficulté)')
plt.ylabel('Probabilité')
plt.title('Probabilité de trouver un hash valide')
plt.yscale('log')
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('probabilite_hash.png', dpi=200)
print("Graphique enregistré: probabilite_hash.png")
