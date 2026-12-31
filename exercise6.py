def calculate_hash(index, transactions, previousHash, nonce):
    total = sum(t['Amount'] for t in transactions)
    return (index + total + previousHash + nonce) % 100


def mine_block(index, transactions, previousHash):
    nonce = 0
    while True:
        value = calculate_hash(index, transactions, previousHash, nonce)
        if value % 2 == 0:
            return nonce, value
        nonce += 1


def calculate_balances(blockchain):
    balances = {}
    for block in blockchain:
        for t in block['transactions']:
            sender, receiver, amount = t['Sender'], t['Receiver'], t['Amount']
            balances[sender] = balances.get(sender, 0) - amount
            balances[receiver] = balances.get(receiver, 0) + amount
    return balances


def is_chain_valid(blockchain):
    for i, block in enumerate(blockchain):
        expected_previous = 0 if i == 0 else blockchain[i - 1]['hash']
        expected_hash = calculate_hash(block['index'], block['transactions'],
                                       block['previousHash'], block['nonce'])
        if (block['previousHash'] != expected_previous or
                block['hash'] != expected_hash or block['hash'] % 2 != 0):
            return False
    return True


def main():
    blockchain = []
    data = [
        [{'Sender': 'A', 'Receiver': 'B', 'Amount': 10}],
        [{'Sender': 'B', 'Receiver': 'C', 'Amount': 15},
         {'Sender': 'A', 'Receiver': 'C', 'Amount': 5}],
        [{'Sender': 'C', 'Receiver': 'A', 'Amount': 20}],
    ]
    for index, transactions in enumerate(data):
        previous = 0 if index == 0 else blockchain[-1]['hash']
        nonce, value = mine_block(index, transactions, previous)
        blockchain.append({'index': index, 'transactions': transactions,
                           'previousHash': previous, 'nonce': nonce,
                           'hash': value})
        print(f"Bloc {index} : previousHash={previous}, "
              f"nonce={nonce}, hash={value}")

    print('Soldes nets :', calculate_balances(blockchain))
    print('Chaîne valide avant modification :', is_chain_valid(blockchain))

    blockchain[1]['transactions'][0]['Amount'] = 25
    print('Chaîne valide après modification :', is_chain_valid(blockchain))


if __name__ == '__main__':
    main()
