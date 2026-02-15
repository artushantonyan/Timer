import time

user_input = input("Insert time to count down (h:m:s): ")

h, m, s = map(int, user_input.split(":"))

total_seconds = h * 3600 + m * 60 + s

while total_seconds > 0:
    hours = total_seconds // 3600
    minutes = (total_seconds % 3600) // 60
    seconds = total_seconds % 60

    print(f"{hours:02d}:{minutes:02d}:{seconds:02d}")

    time.sleep(1)  # wait 1 second
    total_seconds -= 1

print("Time is up!")
