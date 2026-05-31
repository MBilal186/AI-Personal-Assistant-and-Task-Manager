import pandas as pd
import matplotlib.pyplot as plt
import os


def show_task_chart():

    # ============================================ #
    # GET CORRECT FILE PATH
    # ============================================ #

    current_dir = os.path.dirname(__file__)

    file_path = os.path.join(
        current_dir,
        "tasks.csv"
    )

    # ============================================ #
    # LOAD TASK DATA
    # ============================================ #

    df = pd.read_csv(file_path)

    # ============================================ #
    # COUNT PRIORITIES
    # ============================================ #

    counts = df["priority"].value_counts()

    # ============================================ #
    # CREATE CHART
    # ============================================ #

    plt.figure(figsize=(6, 5))

    plt.bar(
        counts.index,
        counts.values
    )

    plt.title(
        "Task Priority Distribution"
    )

    plt.xlabel(
        "Priority"
    )

    plt.ylabel(
        "Number of Tasks"
    )

    plt.show()