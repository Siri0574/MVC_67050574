from models.Ballot import Ballot

class VotingController:
    def __init__(self, election_manager, voting_view, election_result_view):
        self.manager = election_manager
        self.voting_view = voting_view
        self.result_view = election_result_view

    def viewCandidate(self):
        self.voting_view.displayCandidates(self.manager.candidates)

    def voteRank(self, voterId: int, rank1: str, rank2: str, rank3: str):
        if not self.manager.is_open:
            self.voting_view.showMessage("ระบบปิดรับคะแนนแล้ว ไม่สามารถลงคะแนนได้")
            return False

        if len({rank1, rank2, rank3}) < 3:
            self.voting_view.showMessage("ปฏิเสธ: ผู้สมัครในบัตรต้องแตกต่างกัน")
            return False

        voter = next((v for v in self.manager.voters if v.id == voterId), None)
        if not voter:
            self.voting_view.showMessage(f"ปฏิเสธ: ไม่พบข้อมูลผู้มีสิทธิ์ลงคะแนน ID {voterId}")
            return False

        if voter.status:
            self.voting_view.showMessage("ปฏิเสธ: ผู้มีสิทธิ์ลงคะแนนไปแล้ว หรือไม่มีสิทธิ์")
            return False

        new_ballot_id = len(self.manager.ballots) + 1
        new_ballot = Ballot(
            ballot_id=new_ballot_id,
            voter_id=voterId,
            rank1=rank1,
            rank2=rank2,
            rank3=rank3,
            status="VALID"
        )

        self.manager.ballots.append(new_ballot)
        voter.status = True
        self.voting_view.showMessage("รับบัตรสำเร็จ")
        return True

    def viewResult(self):
        groups = self.manager.detect_duplicate()
        self.result_view.displayAuditDashboard(self.manager, groups)

    def viewFinalResult(self):
        self.result_view.displayFinalResult(self.manager)