def main():
    result = convert("hello :)")
    print("The result is:", result)



def convert(text):
    return(text.replace(":)","🙂"))


main()    