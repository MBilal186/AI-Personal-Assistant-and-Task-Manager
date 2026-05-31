def generate_schedule(tasks):

    recommendations = []

    high_priority_count = 0

    urgent_tasks = []

    pending_tasks = 0

    # ===================================================== #
    # ANALYZE TASKS
    # ===================================================== #

    for _, task in tasks.iterrows():

        # Skip completed tasks
        if task["status"] == "Completed":

            continue

        pending_tasks += 1

        # Count high priority tasks
        if task["priority"] == "High":

            high_priority_count += 1

        # Detect urgent tasks
        if int(task["deadline"]) <= 1:

            urgent_tasks.append(
                task["task"]
            )

        # Generate recommendations
        if int(task["deadline"]) <= 2:

            recommendations.append(
                f"✅ Complete '{task['task']}' today"
            )

        elif int(task["deadline"]) <= 4:

            recommendations.append(
                f"📌 Start working on '{task['task']}' soon"
            )

        else:

            recommendations.append(
                f"🕒 You can delay '{task['task']}'"
            )

    # ===================================================== #
    # WORKLOAD WARNING
    # ===================================================== #

    if high_priority_count >= 3:

        recommendations.append(
            "\n⚠ WARNING: Heavy workload detected!"
        )

    # ===================================================== #
    # URGENT TASKS SECTION
    # ===================================================== #

    if len(urgent_tasks) > 0:

        recommendations.append(
            "\n🚨 URGENT TASKS:"
        )

        for task in urgent_tasks:

            recommendations.append(
                f"⚠ {task}"
            )

    # ===================================================== #
    # PRODUCTIVITY MESSAGE
    # ===================================================== #

    if pending_tasks == 0:

        recommendations.append(
            "\n🎉 All tasks completed!"
        )

    else:

        recommendations.append(
            f"\n📊 Pending Tasks: {pending_tasks}"
        )

    # ===================================================== #

    return recommendations