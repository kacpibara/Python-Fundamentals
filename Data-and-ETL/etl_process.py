import pandas as pd
import os

campaign_data = {
    'campaign_name': ['Black Friday', 'Cyber Monday', 'Christmas Sale'],
    'clicks': [1000, 1500, 2000],
    'conversions': [125, 225, 185]
}

df = pd.DataFrame(campaign_data)

print(df)

df['conversion_rate'] = df['conversions'] / df['clicks'] * 100

print(df)

successful_campaigns = df[df['conversion_rate'] > 10]

print('Best performing campaigns: (>10% conversion rate)')
print(successful_campaigns)

# if '/results' or 'results' not in os.listdir():
#     os.mkdir('results')
os.makedirs('results', exist_ok=True)

df.to_csv('results/campaign_data_index_false.csv', index=False)
df.to_csv('results/campaign_data_index_true.csv', index=True)