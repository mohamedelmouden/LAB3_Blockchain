import argparse
from time import perf_counter
from statistics import mean

from blockchain import Blockchain


transactions = [
    {'Sender': 'A', 'Beneficiary': 'B', 'Amount': 15},
    {'Sender': 'B', 'Beneficiary': 'C', 'Amount': 10},
    {'Sender': 'C', 'Beneficiary': 'A', 'Amount': 5},
]


def run(difficulty):
    chain = Blockchain(difficulty)
    times = []
    for transaction in transactions:
        start = perf_counter()
        chain.ajouterBlock(transaction)
        elapsed = perf_counter() - start
        times.append(elapsed)
        block = chain.getLastBlock()
        print(f"Bloc {block.index} : nonce={block.nonce}, "
              f"temps={elapsed:.6f} s, hash={block.hash}")
    average = mean(times)
    print(f"Temps moyen : {average:.6f} s")
    print(f"Chaine valide : {chain.checkChainValid()}")
    return average, chain


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--difficulty', type=int, default=2)
    parser.add_argument('--tamper', action='store_true')
    args = parser.parse_args()
    average, chain = run(args.difficulty)

    if args.tamper:
        chain.chain[1].transaction['Amount'] = 999
        print("Chaine valide apres modification du bloc 1 :", chain.checkChainValid())
