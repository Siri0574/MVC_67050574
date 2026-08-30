class VotingView:
    def displayCandidates(self, candidates: list):
        print("\n--- รายชื่อผู้สมัคร ---")
        for c in candidates:
            print(f"ID: {c.id} | Name: {c.name}")

    def showMessage(self, message: str):
        print(f"[Voting Status]: {message}")