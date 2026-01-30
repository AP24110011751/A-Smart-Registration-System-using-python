studentId=input("Enter Student ID")
emailid=input("Enter Email ID")
password=input("Enter Password")
referralcode=input("Enter Referral Code")
valid=False
if len( studentId ) ==7 and studentId[0]=="C" and studentId[1]=="S" and studentId[2]=="E" and studentId[3]=="-"  and studentId[4:].isdigit() :
    valid=True
else:
    valid=False
if emailid.count("@")==1 and emailid.count(".")>=1 and emailid[0]!="@" and emailid[-1]!="@" and emailid[-4:]==".edu":
    valid=True
else:
    valid=False
if len(password)>=8 and password[0].isupper()  and any(i.isdigit() for i in password) :
    valid=True
else:
    valid=False
if  len(referralcode)==6 and referralcode[0:3]=="REF" and referralcode[3:5].isdigit() and referralcode[-1]=="@":
    valid=True
else:
    valid=False
if valid:
    print("Student ID is valid")
else:
    print("Student ID is not valid")