def mine(index, transaction, previous_hash, divisor):
    for nonce in range(100):
        block_hash = (index + transaction + previous_hash + nonce) % 100
        attempts = nonce + 1
        if block_hash % divisor == 0:
            return nonce, block_hash, attempts
    raise RuntimeError("Aucune solution trouvée")


print("Condition divisible par 5:")
nonce, block_hash, attempts = mine(1, 25, 10, 5)
print(f"nonce={nonce}, hash={block_hash}, nombre d'essais={attempts}")

print("Condition divisible par 7:")
nonce, block_hash, attempts = mine(1, 25, 10, 7)
print(f"nonce={nonce}, hash={block_hash}, nombre d'essais={attempts}")
