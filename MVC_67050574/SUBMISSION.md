# SUBMISSION - Exit Exam MVC 1/2569 (อาทิตย์เช้า)

## 1. วิธีเปิดโปรแกรม
- ภาษา/เฟรมเวิร์ก: Python
- Entry point / คำสั่งเปิดโปรแกรม: python main.py
- หมายเหตุที่จำเป็น (ถ้ามี): ต้องมีไฟล์ seed_data.json

## 2. ตารางเชื่อมโยง Requirements

| Requirement | Model / Domain | Controller / Action | View / Screen |
|---|---|---|---|
| R1 ดูรายชื่อรายชื่อผู้สมัคร | Candidate | VotingController.viewCandidate() | VotingView.displayCandidates() |
| R2 ลงคะแนนแบบจัดอันดับ | Voter, Ballot | VotingController.voteRank() | VotingView.submitVote(), VotingView.showMessage() |
| R3 ดูสถานะและผล | PatternGroup, ElectionManager.detectDuplicate() | ElectionAdminController.detectDuplicate() | AdminDashboardView.detectDuplicate(), GroupReviewView.displayDuplicateGroup() |
| R4 ปิดรับคะแนน | ElectionManager | ElectionAdminController.closeVote() | AdminDashboardView.closeVote() |
| R5 ตรวจกลุ่มบัตรซ้ำ | ElectionManager.calculateScores(), Candidate | VotingController.viewResult() | ElectionResultView.displayResults(), ElectionResultView.showWinner() |

## 3. ผลการทดสอบ

| กรณี | ผ่าน/ไม่ผ่าน | หมายเหตุ (เฉพาะที่จำเป็น) |
|---|---|---|
| T1 | ผ่าน | บันทึกการลงคะแนนของ V04 สำเร็จ และอัปเดตสถานะการใช้สิทธิ์เรียบร้อย |
| T2 | ผ่าน | ปฏิเสธการลงคะแนนเนื่องจาก V04 ได้ใช้สิทธิ์ไปแล้ว |
| T3 | ผ่าน | ปฏิเสธการลงคะแนนเนื่องจากมีการเลือกผู้สมัครซ้ำในบัตรใบเดียวกัน (C04 > C04 > C02) |
| T4 | ผ่าน | บันทึกการลงคะแนนของ V05 สำเร็จ (C04 > C05 > C01) |
| T5 | ผ่าน | ปิดรับคะแนนเรียบร้อย จัดกลุ่มบัตร C01-C02-C03 เป็นสถานะรอตรวจสอบ และแสดงผลคะแนนชั่วคราว |
| T6 | ผ่าน | เจ้าหน้าที่รับรองกลุ่มบัตร C01-C02-C03 เรียบร้อย และสรุปผลคะแนนรวมถูกต้องตรงตามกำหนด |

## 4. ความแตกต่างระหว่างแบบที่ออกกับโปรแกรมจริง (ถ้ามี)
ระบุไม่เกิน 3 ข้อ
1. ปรับเปลี่ยน Naming Convention ของ Method ใน Controller จาก snake_case มาใช้ camelCase ตาม Class Diagram
2. เพิ่มเงื่อนไข Validation การลงคะแนนใน VotingController.voteRank() เพื่อตรวจสอบไม่ให้เลือกผู้สมัครซ้ำในบัตรใบเดียวกัน

## 5. บันทึกการใช้ Generative AI
หากไม่ได้ใช้ ให้ระบุ **ไม่ได้ใช้ Generative AI**

| เวลาโดยประมาณ | เครื่องมือ | ใช้เพื่ออะไร | นำคำแนะนำไปใช้อย่างไร |
|---|---|---|---|
|09:50 | Gemini | ใช้เพื่อให้วิเคราะห์ข้อมูลจากฌจทย์ว่าข้อมูลในจัดอยู่ในส่วนใดของ MVC บ้าง | นำมาสร้าง Class Diagram |
| | | | |
| | | | |
