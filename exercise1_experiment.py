import sys
from time import perf_counter
from statistics import mean

import matplotlib.pyplot as plt

from blockchain import Blockchain


transactions = [
    {'Sender': 'A', 'Beneficiary': 'B', 'Amount': 15},
    {'Sender': 'B', 'Beneficiary': 'C', 'Amount': 10},
    {'Sender': 'C', 'Beneficiary': 'A', 'Amount': 5},
]


def run_once(difficulty):
    chain = Blockchain(difficulty)
    times = []
    hashes = []
    nonces = []
    for transaction in transactions:
        start = perf_counter()
        chain.ajouterBlock(transaction)
        elapsed = perf_counter() - start
        block = chain.getLastBlock()
        times.append(elapsed)
        hashes.append(block.hash)
        nonces.append(block.nonce)
    return mean(times), times, nonces, hashes, chain.checkChainValid()


def main():
    difficulties = [2, 3]
    if len(sys.argv) > 1 and sys.argv[1] == '--with4':
        difficulties.append(4)

    results = {}
    for difficulty in difficulties:
        run_means = []
        print(f"\nDifficulty {difficulty}")
        for run_number in range(1, 4):
            average, times, nonces, hashes, valid = run_once(difficulty)
            run_means.append(average)
            print(f"Execution {run_number}: moyenne={average:.6f} s")
            for index, (nonce, elapsed, block_hash) in enumerate(
                    zip(nonces, times, hashes), start=1):
                print(f"  Bloc {index}: nonce={nonce}, premiers zeros="
                      f"{block_hash[:difficulty]}, temps={elapsed:.6f} s")
            print(f"  Chaîne valide: {valid}")
        results[difficulty] = run_means
        print(f"Moyenne difficulte {difficulty}: {mean(run_means):.6f} s")

    plt.figure(figsize=(8, 5))
    plt.plot(
        list(results),
        [mean(values) for values in results.values()],
        marker='o',
    )
    plt.xlabel('Difficulté')
    plt.ylabel('Temps moyen de minage (s)')
    plt.title('Temps moyen de minage selon la difficulté')
    plt.grid(True, alpha=0.3)
    plt.xticks(list(results))
    plt.tight_layout()
    plt.savefig('temps_moyen_mining.png', dpi=200)
    print("\nGraphique enregistré: temps_moyen_mining.png")


if __name__ == '__main__':
    main()
