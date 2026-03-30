from assistant import speak, take_command, process_command

def main():
    speak("Hello Friday. Listining...")

    while True:
        command = take_command()

        if command:
            if "exit" in command or "stop" in command:
                speak("Goodbye Ayush!")
                break
            process_command(command)

if __name__ == "__main__":
    main()