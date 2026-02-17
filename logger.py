import csv
import time
import os

class RobotLogger:
    def __init__(self, filename="robot_data_log.csv"):
        self.filename = filename

        # Create file with header if not exists
        if not os.path.exists(self.filename):
            with open(self.filename, "w", newline="") as file:
                writer = csv.writer(file)
                writer.writerow([
                    "timestamp",
                    "robot_id",
                    "x_position",
                    "y_position",
                    "goal_row",
                    "goal_col"
                ])

    def log(self, robot_id, x, y, goal):
        with open(self.filename, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([
                round(time.time(), 2),
                robot_id,
                round(x, 2),
                round(y, 2),
                goal[0],
                goal[1]
            ])
