import datetime


# today=datetime.date. ()

# print(today)
# a=today.strftime("%d-%m-%y")
# print("A=",a)
ExpiryD=input("Enter expiry date (yyyy-mm-dd) format : ")
# exd=datetime.datetime.strptime("%d-%m-%y").date()       

today=datetime.date.today()
print(today)
          
           
# exd=datetime.strptime(ExpiryD,"%d-%m-%y").date()
try:
 
 exd=datetime.strptime(ExpiryD,"%d-%m-%y").date()
#  today=datetime.date.today()
#  print(today)
        
 if (exd < today):
         print("ERROR : You can not add this product.\nadd valid expiry date products\n ")
         print("Start the add medicine process from starting \n")  
                    #   return self.AddMedicine()
 else:
      print("enter valid format")
except ValueError:
     print("t")