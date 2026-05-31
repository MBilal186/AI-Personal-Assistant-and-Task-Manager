import pandas as pd
import os

# ====================================================== #
# GET CURRENT DIRECTORY
# ====================================================== #

current_dir = os.path.dirname(__file__)

FILE_NAME = os.path.join(
    current_dir,
    "tasks.csv"
)

# ====================================================== #
# CREATE FILE IF NOT EXISTS
# ====================================================== #

def create_file():

    if not os.path.exists(FILE_NAME):

        df = pd.DataFrame(
            columns=[
                "task",
                "deadline",
                "importance",
                "priority",
                "status"
            ]
        )

        df.to_csv(
            FILE_NAME,
            index=False
        )

# Create automatically
create_file()

# ====================================================== #
# ADD TASK
# ====================================================== #

def add_task(
    task,
    deadline,
    importance,
    priority
):

    df = pd.read_csv(FILE_NAME)

    new_task = {
        "task": task,
        "deadline": deadline,
        "importance": importance,
        "priority": priority,
        "status": "Pending"
    }

    df.loc[len(df)] = new_task

    df.to_csv(
        FILE_NAME,
        index=False
    )

# ====================================================== #
# GET TASKS
# ====================================================== #

def get_tasks():

    return pd.read_csv(FILE_NAME)

# ====================================================== #
# DELETE TASK
# ====================================================== #

def delete_task(task_name):

    df = pd.read_csv(FILE_NAME)

    df = df[
        df["task"] != task_name
    ]

    df.to_csv(
        FILE_NAME,
        index=False
    )

def complete_task(task_name):

    df = pd.read_csv(FILE_NAME)

    df.loc[
        df["task"] == task_name,
        "status"] = "Completed"

    df.to_csv(
        FILE_NAME,
        index=False
    )