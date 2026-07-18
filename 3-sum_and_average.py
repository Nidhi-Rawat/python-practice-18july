dbms=int(input("Enter the dbms score:"))
cn=int(input("Enter the cn score:")) 
ml=int(input("Enter the machine learning score:"))
cn=int(input("Enter the cn score:"))
java=int(input("Enter the java score:"))
sum=dbms+cn+ml+cn+java
count=len([dbms,cn,ml,cn,java])
average=sum/count
print(f"The sum of the subjects are: {sum}") 
print(f"The count of the subjects is: {count}")
print(f"The average of the subjects is: {average}") 

