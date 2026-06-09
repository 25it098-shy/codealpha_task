import re
try:
    with open("data.txt", "r", encoding="utf-8") as file:
        content = file.read()

    # Extract email addresses
    emails = re.findall(
        r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}',
        content
    )

    with open("emails.txt", "w", encoding="utf-8") as output:
        for email in emails:
            output.write(email + "\n")

    print(f"{len(emails)} email address(es) extracted successfully!")

except FileNotFoundError:
    print("Error: data.txt file not found.")
except Exception as e:
    print(f"An error occurred: {e}")
