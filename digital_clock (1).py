import time
my_time=int(input("Enter time in seconds! "))
for i in range(my_time,0,-1):
    second=i%60
    minute=int(i/60) %60
    hour=int(i/3600) # %24 because we do not include days implies we can
    print(f"{hour:02}:{minute:02}:{second:02}")    # have more than 24 hrs
    time.sleep(1)
print("times up!")

