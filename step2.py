from datetime import  datetime
import  time

tasks = [
    {
        "title":"to sing song",
        "time": datetime(2026,12,3,19,45),
        "completed": False
    },
    {
        "title": "eat shavuxa",
        "time": datetime(2026, 12, 3, 19, 50),
        "completed": False
    },
    {
        "title": "sleep",
        "time": datetime(2026, 12, 3, 19, 57),
        "completed": False
    }
]

while True:
    now = datetime.now()

    for task in tasks:
        if not task["completed"] and now >= task["time"]:
            print()
            print("пора работать!!")
            print(f"задача: {task["title"]}")
            print(f"время: {task["time"]}")

            task["completed"] = True

    time.sleep(5)