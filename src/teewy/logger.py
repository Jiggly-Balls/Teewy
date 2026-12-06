class Logger:
    def __init__(self) -> None:
        self.file = open("log.txt", "w")

    def log(self, text: str) -> None:
        self.file.write(f"{text}\n")
        self.file.flush()
