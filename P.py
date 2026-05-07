def main() -> None: 
    data: dict [str, str | int] = {
        "name": input("Name: "),
        "age": int(input("Age: ")),
        "course": input("Course: "),
    }
    print(data)

if __name__ == "__main__":
    main()
    