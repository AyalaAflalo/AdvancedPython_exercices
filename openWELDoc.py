import openpyxl
import docx
import csv

file_xl = r"F:\מסלול\שנה ב\פייתון\פייתון מתקדם\שב\hw.xlsx"

my_xl = openpyxl.load_workbook(file_xl)

subjects = my_xl['SUBJECTS']
max_value_subjects = subjects.max_row

subjectTotal = {}

for i in range(2, max_value_subjects + 1):
    total = int(subjects.cell(i, 2).value) * int(subjects.cell(i, 3).value)
    subject = subjects.cell(i, 1).value
    dictTemp = {subject: total}
    subjectTotal.update(dictTemp)

teachers = my_xl['TEACHERS']
max_value_teachers = teachers.max_row
for x in range(2, max_value_teachers + 1):
    name = teachers.cell(x, 1).value
    subject = teachers.cell(x, 2).value
    total = subjectTotal.get(subject)
    print("Mrs {} subject {} total {}".format(name, subject, total))
    teachers.cell(x, 3).value = total

file_doc = "F:\מסלול\שנה ב\פייתון\פייתון מתקדם\שב\כתובותמייל.docx"
document = docx.Document(file_doc)

teacherMail = {}
for p in document.paragraphs:
    teacher = p.text.split(':')[0]

    if teacher:
        mail = p.text.split()[1]
        dictTemp = {teacher: mail}
        teacherMail.update(dictTemp)

teachers.cell(1, 4).value = "מייל"
for i in range(2, max_value_teachers + 1):
    name = teachers.cell(i, 1).value
    teachers.cell(i, 4).value = teacherMail.get(name)
my_xl.save(file_xl)

with open("mail_of_teachers.csv", mode='w') as csv_file:
    writer = csv.writer(csv_file,  delimiter=',', quotechar='"', quoting=csv.QUOTE_MINIMAL)

    for key, value in teacherMail.items():
        writer.writerow([key, value])
