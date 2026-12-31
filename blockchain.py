from datetime import datetime
from hashlib import sha256


class Block:
    def __init__(self, index, transaction, previousHash, difficulty):
        self.index = index
        self.transaction = transaction
        self.previousHash = previousHash
        self.difficulty = difficulty
        self.timestamp = datetime.now()
        self.nonce = 0
        self.hash = self.mineBlock()

    def __str__(self):
        return (f"index: {self.index}\n"
                f"timestamp: {self.timestamp}\n"
                f"difficulty: {self.difficulty}\n"
                f"nonce: {self.nonce}\n"
                f"transaction: {self.transaction}\n"
                f"previousHash: {self.previousHash}\n"
                f"hash: {self.hash}\n")

    def calculateHash(self):
        data = ''.join([str(self.index), str(self.timestamp),
                        str(self.nonce), str(self.transaction),
                        self.previousHash])
        return sha256(data.encode('utf-8')).hexdigest()

    def mineBlock(self):
        while not self.calculateHash().startswith('0' * self.difficulty):
            self.nonce += 1
        return self.calculateHash()


class Blockchain:
    def __init__(self, difficulty=3):
        self.index = 0
        self.difficulty = difficulty
        self.chain = [Block(0, 'Genesis Block', '0' * 64, difficulty)]

    def ajouterBlock(self, transaction):
        self.index += 1
        block = Block(self.index, transaction,
                      self.getLastBlock().hash, self.difficulty)
        self.chain.append(block)

    def getLastBlock(self):
        return self.chain[-1]

    def checkChainValid(self):
        for i in range(1, len(self.chain)):
            current = self.chain[i]
            previous = self.chain[i - 1]
            if current.hash != current.calculateHash():
                return False
            if current.previousHash != previous.hash:
                return False
            if not current.hash.startswith('0' * current.difficulty):
                return False
        return True
