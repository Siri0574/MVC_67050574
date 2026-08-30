class ElectionManager:
    def __init__(self, candidates, voters, ballots=None):
        self.candidates = candidates
        self.voters = voters
        self.ballots = ballots if ballots is not None else []
        self.is_open = True

    def detect_duplicate(self):
        from models.PatternGroup import PatternGroup
        
        patterns = {}
        for ballot in self.ballots:
            key = f"{ballot.rank1}-{ballot.rank2}-{ballot.rank3}"
            if key not in patterns:
                patterns[key] = []
            patterns[key].append(ballot)

        duplicate_groups = []
        for key, ballot_list in patterns.items():
            if len(ballot_list) >= 3:
                for b in ballot_list:
                    if b.status != "ACCEPTED":
                        b.status = "PENDING"
                
                group = PatternGroup(pattern_key=key, ballots=ballot_list, status="PENDING")
                duplicate_groups.append(group)

        return duplicate_groups

    def calculate_scores(self):
        scores = {c.id: 0 for c in self.candidates}

        for ballot in self.ballots:
            if ballot.status in ["VALID", "ACCEPTED"]:
                if ballot.rank1 in scores:
                    scores[ballot.rank1] += 3
                if ballot.rank2 in scores:
                    scores[ballot.rank2] += 2
                if ballot.rank3 in scores:
                    scores[ballot.rank3] += 1

        return scores