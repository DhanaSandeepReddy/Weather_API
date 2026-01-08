from django.shortcuts import render
import requests

def index(request):
    # Always start with a list so template can loop safely
    temp = ""
    wind = ""
    desc = ""
    forecast = []   # <- THIS MUST BE A LIST

    if request.method == 'POST':
        city = request.POST.get('city', '').strip()
        if city:
            try:
                resp = requests.get(f"https://goweather.herokuapp.com/weather/{city}", timeout=5)
                resp.raise_for_status()
                data = resp.json()
                temp = data.get('temperature', '')
                wind = data.get('wind', '')
                desc = data.get('description', '')
                forecast = data.get('forecast', []) or []
                # If API returned a number accidentally, make it a list
                if not isinstance(forecast, (list, tuple)):
                    forecast = []
            except requests.RequestException as e:
                desc = "Could not fetch weather (network error)."
            except ValueError:
                desc = "Invalid response from weather API."
        else:
            desc = "Please enter a city name."

    context = {
        'temp': temp,
        'wind': wind,
        'desc': desc,
        'forecast': forecast,
    }
    return render(request, 'index.html', context)