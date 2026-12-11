def undo_action(jobs, stack, history):

    if len(stack) == 0:
        return "Nothing to undo!"

    action = stack.pop()

    if action[0] == "add":
        job = action[1]
        jobs.remove(job)

        message = "Added job was removed."

    else:
        job = action[1]
        position = action[2]

        jobs.insert(position, job)

        message = "Removed job was restored."

    history.append("Undo: " + message)

    return message