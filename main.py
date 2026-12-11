from undo import undo_action

jobs = []
stack = []
history = []

# Read records from file
try:
    f = open("service.txt", "r")
    for line in f:
        jobs.append(line.strip().split("|"))
    f.close()
except FileNotFoundError:
    pass

while True:
    print("\n--- SERVICE CENTRE ---")
    print("1. Add Job Card")
    print("2. Remove Job Card")
    print("3. Undo Last Action")
    print("4. View Job Cards")
    print("5. View History")
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        job_id = input("Enter Job ID: ")

        found = False
        for job in jobs:
            if job[0] == job_id:
                found = True

        if found:
            print("Job ID already exists!")
            continue

        name = input("Enter Customer Name: ")
        vehicle = input("Enter Vehicle Number: ")
        model = input("Enter Vehicle Model: ")
        service = input("Enter Service: ")

        job = [job_id, name, vehicle, model, service]
        jobs.append(job)

        stack.append(["add", job])
        history.append("Added Job " + job_id)

        print("Job added successfully!")

    elif choice == "2":
        job_id = input("Enter Job ID: ")
        found = False

        for i in range(len(jobs)):
            if jobs[i][0] == job_id:
                job = jobs.pop(i)
                stack.append(["remove", job, i])
                history.append("Removed Job " + job_id)
                found = True
                print("Job removed successfully!")
                break

        if not found:
            print("Job not found!")

    elif choice == "3":
        message = undo_action(jobs, stack, history)
        print(message)

    elif choice == "4":
        print("\n--- JOB CARDS ---")

        if len(jobs) == 0:
            print("No records found.")

        for job in jobs:
            print(job)

    elif choice == "5":
        print("\n--- ACTION HISTORY ---")

        if len(history) == 0:
            print("No history available.")

        for item in history:
            print(item)

    elif choice == "6":
        f = open("service.txt", "w")

        for job in jobs:
            f.write("|".join(job) + "\n")

        f.close()

        print("Thank you!")
        break

    else:
        print("Invalid choice!")