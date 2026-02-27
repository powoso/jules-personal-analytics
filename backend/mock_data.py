import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def generate_data(days=30):
    end_date = datetime.now()
    start_date = end_date - timedelta(days=days)
    date_range = pd.date_range(start=start_date, end=end_date, freq='D')

    data = []

    for date in date_range:
        # Sleep: 5 to 9 hours, correlated with weekend
        is_weekend = date.weekday() >= 5
        sleep_hours = np.random.normal(8 if is_weekend else 7, 1.0)
        sleep_hours = max(4, min(10, sleep_hours))

        # Exercise: 0 to 90 mins, less on weekends if 'lazy', or more if 'active'
        # Let's say random chance to exercise
        exercise_mins = np.random.normal(45, 15) if np.random.rand() > 0.3 else 0
        exercise_mins = max(0, exercise_mins)

        # Productivity blocks: hours of deep work
        # Correlated with sleep? Maybe.
        deep_work_hours = np.random.normal(4, 1.5)
        if is_weekend:
            deep_work_hours *= 0.2 # Less work on weekends
        deep_work_hours = max(0, deep_work_hours)

        # Meetings: hours
        meeting_hours = np.random.normal(3, 1) if not is_weekend else 0
        meeting_hours = max(0, meeting_hours)

        # Screen Time
        # Social media: increases if productivity is low?
        social_screen_time = np.random.normal(2, 0.5)
        if deep_work_hours < 2:
            social_screen_time += 1 # Doomscrolling

        productivity_screen_time = deep_work_hours + meeting_hours
        total_screen_time = social_screen_time + productivity_screen_time + np.random.normal(1, 0.5) # + misc

        data.append({
            "date": date.strftime("%Y-%m-%d"),
            "sleep_hours": round(sleep_hours, 1),
            "exercise_minutes": int(exercise_mins),
            "deep_work_hours": round(deep_work_hours, 1),
            "meeting_hours": round(meeting_hours, 1),
            "social_screen_time_hours": round(social_screen_time, 1),
            "productivity_screen_time_hours": round(productivity_screen_time, 1),
            "total_screen_time_hours": round(total_screen_time, 1)
        })

    return data

if __name__ == "__main__":
    # Test generation
    df = pd.DataFrame(generate_data())
    print(df.head())
    print(df.describe())
