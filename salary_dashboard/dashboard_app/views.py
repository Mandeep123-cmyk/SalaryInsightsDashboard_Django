from django.shortcuts import render
from .analysis import generate_salary_plot
import pandas as pd, os

def dashboard(request):
    # Load dataset for filter options
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    csv_path = os.path.join(BASE_DIR, 'salary_dashboard', 'dataset', 'salary_data.csv')
    df = pd.read_csv(csv_path)

    genders = df['Gender'].unique()
    cities = df['City'].unique()

    selected_gender = request.GET.get('gender')
    selected_city = request.GET.get('city')

    chart1, chart2, summary = generate_salary_plot(selected_gender, selected_city)

    context = {
        'chart1': chart1,
        'chart2': chart2,
        'summary': summary,
        'genders': genders,
        'cities': cities,
        'selected_gender': selected_gender,
        'selected_city': selected_city,
    }
    return render(request, 'dashboard.html', context)


