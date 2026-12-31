blocks = [
    {'index': 1, 'transaction': 15, 'previousHash': 0, 'nonce': 2},
    {'index': 2, 'transaction': 22, 'previousHash': None, 'nonce': 5},
    {'index': 3, 'transaction': 18, 'previousHash': None, 'nonce': 1},
    {'index': 4, 'transaction': 30, 'previousHash': None, 'nonce': 4},
    {'index': 5, 'transaction': 12, 'previousHash': None, 'nonce': 3},
]


def calculate_hash(block):
    return (block['index'] + block['transaction']
            + block['previousHash'] + block['nonce']) % 100


print("Chaîne originale:")
for i, block in enumerate(blocks):
    if i > 0:
        block['previousHash'] = blocks[i - 1]['hash']
    block['hash'] = calculate_hash(block)
    print(f"Bloc {block['index']}: previousHash={block['previousHash']}, "
          f"hash={block['hash']}, divisible par 4="
          f"{block['hash'] % 4 == 0}")

print("\nBloc 3 modifié:")
blocks[2]['transaction'] = 40
for i in range(2, len(blocks)):
    if i > 0:
        blocks[i]['previousHash'] = blocks[i - 1]['hash']
    blocks[i]['hash'] = calculate_hash(blocks[i])
    print(f"Bloc {blocks[i]['index']}: previousHash={blocks[i]['previousHash']}, "
          f"hash={blocks[i]['hash']}")
