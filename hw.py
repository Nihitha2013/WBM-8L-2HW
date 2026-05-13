file_read=open('Sample.txt','r')
print("File in Read Mode -")
print(file_read.read())
file_read.close()

file_write=open('Sample.txt','w')
file_write.write("File in write mode ....")
file_write.write("Hi! I am Penguin. I am 1 yr. old")
file_write.close()

file_append=open('Sample.txt','a')
file_append.write("\n File in append mode ....")
file_append.write("Hi! I am Penguin. I am 1 yr. old")
file_append.close()

fn=open('Sample.txt','r')

fn1=open('SampleUpdated.txt','w')

cont=fn.readlines()
type(cont)
for i in range(1, len(cont)+1):
    if(i % 2 !=0):
        fn1.write(cont[i-1])
    else:
        pass

fn1.close()

fn1=open('SampleUpdated.txt','r')

cont1=fn1.read()
print(cont1)

fn.close()
fn.close()