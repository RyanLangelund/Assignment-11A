"""
-----------------------------------------------------------------------
ASSIGNMENT 11A REVISED: THE BUG TRACKING LOG
-----------------------------------------------------------------------
[ ] 1. Program uses a while loop to keep asking for bugs.
[ ] 2. Uses the datetime module to get a timestamp format.
[ ] 3. Stores the timestamp, file name, description, and priority in a dictionary.
[ ] 4. Uses `with open("bug_log.txt", "a")` to append to the file safely.
[ ] 5. The bug_log.txt file is formatted neatly with newlines.
-----------------------------------------------------------------------
"""

import datetime


def main():
    while True:
        choice = input("Enter 'log' to record a bug, or 'quit' to stop: ")

        if choice == "quit":
            print("Bug log updated")
            break

        if choice == "log":
            file_name = input("File name: ")
            description = input("Description of error: ")
            priority = input("Priority (High, Medium, Low): ")

            current_time = datetime.datetime.now()
            timestamp = current_time.strftime("%Y-%m-%d %H:%M:%S")

            bug = {timestamp: [file_name, description, priority]}

            with open("bug_log.txt", "a") as file:
                file.write(f"[{timestamp}]\n")
                file.write(f"File: {bug[timestamp][0]}\n")
                file.write(f"Status: {bug[timestamp][1]}\n")
                file.write(f"Priority: {bug[timestamp][2]}\n")


main()
