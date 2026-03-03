import time

class Timer:

    def start_timer(self, seconds):
        print(f"Timer started for {seconds} seconds...")
        time.sleep(seconds)
        print("Time's up!")