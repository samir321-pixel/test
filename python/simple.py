data = {
    "@context": [
        "https://geojson.org/geojson-ld/geojson-context.jsonld",
        {
            "@version": "1.1",
            "wx": "https://api.weather.gov/ontology#",
            "geo": "http://www.opengis.net/ont/geosparql#",
            "unit": "http://codes.wmo.int/common/unit/",
            "@vocab": "https://api.weather.gov/ontology#"
        }
    ],
    "type": "Feature",
    "geometry": {
        "type": "Polygon",
        "coordinates": [
            [
                [
                    -88.2231149,
                    41.8021265
                ],
                [
                    -88.2245767,
                    41.7803397
                ],
                [
                    -88.1953567,
                    41.779247399999996
                ],
                [
                    -88.19388860000001,
                    41.801034099999995
                ],
                [
                    -88.2231149,
                    41.8021265
                ]
            ]
        ]
    },
    "properties": {
        "updated": "2023-04-27T08:57:02+00:00",
        "units": "us",
        "forecastGenerator": "BaselineForecastGenerator",
        "generatedAt": "2023-04-27T09:35:55+00:00",
        "updateTime": "2023-04-27T08:57:02+00:00",
        "validTimes": "2023-04-27T02:00:00+00:00/P7DT23H",
        "elevation": {
            "unitCode": "wmoUnit:m",
            "value": 217.932
        },
        "periods": [
            {
                "number": 1,
                "name": "Overnight",
                "startTime": "2023-04-27T04:00:00-05:00",
                "endTime": "2023-04-27T06:00:00-05:00",
                "isDaytime": False,
                "temperature": 34,
                "temperatureUnit": "F",
                "temperatureTrend": "None",
                "probabilityOfPrecipitation": {
                    "unitCode": "wmoUnit:percent",
                    "value": "None"
                },
                "dewpoint": {
                    "unitCode": "wmoUnit:degC",
                    "value": -1.6666666666666667
                },
                "relativeHumidity": {
                    "unitCode": "wmoUnit:percent",
                    "value": 82
                },
                "windSpeed": "5 mph",
                "windDirection": "ESE",
                "icon": "https://api.weather.gov/icons/land/night/skc?size=medium",
                "shortForecast": "Widespread Frost",
                "detailedForecast": "Widespread frost. Clear, with a low around 34. East southeast wind around 5 mph."
            },
            {
                "number": 2,
                "name": "Thursday",
                "startTime": "2023-04-27T06:00:00-05:00",
                "endTime": "2023-04-27T18:00:00-05:00",
                "isDaytime": True,
                "temperature": 67,
                "temperatureUnit": "F",
                "temperatureTrend": "None",
                "probabilityOfPrecipitation": {
                    "unitCode": "wmoUnit:percent",
                    "value": "None"
                },
                "dewpoint": {
                    "unitCode": "wmoUnit:degC",
                    "value": 0.5555555555555556
                },
                "relativeHumidity": {
                    "unitCode": "wmoUnit:percent",
                    "value": 75
                },
                "windSpeed": "5 to 10 mph",
                "windDirection": "SSE",
                "icon": "https://api.weather.gov/icons/land/day/few?size=medium",
                "shortForecast": "Widespread Frost then Sunny",
                "detailedForecast": "Widespread frost before 8am. Sunny, with a high near 67. South southeast wind 5 to 10 mph."
            },
            {
                "number": 3,
                "name": "Thursday Night",
                "startTime": "2023-04-27T18:00:00-05:00",
                "endTime": "2023-04-28T06:00:00-05:00",
                "isDaytime": False,
                "temperature": 44,
                "temperatureUnit": "F",
                "temperatureTrend": "None",
                "probabilityOfPrecipitation": {
                    "unitCode": "wmoUnit:percent",
                    "value": "None"
                },
                "dewpoint": {
                    "unitCode": "wmoUnit:degC",
                    "value": 2.7777777777777777
                },
                "relativeHumidity": {
                    "unitCode": "wmoUnit:percent",
                    "value": 73
                },
                "windSpeed": "5 mph",
                "windDirection": "E",
                "icon": "https://api.weather.gov/icons/land/night/bkn?size=medium",
                "shortForecast": "Mostly Cloudy",
                "detailedForecast": "Mostly cloudy, with a low around 44. East wind around 5 mph."
            },
            {
                "number": 4,
                "name": "Friday",
                "startTime": "2023-04-28T06:00:00-05:00",
                "endTime": "2023-04-28T18:00:00-05:00",
                "isDaytime": True,
                "temperature": 63,
                "temperatureUnit": "F",
                "temperatureTrend": "None",
                "probabilityOfPrecipitation": {
                    "unitCode": "wmoUnit:percent",
                    "value": 20
                },
                "dewpoint": {
                    "unitCode": "wmoUnit:degC",
                    "value": 4.444444444444445
                },
                "relativeHumidity": {
                    "unitCode": "wmoUnit:percent",
                    "value": 79
                },
                "windSpeed": "5 to 10 mph",
                "windDirection": "NE",
                "icon": "https://api.weather.gov/icons/land/day/rain_showers,20?size=medium",
                "shortForecast": "Slight Chance Rain Showers",
                "detailedForecast": "A slight chance of rain showers after 7am. Mostly cloudy, with a high near 63. Northeast wind 5 to 10 mph. Chance of precipitation is 20%."
            },
            {
                "number": 5,
                "name": "Friday Night",
                "startTime": "2023-04-28T18:00:00-05:00",
                "endTime": "2023-04-29T06:00:00-05:00",
                "isDaytime": False,
                "temperature": 43,
                "temperatureUnit": "F",
                "temperatureTrend": "None",
                "probabilityOfPrecipitation": {
                    "unitCode": "wmoUnit:percent",
                    "value": 20
                },
                "dewpoint": {
                    "unitCode": "wmoUnit:degC",
                    "value": 4.444444444444445
                },
                "relativeHumidity": {
                    "unitCode": "wmoUnit:percent",
                    "value": 89
                },
                "windSpeed": "0 to 10 mph",
                "windDirection": "NW",
                "icon": "https://api.weather.gov/icons/land/night/rain_showers,20/sct?size=medium",
                "shortForecast": "Slight Chance Rain Showers then Partly Cloudy",
                "detailedForecast": "A slight chance of rain showers before 7pm. Partly cloudy, with a low around 43. Northwest wind 0 to 10 mph. Chance of precipitation is 20%."
            },
            {
                "number": 6,
                "name": "Saturday",
                "startTime": "2023-04-29T06:00:00-05:00",
                "endTime": "2023-04-29T18:00:00-05:00",
                "isDaytime": True,
                "temperature": 60,
                "temperatureUnit": "F",
                "temperatureTrend": "None",
                "probabilityOfPrecipitation": {
                    "unitCode": "wmoUnit:percent",
                    "value": 50
                },
                "dewpoint": {
                    "unitCode": "wmoUnit:degC",
                    "value": 6.111111111111111
                },
                "relativeHumidity": {
                    "unitCode": "wmoUnit:percent",
                    "value": 93
                },
                "windSpeed": "5 to 20 mph",
                "windDirection": "W",
                "icon": "https://api.weather.gov/icons/land/day/rain_showers,50?size=medium",
                "shortForecast": "Chance Rain Showers",
                "detailedForecast": "A chance of rain showers after 7am. Mostly cloudy, with a high near 60. Chance of precipitation is 50%."
            },
            {
                "number": 7,
                "name": "Saturday Night",
                "startTime": "2023-04-29T18:00:00-05:00",
                "endTime": "2023-04-30T06:00:00-05:00",
                "isDaytime": False,
                "temperature": 39,
                "temperatureUnit": "F",
                "temperatureTrend": "None",
                "probabilityOfPrecipitation": {
                    "unitCode": "wmoUnit:percent",
                    "value": 50
                },
                "dewpoint": {
                    "unitCode": "wmoUnit:degC",
                    "value": 4.444444444444445
                },
                "relativeHumidity": {
                    "unitCode": "wmoUnit:percent",
                    "value": 96
                },
                "windSpeed": "10 to 15 mph",
                "windDirection": "WNW",
                "icon": "https://api.weather.gov/icons/land/night/rain_showers,50?size=medium",
                "shortForecast": "Chance Rain Showers",
                "detailedForecast": "A chance of rain showers. Mostly cloudy, with a low around 39. Chance of precipitation is 50%."
            },
            {
                "number": 8,
                "name": "Sunday",
                "startTime": "2023-04-30T06:00:00-05:00",
                "endTime": "2023-04-30T18:00:00-05:00",
                "isDaytime": True,
                "temperature": 51,
                "temperatureUnit": "F",
                "temperatureTrend": "None",
                "probabilityOfPrecipitation": {
                    "unitCode": "wmoUnit:percent",
                    "value": "None"
                },
                "dewpoint": {
                    "unitCode": "wmoUnit:degC",
                    "value": 3.3333333333333335
                },
                "relativeHumidity": {
                    "unitCode": "wmoUnit:percent",
                    "value": 96
                },
                "windSpeed": "15 to 20 mph",
                "windDirection": "WNW",
                "icon": "https://api.weather.gov/icons/land/day/rain_showers?size=medium",
                "shortForecast": "Rain Showers Likely",
                "detailedForecast": "Rain showers likely. Partly sunny, with a high near 51."
            },
            {
                "number": 9,
                "name": "Sunday Night",
                "startTime": "2023-04-30T18:00:00-05:00",
                "endTime": "2023-05-01T06:00:00-05:00",
                "isDaytime": False,
                "temperature": 38,
                "temperatureUnit": "F",
                "temperatureTrend": "None",
                "probabilityOfPrecipitation": {
                    "unitCode": "wmoUnit:percent",
                    "value": "None"
                },
                "dewpoint": {
                    "unitCode": "wmoUnit:degC",
                    "value": 2.2222222222222223
                },
                "relativeHumidity": {
                    "unitCode": "wmoUnit:percent",
                    "value": 89
                },
                "windSpeed": "15 mph",
                "windDirection": "WNW",
                "icon": "https://api.weather.gov/icons/land/night/rain_showers?size=medium",
                "shortForecast": "Rain Showers Likely",
                "detailedForecast": "Rain showers likely. Mostly cloudy, with a low around 38."
            },
            {
                "number": 10,
                "name": "Monday",
                "startTime": "2023-05-01T06:00:00-05:00",
                "endTime": "2023-05-01T18:00:00-05:00",
                "isDaytime": True,
                "temperature": 50,
                "temperatureUnit": "F",
                "temperatureTrend": "None",
                "probabilityOfPrecipitation": {
                    "unitCode": "wmoUnit:percent",
                    "value": "None"
                },
                "dewpoint": {
                    "unitCode": "wmoUnit:degC",
                    "value": 1.1111111111111112
                },
                "relativeHumidity": {
                    "unitCode": "wmoUnit:percent",
                    "value": 85
                },
                "windSpeed": "15 to 20 mph",
                "windDirection": "WNW",
                "icon": "https://api.weather.gov/icons/land/day/rain_showers?size=medium",
                "shortForecast": "Chance Rain Showers",
                "detailedForecast": "A chance of rain showers. Mostly cloudy, with a high near 50."
            },
            {
                "number": 11,
                "name": "Monday Night",
                "startTime": "2023-05-01T18:00:00-05:00",
                "endTime": "2023-05-02T06:00:00-05:00",
                "isDaytime": False,
                "temperature": 39,
                "temperatureUnit": "F",
                "temperatureTrend": "None",
                "probabilityOfPrecipitation": {
                    "unitCode": "wmoUnit:percent",
                    "value": "None"
                },
                "dewpoint": {
                    "unitCode": "wmoUnit:degC",
                    "value": 1.1111111111111112
                },
                "relativeHumidity": {
                    "unitCode": "wmoUnit:percent",
                    "value": 79
                },
                "windSpeed": "15 to 20 mph",
                "windDirection": "WNW",
                "icon": "https://api.weather.gov/icons/land/night/rain_showers?size=medium",
                "shortForecast": "Chance Rain Showers",
                "detailedForecast": "A chance of rain showers before 1am. Mostly cloudy, with a low around 39."
            },
            {
                "number": 12,
                "name": "Tuesday",
                "startTime": "2023-05-02T06:00:00-05:00",
                "endTime": "2023-05-02T18:00:00-05:00",
                "isDaytime": True,
                "temperature": 57,
                "temperatureUnit": "F",
                "temperatureTrend": "None",
                "probabilityOfPrecipitation": {
                    "unitCode": "wmoUnit:percent",
                    "value": "None"
                },
                "dewpoint": {
                    "unitCode": "wmoUnit:degC",
                    "value": 0.5555555555555556
                },
                "relativeHumidity": {
                    "unitCode": "wmoUnit:percent",
                    "value": 79
                },
                "windSpeed": "15 to 20 mph",
                "windDirection": "NW",
                "icon": "https://api.weather.gov/icons/land/day/bkn?size=medium",
                "shortForecast": "Partly Sunny",
                "detailedForecast": "Partly sunny, with a high near 57."
            },
            {
                "number": 13,
                "name": "Tuesday Night",
                "startTime": "2023-05-02T18:00:00-05:00",
                "endTime": "2023-05-03T06:00:00-05:00",
                "isDaytime": False,
                "temperature": 39,
                "temperatureUnit": "F",
                "temperatureTrend": "None",
                "probabilityOfPrecipitation": {
                    "unitCode": "wmoUnit:percent",
                    "value": "None"
                },
                "dewpoint": {
                    "unitCode": "wmoUnit:degC",
                    "value": 1.1111111111111112
                },
                "relativeHumidity": {
                    "unitCode": "wmoUnit:percent",
                    "value": 82
                },
                "windSpeed": "10 to 15 mph",
                "windDirection": "NW",
                "icon": "https://api.weather.gov/icons/land/night/sct?size=medium",
                "shortForecast": "Partly Cloudy",
                "detailedForecast": "Partly cloudy, with a low around 39."
            },
            {
                "number": 14,
                "name": "Wednesday",
                "startTime": "2023-05-03T06:00:00-05:00",
                "endTime": "2023-05-03T18:00:00-05:00",
                "isDaytime": True,
                "temperature": 66,
                "temperatureUnit": "F",
                "temperatureTrend": "None",
                "probabilityOfPrecipitation": {
                    "unitCode": "wmoUnit:percent",
                    "value": "None"
                },
                "dewpoint": {
                    "unitCode": "wmoUnit:degC",
                    "value": 2.7777777777777777
                },
                "relativeHumidity": {
                    "unitCode": "wmoUnit:percent",
                    "value": 82
                },
                "windSpeed": "10 to 15 mph",
                "windDirection": "WNW",
                "icon": "https://api.weather.gov/icons/land/day/sct?size=medium",
                "shortForecast": "Mostly Sunny",
                "detailedForecast": "Mostly sunny, with a high near 66."
            }
        ]
    }
}
co_ordinates = []
markers = []
temp = []
date = []

for i in data["geometry"]["coordinates"][0]:
    co_ordinates.append(i)

for coord in co_ordinates:
    lat, lon = coord[1], coord[0]
    markers.append({'location': [f'{lat}, {lon}']})

for obj in data["properties"]["periods"]:
    t, d = obj["temperature"], obj["endTime"]
    temp.append({'temp': [f'{t}, {d}']})

temperature_dict = {}

for entry in temp:
    temp_str = entry['temp'][0]
    temperature, date_str = temp_str.split(', ')
    date = date_str.split('T')[0]
    if date not in temperature_dict:
        temperature_dict[date] = temperature

print(temperature_dict)

for date, temperature in temperature_dict.items():
    markers.append({'temperature': temperature})

print(markers)


# for j in co_ordinates:
#     print(j)

def map_view(request):
    locations = Shop.objects.all()
    markers = []
    co_ordinates = []
    markers = []
    temp = []
    date = []
    temperature_dict = {}
    for location in locations:
        url = f'https://api.weather.gov/points/{location.location.y},{location.location.x}'
        response = request.get(url)
        output = response.json()
        for i in output["geometry"]["coordinates"][0]:
            co_ordinates.append(i)
        for coord in co_ordinates:
            lat, lon = coord[1], coord[0]
            markers.append({'location': [f'{lat}, {lon}']})
        for obj in data["properties"]["periods"]:
            t, d = obj["temperature"], obj["endTime"]
            temp.append({'temp': [f'{t}, {d}']})
        for entry in temp:
            temp_str = entry['temp'][0]
            temperature, date_str = temp_str.split(', ')
            date = date_str.split('T')[0]
            if date not in temperature_dict:
                temperature_dict[date] = temperature
        for date, temperature in temperature_dict.items():
            markers.append({'temperature': temperature})
    context = {'markers': markers}
    return render(request, 'map.html')
