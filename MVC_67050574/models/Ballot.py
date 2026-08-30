class Ballot:
    def __init__(self, ballot_id: int, voter_id: int, rank1: str, rank2: str, rank3: str, status: str = "VALID"):
        self.ballot_id = ballot_id
        self.voter_id = voter_id
        self.rank1 = rank1
        self.rank2 = rank2
        self.rank3 = rank3
        self.status = status  # 'VALID', 'PENDING_REVIEW'