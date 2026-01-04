from django.shortcuts import render
from django.contrib import messages
import requests
import datetime


def home(request):

    if 'city' in request.POST:
        city = request.POST['city']
    else:
        city = 'Chennai'

    # -------- Weather API ----------
    url = 'https://api.openweathermap.org/data/2.5/weather'
    PARAMS = {
        'q': city,
        'appid': '0b27d347e8f50f7e067c9632e89e361b',
        'units': 'metric',
    }

    # -------- Google Image API ----------
    API_KEY = 'AIzaSyBi2GwZp3RaZ02aeCyHKE0Ms_wwS2ExpWE'
    SEARCH_ENGINE_ID = 'd7367ea52a0db4d8e'

    query = city + " 1920x1080"
    searchType = 'image'

    city_url = (
        f'https://www.googleapis.com/customsearch/v1'
        f'?key={API_KEY}&cx={SEARCH_ENGINE_ID}'
        f'&q={query}&searchType={searchType}&imgSize=xlarge'
    )

    image_url = None

    try:
        image_data = requests.get(city_url).json()
        search_items = image_data.get('items')

        if search_items and len(search_items) > 0:
            image_url = search_items[0]['link']
        else:
            image_url = None

    except Exception:
        image_url = None

    # -------- Weather Data ----------
    try:
        data = requests.get(url, params=PARAMS).json()

        description = data['weather'][0]['description']
        icon = data['weather'][0]['icon']
        temp = data['main']['temp']
        day = datetime.date.today()

        return render(
            request,
            'weatherApp/index.html',
            {
                'description': description,
                'icon': icon,
                'temp': temp,
                'day': day,
                'city': city,
                'exception_occured': False,
                'image_url': image_url
            }
        )

    except Exception:
        messages.error(request, "The entered city is not available")
        day = datetime.date.today()

        return render(
            request,
            'weatherApp/index.html',
            {
                'description': "NO City Found",
                'icon': "01d",
                'temp': 0,
                'day': day,
                'city': city,
                'exception_occured': True,
                'image_url': None
            }
        )
