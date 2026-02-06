def echo(text: str, repetitions: int = 3) -> str:
    count = 3
    for i in range(repetitions):
        text = text[-count:]
        count= count-1
        print(text)
    return "."
    
if __name__ == "__main__":
    text = input("Yell something at a mountain: ")
    print(echo(text))