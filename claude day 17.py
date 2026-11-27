import schedule
import time

from datetime import datetime , timedelta 

# def remind():
#     print(datetime.now().strftime("%H:%M:%S"))

# schedule.every(4).seconds.do(remind)

# for _ in range(13):
#     schedule.run_pending()
#     time.sleep(1)

schedule.clear()

# tea_count = 0 
# lunch_count = 0 

# def job(task_name):
#     global tea_count , lunch_count
#     print(f"Time for {task_name}")

#     if task_name == "tea":
#         tea_count +=1 
#     elif task_name == "lunch":
#         lunch_count +=1 



# schedule.every(2).seconds.do(job,"tea")
# schedule.every(5).seconds.do(job,"lunch")

# start_time = time.time()

# while time.time() - start_time < 20:
#     schedule.run_pending()
#     time.sleep(1)

# print(f"Tea count : {tea_count} , lunch count :  {lunch_count}")



schedule.clear()

# def job():
#     print("Time reached")
#     return schedule.CancelJob

# run_at = (datetime.now()+ timedelta(minutes=1)).strftime("%H:%M")
# schedule.every().day.at(run_at).do(job)

# print("Scheduled at : " , run_at)
# print("Next run at :" , schedule.next_run())


# start_time = time.time()
# while time.time() - start_time < 90 :
#     schedule.run_pending()
#     time.sleep(1)

# print(len(schedule.get_jobs()))

state = {"runs": 0}

def risky_job(run_number):
    if run_number == 2:
        raise ValueError("Something went wrong")
    print("Run", run_number, "ok")

for n in range(1, 6):
    try:
        risky_job(n)
    except ValueError as e:
        print("Run", n, "failed:", e)


schedule.every(2).seconds.do(risky_job)

start_time = time.time()
while time.time() - start_time < 10:
    schedule.run_pending()
    time.sleep(1)