# wap to return the length of each word

text = "python is a programming language"
k={i:len(i) for i in text.split()}
print(k)