from django.shortcuts import render
from.analysis.eda_analysis import perform_eda

# Create your views here.
def index (request):
    return render (request, 'index.html')

def charts (request):
    chart_files = perform_eda()
    return render (request, 'charts.html', {'charts': chart_files})

def about(request):
    return render(request, 'about.html')

















