import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import io, base64, os


def generate_salary_plot(filter_gender=None, filter_city=None):
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    csv_path = os.path.join(BASE_DIR, 'salary_dashboard', 'dataset', 'salary_data.csv')
    df = pd.read_csv(csv_path)

    # Apply filters
    if filter_gender:
        df = df[df['Gender'] == filter_gender]
    if filter_city:
        df = df[df['City'] == filter_city]

    # --- Chart 1: Salary by Gender ---
    sns.set(style="whitegrid")
    plt.figure(figsize=(5, 4))
    sns.barplot(x='Gender', y='Salary', data=df)
    plt.title("Average Salary by Gender")
    plt.tight_layout()
    buffer = io.BytesIO()
    plt.savefig(buffer, format='png')
    buffer.seek(0)
    chart1 = base64.b64encode(buffer.getvalue()).decode('utf-8')
    buffer.close()

    # --- Chart 2: Salary Distribution ---
    plt.figure(figsize=(5, 4))
    sns.histplot(df['Salary'], kde=True, bins=10)
    plt.title("Salary Distribution")
    plt.tight_layout()
    buffer = io.BytesIO()
    plt.savefig(buffer, format='png')
    buffer.seek(0)
    chart2 = base64.b64encode(buffer.getvalue()).decode('utf-8')
    buffer.close()

    # Summary
    summary = df[['Salary', 'Marks', 'Tip']].describe().round(2).to_html(classes="table table-bordered")

    return chart1, chart2, summary
