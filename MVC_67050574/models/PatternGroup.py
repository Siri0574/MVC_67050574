class PatternGroup:
    def __init__(self, pattern_key: str, ballots: list = None, status: str = "PENDING_REVIEW"):
        self.pattern_key = pattern_key  # เช่น "C01-C02-C03"
        self.ballots = ballots if ballots is not None else []
        self.status = status