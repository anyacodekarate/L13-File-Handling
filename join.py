file1=input('Enter the name of the first file')
file2=input('Enter the name of the second file')

f1=open(file1,'r')
f2=open(file2, 'r')

print("File 1 contains",f1.read())
print("File 2 contains",f2.read())

f1.close()
f2.close()

f1=open(file1,'a')
f2=open(file2,'r')

f1.write(f2.read())

f1.close()
f2.close()

f1=open(file1,'r')
f2=open(file2, 'r')

print("File 1 contains",f1.read())
print("File 2 contains",f2.read())

f1.close()
f2.close()

