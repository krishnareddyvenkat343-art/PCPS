s = input("Enter a sentence: ")

words = s.split()
reverse = " ".join(words[::-1])

print("Reversed sentence:", reverse)