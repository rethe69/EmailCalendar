from datetime import datetime

task = "to sing"
task_time = datetime(2026,11,26,20,3)
now = datetime.now()
print("=+=+="*5)
print("моя задача")
print("=+=+="*5)
print(f"{now} сейчас ")

if now >= task_time:
    print(task)
else:
    print("твое время еще не пришло")


