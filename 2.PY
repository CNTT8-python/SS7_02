transaction = "   nguYEn vAn a | PYTHON-01 | 15000000 | paid   "

parts = transaction.split("|")

student_name = parts[0].strip().title()
course_code = parts[1].strip().upper()
amount = int(parts[2].strip())
status = parts[3].strip().upper()

amount_formatted = "{:,}".format(amount)

print("Học viên:", student_name)
print("Khóa học:", course_code)
print("Số tiền:", amount_formatted, "VND")
print("Trạng thái:", status)