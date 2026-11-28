user = input("กรุณากรอกชื่อผู้ใช้: ")
password = input("กรุณากรอกรหัสผ่าน: ")

if user == "admin" and password == "1234":
    print("Login Success")
else:
    print("Login Failed")
