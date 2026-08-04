import time

def brute_force():
    secret_pin= "4837"
    start_time = time.time()
    attempts = 0

    for i in range(10000):
        attempts += 1
        pin = str(i).zfill(4)
        print(f"Trying pin: {pin}")

        if pin == secret_pin:
           print(f"Pin found: {pin}")
           print(f"Attempts: {attempts}")
           break

    end_time = time.time()
    print(f"Time taken: {end_time - start_time}")

brute_force()       