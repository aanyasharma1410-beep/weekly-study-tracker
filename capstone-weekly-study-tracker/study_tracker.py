import csv
import os
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

CSV_FILE = "study_log.csv"
DAY_NAMES = {
    1: "Mon",
    2: "Tue",
    3: "Wed",
    4: "Thu",
    5: "Fri",
    6: "Sat",
    7: "Sun",
}


class StudySession:
    """Represents a single study session record."""

    def __init__(self, day, subject, minutes):
        self.day = int(day)
        self.subject = str(subject).strip()
        self.minutes = int(minutes)

    def to_row(self):
        return [self.day, self.subject, self.minutes]

    def __str__(self):
        day_label = DAY_NAMES.get(self.day, f"Day {self.day}")
        return f"Day {self.day} ({day_label}) | {self.subject:<15} | {self.minutes} mins"


def add_session():
    """Prompts user for session details, validates input, and appends to CSV."""
    try:
        day_input = input("Enter day (1=Mon to 7=Sun): ").strip()
        day = int(day_input)
        if day < 1 or day > 7:
            raise ValueError("Day must be a whole number between 1 and 7.")

        subject = input("Enter subject name: ").strip()
        if not subject:
            raise ValueError("Subject cannot be empty.")

        minutes_input = input("Enter minutes studied (positive whole number): ").strip()
        minutes = int(minutes_input)
        if minutes <= 0:
            raise ValueError("Minutes studied must be a positive whole number greater than 0.")

        session = StudySession(day, subject, minutes)
        file_exists = os.path.exists(CSV_FILE) and os.path.getsize(CSV_FILE) > 0

        with open(CSV_FILE, mode="a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            if not file_exists:
                writer.writerow(["day", "subject", "minutes"])
            writer.writerow(session.to_row())

        print(f"Session saved: {session}")

    except ValueError as err:
        print(f"Input Error: {err}")
    except OSError as err:
        print(f"File Error: Could not write to {CSV_FILE} ({err}).")


def view_sessions():
    """Reads and displays all saved study sessions from study_log.csv."""
    try:
        if not os.path.exists(CSV_FILE):
            raise FileNotFoundError(f"'{CSV_FILE}' was not found. Add a session first.")

        sessions = []
        with open(CSV_FILE, mode="r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                sessions.append(StudySession(row["day"], row["subject"], row["minutes"]))

        if not sessions:
            print("No study sessions recorded yet.")
            return

        print("\n--- Saved Study Sessions ---")
        for idx, session in enumerate(sessions, start=1):
            print(f"{idx:>2}. {session}")

    except FileNotFoundError as err:
        print(f"Missing File Error: {err}")
    except (KeyError, ValueError) as err:
        print(f"Data Format Error in {CSV_FILE}: {err}")


def show_summary():
    """Analyzes study time using NumPy and Pandas."""
    try:
        if not os.path.exists(CSV_FILE):
            raise FileNotFoundError(f"'{CSV_FILE}' was not found. Add a session first.")

        df = pd.read_csv(CSV_FILE)
        if df.empty:
            print("The log file is empty. Add sessions to view a summary.")
            return

        minutes_arr = np.array(df["minutes"], dtype=int)
        total_minutes = int(np.sum(minutes_arr))
        avg_minutes = float(np.mean(minutes_arr))
        longest_session = int(np.max(minutes_arr))

        print("\n--- Study Time Summary (NumPy) ---")
        print(f"Total Study Time      : {total_minutes} minutes")
        print(f"Average per Session   : {avg_minutes:.2f} minutes")
        print(f"Longest Single Session: {longest_session} minutes")

        print("\n--- Total Minutes by Subject (Pandas) ---")
        by_subject = df.groupby("subject")["minutes"].sum().sort_values(ascending=False)
        for subject, mins in by_subject.items():
            print(f"{subject:<15}: {int(mins)} minutes")

        print("\n--- Total Minutes by Day (Pandas, Day Order) ---")
        by_day = df.groupby("day")["minutes"].sum().sort_index()
        for day, mins in by_day.items():
            day_label = DAY_NAMES.get(int(day), f"Day {day}")
            print(f"Day {int(day)} ({day_label})     : {int(mins)} minutes")

    except FileNotFoundError as err:
        print(f"Missing File Error: {err}")
    except Exception as err:
        print(f"Analysis Error: {err}")


def display_charts():
    """Generates and saves a bar chart by subject and a line chart by day."""
    try:
        if not os.path.exists(CSV_FILE):
            raise FileNotFoundError(f"'{CSV_FILE}' was not found. Add a session first.")

        df = pd.read_csv(CSV_FILE)
        if df.empty:
            print("No data available to plot charts.")
            return

        # 1. Bar Chart: Total minutes by subject (Seaborn + Matplotlib)
        by_subject = (
            df.groupby("subject", as_index=False)["minutes"]
            .sum()
            .sort_values(by="minutes", ascending=False)
        )
        plt.figure(figsize=(8, 5))
        sns.barplot(
            data=by_subject,
            x="subject",
            y="minutes",
            hue="subject",
            palette="viridis",
            legend=False,
        )
        plt.title("Total Study Minutes by Subject")
        plt.xlabel("Subject")
        plt.ylabel("Total Minutes Studied")
        plt.tight_layout()
        plt.savefig("subject_bar.png")
        plt.show()
        plt.close()

        # 2. Line Chart: Total minutes by recorded day in day order (Matplotlib)
        by_day = df.groupby("day")["minutes"].sum().sort_index()
        plt.figure(figsize=(8, 5))
        plt.plot(
            by_day.index,
            by_day.values,
            marker="o",
            linestyle="-",
            color="steelblue",
            linewidth=2,
        )
        plt.xticks(by_day.index, [f"Day {d} ({DAY_NAMES.get(int(d), '')})" for d in by_day.index])
        plt.title("Total Study Minutes by Day (Day Order)")
        plt.xlabel("Day of the Week")
        plt.ylabel("Total Minutes Studied")
        plt.grid(True, linestyle="--", alpha=0.6)
        plt.tight_layout()
        plt.savefig("day_line.png")
        plt.show()
        plt.close()

        print("Charts saved successfully as 'subject_bar.png' and 'day_line.png'.")

    except FileNotFoundError as err:
        print(f"Missing File Error: {err}")
    except Exception as err:
        print(f"Visualization Error: {err}")


def main():
    """Main console menu loop."""
    while True:
        print("\n===============================")
        print("  Weekly Study Time Tracker")
        print("===============================")
        print("1. Add a session")
        print("2. View saved sessions")
        print("3. Show a summary")
        print("4. Display charts")
        print("5. Exit")

        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            add_session()
        elif choice == "2":
            view_sessions()
        elif choice == "3":
            show_summary()
        elif choice == "4":
            display_charts()
        elif choice == "5":
            print("Exiting Weekly Study Time Tracker. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()