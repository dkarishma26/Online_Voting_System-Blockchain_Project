import hashlib
import time

class Block:
    def __init__(self, index, timestamp, data, previous_hash):
        self.index = index
        self.timestamp = timestamp
        self.data = data
        self.previous_hash = previous_hash
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        block_string = f"{self.index}{self.timestamp}{self.data}{self.previous_hash}"
        return hashlib.sha256(block_string.encode()).hexdigest()

class Blockchain:
    def __init__(self):
        self.chain = [self.create_genesis_block()]
        self.votes = []
        self.voters = set()
        self.candidates =["Candidate A","Candidate B","Candidate C","Candidate D"]  # prevent duplicate voting

    def create_genesis_block(self):
        return Block(0, time.time(), "Genesis Block", "0")

    def get_latest_block(self):
        return self.chain[-1]

    def add_vote(self, voter_id, candidate):
        if voter_id in self.voters:
            return False  # voter already voted

        vote_data = {"voter": voter_id, "candidate": candidate}
        new_block = Block(len(self.chain), time.time(), vote_data, self.get_latest_block().hash)
        self.chain.append(new_block)
        self.votes.append(vote_data)
        self.voters.add(voter_id)
        return True

    def count_votes(self):
        results = {candidate: 0 for candidate in self.candidates}
        for vote in self.votes:
         results[vote["candidate"]] += 1
        return results