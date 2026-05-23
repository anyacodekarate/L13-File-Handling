file_read=open('codingal.txt','r')
print("file in read mode...")
print(file_read.read())
file_read.close()

file_write=open('codingal.txt','w')
file_write.write("File in write mode....")
file_write.write("Hi i am anyaaa/ I am 1 yr old")
file_write.close()

file_append=open('codingal.txt','a')
file_append.write("\n File in append mode...")
file_append.write("HI i am anyaaa..I am 1 yr old")
file_append.close()

