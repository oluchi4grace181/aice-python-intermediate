import datetime
import os

now = datetime.datetime.now()
print("Current date and time:", now.strftime("%d-%m-%Y %H:%M:%S"))

deadline = now + datetime.timedelta(days=30)
print("Deadline:", deadline.strftime("%A, %d %B %Y"))

directory = "my_project_folder"
if os.path.exists(directory):
    print("Directory already exists:", directory)
else:
    os.makedirs(directory, exist_ok=True)
    print("Directory created successfully:", directory)
