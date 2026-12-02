import pandas as pd
from scipy import stats

from db import connect

ALPHA = 0.05


def analyze(users_a_df, users_b_df, alpha=ALPHA):
    """Compare the signup method mix of group A and group B.

    Runs a chi square test of independence on the signup method counts.
    Returns the counts, the share of each method per group, the test
    statistic, the p value and a plain verdict at the given alpha.
    """
    signup_methods_a = users_a_df['signup_method'].value_counts()
    signup_methods_b = users_b_df['signup_method'].value_counts()

    contingency_table = pd.DataFrame([signup_methods_a, signup_methods_b]).fillna(0)
    chi2, p, _, _ = stats.chi2_contingency(contingency_table)

    significant = bool(p < alpha)
    if significant:
        verdict = f"Groups A and B differ in signup method (p < {alpha})."
    else:
        verdict = f"No significant difference in signup method (p >= {alpha})."

    return {
        'counts_a': signup_methods_a.to_dict(),
        'counts_b': signup_methods_b.to_dict(),
        'rates_a': (signup_methods_a / signup_methods_a.sum()).to_dict(),
        'rates_b': (signup_methods_b / signup_methods_b.sum()).to_dict(),
        'chi2': float(chi2),
        'p_value': float(p),
        'alpha': alpha,
        'significant': significant,
        'verdict': verdict,
    }


def fetch_users():
    conn = connect()
    cur = conn.cursor()

    # Extract data for A/B testing
    cur.execute("SELECT * FROM users_a")
    users_a = cur.fetchall()
    cur.execute("SELECT * FROM users_b")
    users_b = cur.fetchall()

    # Close connection
    cur.close()
    conn.close()

    # Convert data to DataFrame
    columns = ['user_id', 'signup_date', 'signup_method']
    return pd.DataFrame(users_a, columns=columns), pd.DataFrame(users_b, columns=columns)


if __name__ == "__main__":
    users_a_df, users_b_df = fetch_users()
    result = analyze(users_a_df, users_b_df)

    # Print results
    print("Signup Methods for Group A:")
    print(users_a_df['signup_method'].value_counts())
    print("\nSignup Methods for Group B:")
    print(users_b_df['signup_method'].value_counts())

    print("\nChi-Square Test Result:")
    print(f"Chi2: {result['chi2']}, p-value: {result['p_value']}")
    print(result['verdict'])
