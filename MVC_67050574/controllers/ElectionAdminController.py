class ElectionAdminController:
    def __init__(self, election_manager, admin_dashboard_view, group_review_view):
        self.manager = election_manager
        self.admin_view = admin_dashboard_view
        self.group_review_view = group_review_view

    def closeVote(self):
        self.manager.is_open = False
        self.manager.detect_duplicate()

    def detectDuplicate(self):
        return self.manager.detect_duplicate()

    def approveGroup(self, pattern_key: str):
        pattern_display = pattern_key.replace("-", ">")
        
        found = False
        for ballot in self.manager.ballots:
            key = f"{ballot.rank1}-{ballot.rank2}-{ballot.rank3}"
            if key == pattern_key:
                ballot.status = "ACCEPTED"
                found = True
                
        if found:
            print(f"[Audit Result]: ตัดสินกลุ่ม {pattern_display} เป็น ACCEPTED สำเร็จ")
            return True
        return False