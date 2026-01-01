def run_shell(command: str) -> str:
    if command == "ls":
        return "file1.txt  file2.txt"
    return "Command not allowed"
