def main():
    text = input("are you happy or sad?")
    print(convert(text))

def convert(n):
    return (n.replace(":)", "🙂").replace(":(", "🙁"))


main()