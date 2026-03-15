file = open('Codingal.txt','r')
print(file.read())
file.close()

file = open('Codingal.txt','r')
print("\n read in path \n")
print(file.read(8))
file.close

file = open('Codingal.txt','a')
file.write("i am horse i am 13 years old")
file.close()