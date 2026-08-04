from datetime import datetime, timedelta
import time

users = {
    "admin": "8420",
    "solomon": "5212",
}

failed_attempts = 0
lock_until = None

while True:

    if lock_until is not None:

        if datetime.now() < lock_until:
            print("\nAccount is locked.")
            print(f"Try again after {lock_until.strftime('%H:%M:%S')}")
            time.sleep(1)
            continue

        else:
            failed_attempts = 0
            lock_until = None
            print("\nLockout period has ended. You can try logging in again.")

    username = input("\nEnter username: ")
    password = input("Enter password: ")

    if username in users and users[username] == password:
        print("\nLogin successful!")
        failed_attempts = 0
        break

    else:
        failed_attempts += 1

        print("\nInvalid username or password.")
        print(f"Failed attempts: {failed_attempts}/5")

        if failed_attempts >= 5:
            lock_time = datetime.now()
            lock_until = lock_time + timedelta(minutes=1)

            print("\nToo many failed attempts.")
            print("Account locked.")
            print(f"Locked at: {lock_time.strftime('%H:%M:%S')}")
            print(f"Try again after: {lock_until.strftime('%H:%M:%S')}")