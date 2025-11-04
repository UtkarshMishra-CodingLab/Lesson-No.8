#Write a program to check whether the student can take an exam or not. Students will be allowed only in two conditions: If they have a medical cause (‘Y’ for yes and ‘N’ for no). If yes, then they will be allowed. If No, then check attendance If attendance is above 75, then allowed; otherwise, not allowed.
medical_cause = input("DID YOU HAVE A MEDICAL CAUSE? Y OR N")
atten = float(input("Enter the attendance of your term"))
if medical_cause == "Y":
    print ("You are allowed")
elif medical_cause == "N":
     if atten >= 75 :
          print ("You are allowed")
     else:
          print ("You are NOT allowed (haha jokes on you)")
else:
     print ("You entered something wrong you cheeky fella...")