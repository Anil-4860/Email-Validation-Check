#Email validation check
# Method 1
email=input("enter your email:")#g@g.in,wscube@gmail.com
k,j,d=0,0,0
if len(email)>=6:
  if email[0].isalpha():
    if ("@" in email) and (email.count("@")==1):
      if(email[-5]!="."):
        if (email[-4]==".") ^ (email[-3]=="."):
          for i in email:
            if i==i.isspace():
             k=1
            elif i.isalpha():
             if i==i.upper():#w--W==W
              j=1
            elif i.isdigit():
             continue
            elif i=="_" or i=="." or i=="@":
             continue
            else:
              d=1

          if k==1 or j==1 or d==1:
            print("wrong email 6")
          else:
            print("Right email")

        else:
         print("wong email 5")
      else:
        print("wrong email 4")
    else:
      print("wrong email 3")
  else:
   print("wrong email 2")
else:
  print("wrong Email 1")




#Method2
#Email validation
#a-z small case
#0-9 digit
#. _  at a time 1
# @ count time 1
# . 2,3 position



import re
email_condition="^[a-z]+[\._]?[a-z 0-9]+[@]\w+[.]\w{2,3}$"
user_email=input("Enter your email: ")
if re.search(email_condition,user_email):
  print("Right email")
else:
  print("Wrong email")

a=input("enter gmail")