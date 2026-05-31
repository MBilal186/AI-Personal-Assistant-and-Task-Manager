def chatbot_response(user_text, tasks):

    text = user_text.lower()

    total_tasks = len(tasks)

    high_priority = 0
    completed = 0
    pending = 0
    urgent = []

    for _, task in tasks.iterrows():

        if task["priority"] == "High":
            high_priority += 1

        if task["status"] == "Completed":
            completed += 1
        else:
            pending += 1

        if (
            int(task["deadline"]) <= 1
            and task["status"] != "Completed"
        ):
            urgent.append(task["task"])

    # ===================================================== #
    # GREETINGS
    # ===================================================== #

    greetings = [
        "hello",
        "hi",
        "hey",
        "good morning",
        "good evening"
    ]

    if any(word in text for word in greetings):

        return (
            "Hello! I am your AI Productivity Assistant. "
            "I can help manage tasks, deadlines, workload, "
            "and productivity recommendations."
        )

    # ===================================================== #
    # TODAY TASKS
    # ===================================================== #

    elif (
        "today" in text
        or "what should i do" in text
        or "tasks" in text
    ):

        if len(urgent) == 0:

            return (
                "You currently have no urgent tasks today. "
                "Focus on your high-priority pending tasks."
            )

        response = "Today's urgent tasks:\n"

        for t in urgent:

            response += f"• {t}\n"

        return response

    # ===================================================== #
    # WORKLOAD ANALYSIS
    # ===================================================== #

    elif (
        "workload" in text
        or "busy" in text
        or "overloaded" in text
        or "stress" in text
    ):

        if high_priority >= 4:

            return (
                "Heavy workload detected. "
                "Try completing shorter high-priority tasks first "
                "to reduce pressure."
            )

        elif high_priority >= 2:

            return (
                "Your workload is moderate. "
                "Maintain a balanced schedule."
            )

        else:

            return (
                "Your workload looks manageable right now."
            )

    # ===================================================== #
    # PRODUCTIVITY TIPS
    # ===================================================== #

    elif (
        "productivity" in text
        or "focus" in text
        or "study" in text
        or "tips" in text
    ):

        return (
            "Productivity Tip:\n"
            "- Start with difficult tasks first\n"
            "- Avoid multitasking\n"
            "- Take short breaks every hour\n"
            "- Complete urgent tasks early"
        )

    # ===================================================== #
    # COMPLETED TASKS
    # ===================================================== #

    elif (
        "completed" in text
        or "done" in text
        or "finished" in text
    ):

        return (
            f"You have completed {completed} tasks "
            f"and {pending} tasks are still pending."
        )

    # ===================================================== #
    # PRIORITY QUESTIONS
    # ===================================================== #

    elif (
        "priority" in text
        or "important" in text
    ):

        if high_priority == 0:

            return (
                "You currently have no high-priority tasks."
            )

        return (
            f"You currently have {high_priority} "
            f"high-priority tasks."
        )

    # ===================================================== #
    # DEADLINES
    # ===================================================== #

    elif (
        "deadline" in text
        or "late" in text
        or "miss" in text
    ):

        if len(urgent) > 0:

            return (
                "Warning: Some tasks are close to deadline. "
                "Focus on urgent tasks immediately."
            )

        return (
            "No immediate deadline risks detected."
        )

    # ===================================================== #
    # MOTIVATION
    # ===================================================== #

    elif (
        "motivate" in text
        or "motivation" in text
        or "tired" in text
    ):

        return (
            "Stay consistent. Small progress every day "
            "leads to big achievements."
        )

    # ===================================================== #
    # HELP
    # ===================================================== #

    elif "help" in text:

        return (
            "You can ask me about:\n"
            "- workload\n"
            "- deadlines\n"
            "- productivity\n"
            "- completed tasks\n"
            "- urgent tasks\n"
            "- priorities"
        )

    # ===================================================== #
    # DEFAULT RESPONSE
    # ===================================================== #

    return (
        "I could not fully understand your request.\n"
        "Try asking about workload, deadlines, "
        "productivity, priorities, or urgent tasks."
    )