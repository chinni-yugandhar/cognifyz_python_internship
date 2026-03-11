#Intern Name: Chinni Yugsndhar
#Task:Build a Web Scraper
#Description:Read a text file and counts word occurences
file = open("sample.txt", "r")
text=file.read()
file.close()
words=text.lower().split()
word=text.lower().split()
word_count={}
for word in words:
    if word in word_count:
        word_count[word] +=1
    else:
        word_count[word]=1
for word in sorted(word_count):
    print(word, ":",word_count[word])            