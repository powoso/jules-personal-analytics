import pandas as pd

def calculate_correlations(data):
    """
    Calculates Pearson correlation coefficients between numerical metrics.
    """
    df = pd.DataFrame(data)

    # Select only numeric columns
    numeric_df = df.select_dtypes(include=['float64', 'int64'])

    # Calculate correlation matrix
    corr_matrix = numeric_df.corr()

    # We are interested in specific pairs for the dashboard,
    # but let's return the full matrix as a dictionary for flexibility
    correlations = corr_matrix.to_dict()

    # Also extract some key correlations for easy access
    key_correlations = {
        "sleep_productivity": round(corr_matrix.loc['sleep_hours', 'deep_work_hours'], 2),
        "exercise_sleep": round(corr_matrix.loc['exercise_minutes', 'sleep_hours'], 2),
        "screen_sleep": round(corr_matrix.loc['total_screen_time_hours', 'sleep_hours'], 2),
        "social_productivity": round(corr_matrix.loc['social_screen_time_hours', 'deep_work_hours'], 2)
    }

    return key_correlations

if __name__ == "__main__":
    from mock_data import generate_data
    data = generate_data()
    print(calculate_correlations(data))
