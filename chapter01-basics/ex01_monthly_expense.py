income = float(input("กรุณากรอกรายได้ต่อเดือน (บาท): "))
rent = float(input("กรุณากรอกค่าเช่าบ้าน (บาท): "))
food = float(input("กรุณากรอกค่าอาหาร (บาท): "))
travel = float(input("กรุณากรอกค่าเดินทาง (บาท): "))

total_expense = rent + food + travel
savings = income - total_expense

rent_pct = (rent / income) * 100
food_pct = (food / income) * 100
travel_pct = (travel / income) * 100

print()
print("===== สรุปค่าใช้จ่ายรายเดือน =====")
print(f"รายได้ต่อเดือน: {income:,.2f} บาท")
print(f"ค่าเช่าบ้าน: {rent:,.2f} บาท ({rent_pct:.2f}%)")
print(f"ค่าอาหาร: {food:,.2f} บาท ({food_pct:.2f}%)")
print(f"ค่าเดินทาง: {travel:,.2f} บาท ({travel_pct:.2f}%)")
print("---------------------------------")
print(f"ค่าใช้จ่ายรวม: {total_expense:,.2f} บาท")
print(f"เงินที่เหลือสำหรับออม: {savings:,.2f} บาท")
