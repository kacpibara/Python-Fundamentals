import os
import pandas as pd
from sklearn.linear_model import LinearRegression
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

df = pd.read_csv('campaign_data_index_false.csv')

x = df[['clicks']]
y = df['conversions']

model = LinearRegression()
model.fit(x, y)

new_clicks = pd.DataFrame({'clicks': [2500]})
predicted_conversions = model.predict(new_clicks)

final_prediction = int(predicted_conversions[0])
print(f"Predicted conversions for 2500 clicks: {final_prediction}")

def generate_markdown_report(prediction):
    messages_for_llm = [
        {"role": "system", "content": "Jesteś entuzjastycznym dyrektorem marketingu w firmie. Pisz krótko, w języku polskim, z dużą dawką energii."},
        {"role": "user", "content": f"Nasz model predykcyjny przewidział aż {prediction} konwersji w nadchodzącej kampanii wielkanocnej! Napisz do zespołu 3-zdaniowego maila z gratulacjami i motywacją do dalszej pracy."}
    ]

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages_for_llm,
        temperature=0.7 # Creativity level
    )

    return response.choices[0].message.content

ai_report = generate_markdown_report(final_prediction)

print("\nAI-Generated Report:\n")
print(ai_report)