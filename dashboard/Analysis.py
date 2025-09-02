# analysis.py
import pandas as pd

def analyze_ecommerce_data(filepath='data/2019-Oct.csv'):
    """
    Analyzes e-commerce data to calculate funnel and user segmentation metrics.
    
    Args:
        filepath (str): The path to the raw CSV data file.
    """
    print("Loading a sample of the dataset (first 2 million rows)...")
    # Load a sample for performance. Remove nrows for full dataset analysis.
    try:
        df = pd.read_csv(filepath, nrows=2000000)
    except FileNotFoundError:
        print(f"Error: The file {filepath} was not found.")
        print("Please download the data from Kaggle and place it in the 'data/' folder.")
        return

    print("Data loaded successfully. Starting analysis...")

    # --- 1. Funnel Analysis ---
    view_users = df[df['event_type'] == 'view']['user_id'].nunique()
    cart_users = df[df['event_type'] == 'cart']['user_id'].nunique()
    purchase_users = df[df['event_type'] == 'purchase']['user_id'].nunique()

    funnel_data = {
        'stage': ['View', 'Cart', 'Purchase'],
        'user_count': [view_users, cart_users, purchase_users]
    }
    funnel_df = pd.DataFrame(funnel_data)
    
    # Calculate conversion rates
    funnel_df['conversion_rate'] = (funnel_df['user_count'] / funnel_df['user_count'].shift(1) * 100).fillna(100)

    # --- 2. User Segmentation ---
    purchase_events = df[df['event_type'] == 'purchase']
    user_purchase_counts = purchase_events['user_id'].value_counts().reset_index()
    user_purchase_counts.columns = ['user_id', 'purchase_count']

    one_time_buyers = user_purchase_counts[user_purchase_counts['purchase_count'] == 1].shape[0]
    repeat_customers = user_purchase_counts[user_purchase_counts['purchase_count'] > 1].shape[0]

    segmentation_data = {
        'segment': ['One-Time Buyers', 'Repeat Customers'],
        'count': [one_time_buyers, repeat_customers]
    }
    segmentation_df = pd.DataFrame(segmentation_data)

    # --- 3. Save Results ---
    funnel_df.to_csv('data/results/funnel_data.csv', index=False)
    segmentation_df.to_csv('data/results/segmentation_data.csv', index=False)

    print("Analysis complete! Results saved to 'data/results/'.")
    print("\n--- Funnel Analysis ---")
    print(funnel_df)
    print("\n--- User Segmentation ---")
    print(segmentation_df)

if __name__ == '__main__':
    # Make sure you have downloaded the dataset into the 'data' folder first.
    # The script assumes the file is named '2019-Oct.csv'
    analyze_ecommerce_data(filepath='data/2019-Oct.csv')