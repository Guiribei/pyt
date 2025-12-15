import time
import datetime

current_time = time.time()

print(f"Seconds since January 1, 1970: {current_time:,.4f} or {current_time:.2e} in scientific notation")

formatted_date = datetime.datetime.fromtimestamp(current_time).strftime("%b %d %Y")

print(formatted_date)