word=input("Enter the word:").lower()
letter=input("which letter?")
counter=0
i=0
while i<len(word):
    if letter==word[i]:
        counter+=1
    i+=1
print("Thy count of letters:",counter)