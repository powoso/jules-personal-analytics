def generate_insights(data, correlations):
    """
    Generates rule-based text insights based on data trends and correlations.
    """
    insights = []

    # 1. Sleep Analysis
    avg_sleep = sum(d['sleep_hours'] for d in data) / len(data)
    if avg_sleep < 6:
        insights.append("Your average sleep is below 6 hours. Prioritizing sleep could improve focus.")
    elif avg_sleep > 8.5:
        insights.append("You're getting plenty of sleep! Make sure it's quality rest.")

    # 2. Correlation: Sleep vs Deep Work
    sleep_prod_corr = correlations.get("sleep_productivity", 0)
    if sleep_prod_corr > 0.3:
        insights.append("Strong positive link between sleep and deep work. Better rest seems to fuel your focus!")
    elif sleep_prod_corr < -0.3:
        # This might be counter-intuitive in real life (more sleep = less work?), but let's handle it.
        insights.append("Interestingly, days with more sleep show slightly less deep work hours recorded. Maybe you're sleeping in on weekends?")

    # 3. Screen Time
    avg_social = sum(d['social_screen_time_hours'] for d in data) / len(data)
    if avg_social > 3:
        insights.append(f"You're averaging {avg_social:.1f} hours on social media daily. Reducing this could reclaim time for exercise or deep work.")

    # 4. Exercise Impact
    exercise_sleep_corr = correlations.get("exercise_sleep", 0)
    if exercise_sleep_corr > 0.2:
        insights.append("Days you exercise tend to be followed by better sleep durations.")

    # 5. Productivity Blocks
    avg_deep_work = sum(d['deep_work_hours'] for d in data) / len(data)
    if avg_deep_work < 2:
         insights.append("Deep work blocks are averaging under 2 hours. Consider scheduling 'Do Not Disturb' blocks in your calendar.")

    if not insights:
        insights.append("Keep tracking your data to reveal more patterns!")

    return insights

if __name__ == "__main__":
    from mock_data import generate_data
    from analytics import calculate_correlations

    data = generate_data()
    corr = calculate_correlations(data)
    print(generate_insights(data, corr))
