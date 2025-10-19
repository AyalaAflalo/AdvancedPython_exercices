import re


def insertName():
    flag = True
    while flag:
        name = input("Enter your first name and your last name:")
        regexSeach = re.compile(r"\w+ \w+")
        seachValue = regexSeach.search(name)
        if seachValue is not None:
            flag = False
            return regexSeach.findall(name)[0]


def insertAddress():
    flag = True
    while flag:
        address = input("Enter your address (in format street number/apartment city country):")
        regexSeach = re.compile(r"\w+ \d+/\d+ \w+ \w")
        seachValue = regexSeach.search(address)
        if seachValue is not None:
            flag = False
            return regexSeach.findall(address)[0]


def insertMail():
    flag = True
    while flag:
        mail = input("Enter your e-mail")
        regexSeach = re.compile(r"\w+@\w+")
        seachValue = regexSeach.search(mail)
        if seachValue is not None:
            flag = False
            return regexSeach.findall(mail)[0]


def insertPhone():
    flag = True
    while flag:
        phone = input("Enter your number phone:")
        regexSeach = re.compile(r"^\d+$")
        seachValue = regexSeach.search(phone)
        if seachValue is not None:
            flag = False
            return regexSeach.findall(phone)[0]


def insertPostalCode():
    flag = True
    while flag:
        postalCode = input("Enter your postal code:")
        regexSeach = re.compile(r"^\d+$")
        seachValue = regexSeach.search(postalCode)
        if seachValue is not None:
            flag = False
            return regexSeach.findall(postalCode)[0]


def insertPassword():
    flag = True
    while flag:
        password = input("Enter your password:")
        regexSeach = re.compile(r"^\w+$")
        seachValue = regexSeach.search(password)
        if seachValue is not None:
            flag = False
            return regexSeach.findall(password)[0]


file = open('details.txt', 'a')
file.write("Name: {} \n".format(insertName()))
file.write("Address: {} \n".format(insertAddress()))
file.write("Phone: {} \n".format(insertPhone()))
file.write("Postal Code: {} \n".format(insertPostalCode()))
file.write("Mail: {} \n".format(insertMail()))
file.write("Password: {} \n".format(insertPassword()))
file.write("****************************")
file.close()
print("run!")
