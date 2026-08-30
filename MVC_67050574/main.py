import json
import os

from models.Candidate import Candidate
from models.Voter import Voter
from models.Ballot import Ballot
from models.PatternGroup import PatternGroup
from models.ElectionManager import ElectionManager

from controllers.VotingController import VotingController
from controllers.ElectionAdminController import ElectionAdminController

from views.VotingView import VotingView
from views.AdminDashboardView import AdminDashboardView
from views.GroupReviewView import GroupReviewView
from views.ElctionResultView import ElectionResultView


def main():
    seed_file = "seed_data.json"
    if not os.path.exists(seed_file):
        print(f"Error: ไม่พบไฟล์ {seed_file}")
        return

    with open(seed_file, "r", encoding="utf-8") as f:
        data = json.load(f)

    candidates = [Candidate(c["id"], c["name"]) for c in data.get("candidates", [])]
    voters = [Voter(voter_id=i) for i in range(1, 6)]

    manager = ElectionManager(candidates=candidates, voters=voters, ballots=[])

    voting_view = VotingView()
    admin_dashboard_view = AdminDashboardView()
    group_review_view = GroupReviewView()
    election_result_view = ElectionResultView()

    voting_controller = VotingController(manager, voting_view, election_result_view)
    admin_controller = ElectionAdminController(manager, admin_dashboard_view, group_review_view)

    voting_controller.voteRank(voterId=1, rank1="C01", rank2="C02", rank3="C03")
    voting_controller.voteRank(voterId=2, rank1="C01", rank2="C02", rank3="C03")
    voting_controller.voteRank(voterId=3, rank1="C02", rank2="C03", rank3="C04")  

    print("=== เริ่มการทดสอบโปรแกรมตามกรณี T1-T6 ===")

    print("\n--- T1: V04 ลงคะแนน C01 > C02 > C03 ---")
    voting_controller.voteRank(voterId=4, rank1="C01", rank2="C02", rank3="C03")

    print("\n--- T2: V04 พยายามลงคะแนนซ้ำ (C04 > C05 > C01) ---")
    voting_controller.voteRank(voterId=4, rank1="C04", rank2="C05", rank3="C01")

    print("\n--- T3: V05 พยายามลงคะแนนผู้สมัครซ้ำในบัตร (C04 > C04 > C02) ---")
    voting_controller.voteRank(voterId=5, rank1="C04", rank2="C04", rank3="C02")

    print("\n--- T4: V05 ลงคะแนนถูกกฎ (C04 > C05 > C01) ---")
    voting_controller.voteRank(voterId=5, rank1="C04", rank2="C05", rank3="C01")

    print("\n--- T5: เจ้าหน้าที่ปิดรับคะแนน ---")
    admin_controller.closeVote()
    voting_controller.viewResult()

    print("\n--- T6: เจ้าหน้าที่รับรองกลุ่ม C01 > C02 > C03 ---")
    admin_controller.approveGroup("C01-C02-C03")
    voting_controller.viewFinalResult()


if __name__ == "__main__":
    main()