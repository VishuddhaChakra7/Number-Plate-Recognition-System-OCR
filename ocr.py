import easyocr
import os
import csv
directory="\PYTHON\COLLEGE\P"
selected_files = []

for filename in os.listdir(directory):
    if filename.endswith(".jpg"): 
            full_path = os.path.join(directory, filename)
            selected_files.append(full_path)

reader=easyocr.Reader(['en'])

platename=[]
for i in selected_files:
     output=reader.readtext(i)
     print(output)
     for i in output:
       platename.append(i[1])
      

f=open("nameplates.csv","w")
dt=csv.writer(f)
dt.writerow(['Nameplate'])
for i in platename:
      dt.writerow([i])
f.close()
     