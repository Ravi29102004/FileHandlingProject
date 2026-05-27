
from pathlib import Path
import os

def readfileandfolder():
    path=Path('')
    items=list(path.rglob('*'))
    for i, items in enumerate(items):
        print(f'{i+1} : {items}')



def createfile():
    try:
       readfileandfolder()
       name=input('please tell your file name:-')
       p=Path(name)
       if not p.exists() and p.is_file():
           with open(p,"w") as fs:
               data=input("What you want to write in this file:--")
               fs.write(data)

           print(F"FILE CREATED SUCCESSFULLY")
       else:
           print(f"this file is already exists")
    except Exception as err:
        print(f"An error occurred {err}")
                

    print(f'file created successfully') 


def readfile():
    try:
        readfileandfolder()
        name=input("Which you want to read this file")
        p=Path(name)
        if p.exists() and p.is_file():
           with open(p,'r') as fs:
                data=fs.read()
                print(data)
           print("Readed Successfully")   
        else:
          print("The file doesnot exists")     
    except Exception as err:
        print("An error occured as {err}")
      
    
def updatefile():
   try:
        readfileandfolder()
        name=input("Which you want to file update")
        p=Path(name)
        if p.exists() and p.is_file():
            print("Press 1 for changing the name of file:--")
            print("Press2 for overwrite the data of your file")
            print("Press 3 for append the some content of your file:--")

            res=int(input("tell your response:--"))
        

        if res==1:
            name2=input("Please Enter Your File Name:--")
            p2=Path(name2)
            p.rename(p2)

        if res==2:
            with open(p,'w') as fs:
                data=input("tell you want to write this is overwrite the data:--")
                fs.write(data)

        if res==3:
            with open(p,'a') as fs:
                data=input("tell you want to append it:--")
                fs.write(" "+ data)
   except Exception as err:
       print("An error occured as {err}")


def deletefile():
    try:
        readfileandfolder()
        name=input("Which you want to file deleted")
        p=Path(name)
        if p.exists() and p.is_file():
            os.remove(name)

            print("file removes successfully")

        else:
           print("No such file exists")

    except Exception as err:
        print(f"An error occured as {err}")          





print('press 1 for creating a file')
print('press 2 for reading a file')
print('press 3 for updating a file')
print('press 4 for deletion a file')

check=int(input('please tell your response:-'))

if check==1:
    createfile()

if check==2:
    readfile()    

if check==3:
    updatefile()  


if check==4:
    deletefile()      

