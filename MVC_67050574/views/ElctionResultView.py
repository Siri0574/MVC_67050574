class ElectionResultView:
    def displayAuditDashboard(self, manager, groups):
        print("\n=================== AUDIT DASHBOARD ===================")
        print("สถานะการเลือกตั้ง: CLOSED")
        print(f"จำนวนบัตรทั้งหมด: {len(manager.ballots)} ใบ")
        print("\n--- กลุ่มบัตรที่รอตรวจสอบ (PENDING) ---")
        for g in groups:
            pattern = g.pattern_key.replace("-", ">")
            print(f"- รูปแบบ {pattern}: จำนวน {len(g.ballots)} ใบ")
        
        scores = manager.calculate_scores()
        print("\n--- คะแนนชั่วคราว (นับเฉพาะบัตรที่ได้รับการรับรอง) ---")
        for candidate_id in ["C01", "C02", "C03", "C04", "C05"]:
            score = scores.get(candidate_id, 0)
            print(f"- {candidate_id}: {score} คะแนน")
        print("=======================================================")

    def displayFinalResult(self, manager):
        print("\n=================== สรุปผลการเลือกตั้ง ===================")
        print("สถานะการเลือกตั้ง: SUMMARIZED")
        accepted_count = sum(1 for b in manager.ballots if b.status == "VALID")
        rejected_count = sum(1 for b in manager.ballots if b.status == "INVALID")
        print(f"จำนวนบัตรที่รับรองแล้ว (ACCEPTED): {accepted_count} ใบ")
        print(f"จำนวนบัตรที่ไม่นับ (REJECTED): {rejected_count} ใบ")
        
        scores = manager.calculate_scores()
        print("\n--- คะแนนรวมขั้นสุดท้าย ---")
        for candidate_id in ["C01", "C02", "C03", "C04", "C05"]:
            score = scores.get(candidate_id, 0)
            print(f"- {candidate_id}: {score} คะแนน")
        print("========================================================")