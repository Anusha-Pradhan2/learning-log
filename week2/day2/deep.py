text = input("What is the Answer to the Great Question of Life, the Universe, and Everything? ")
text = text.strip().lower()
if text == "fortytwo" or text == "forty-two" or text == "42" or text == "forty two":
    print ("Yes")
else:
    print ("No")