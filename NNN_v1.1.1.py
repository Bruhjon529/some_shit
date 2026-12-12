import os
from datetime import datetime, date
current = datetime.now()
current_time = current.time()
current_date = current.date()
current_year = current.strftime("%Y")
next_year = int(current_year) + 1
current_nnn = datetime(int(current_year), 11, 1, 0, 0, 0)
current_nnn_date = date(int(current_year), 11, 1)
end_nnn = datetime(int(current_year), 12, 1, 0, 0, 0)
end_nnn_date = date(int(current_year), 12, 1)
###################################################################
os.system('cls')
print("Current date and time:")
print(current_date , current_time.strftime("%X"))
print()

if current_date == current_nnn_date:
    print("NNN" , current_year , "has started! Stay focus and don't fail.")
    print()

if current_date >= current_nnn_date and current_date < end_nnn_date:
    count = current_date - current_nnn_date
    count = str(count)
    count = count[:-13]
    if count == "":
        count = "0"
    print("Today is Day", int(count) + 1)
    print()

if current >= current_nnn and current < end_nnn:
    countdown = end_nnn - current
    countdown = str(countdown)
    countdown = countdown[:-7]
    print("End of NNN" , current_year , "countdown:" , countdown)
    print("Don't give up folks!")
    print()

if current_date == end_nnn_date:
    print("Congratulations to those who finished NNN" , current_year , "\nIf you've failed, no worries. Get youself prepared for next year's NNN.")
    print()

if current_date >= current_nnn_date:
    next_nnn = date(next_year, 11, 1)
    next_nnn_date = datetime(next_year, 11, 1, 0, 0, 0)
else:
    next_nnn = current_nnn_date
    next_nnn_date = datetime(int(current_year), 11, 1, 0, 0, 0)

if not(current_date >= current_nnn_date and current_date < end_nnn_date):
    counttill = next_nnn_date - current
    counttill = str(counttill)
    counttill = counttill[:-7]
    print("Next NNN:" , next_nnn)
    print()
    print("The next NNN is in ", counttill)
    print("Get yourself prepared.")
    print()