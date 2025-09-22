import requests #imports the requests library
token = "42ba4e95adddc8a46b20b8a5a6001ac015dd48c8" # my API key
url = "https://api.waqi.info/search/" #URL to api
response = requests.get(url, params={"token": token, "keyword": "montreal"}) #combines the URL, api key, and keyword (in this case: location)
results = response.json() # return the response in json format
print(results) #print the json formatted results
print('\n\n')

print(type(results)) #prints the type of the results data structure (it is a dictionary)
print('\n\n')

print(results.keys()) #output: dict_keys(['status', 'data'])
print('\n\n')
responseData = results['data']

print(type(responseData)) #type = list
print('\n\n')

for item in responseData:
    print(item)
    print(type(item))
    print(item.keys()) #each item reresents a station and it's associated data in the montreal area

for item in responseData:
    print("Station name: " + str(item['station']['name']))
    latitude = item['station']['geo'][0]
    longitude = item['station']['geo'][1]
    print("lat: "+ str(latitude))
    print("long: " + str(longitude))

    print("air quality index: " + str(item['aqi']))
    print("uid: " + str(item['uid']))
    print('\n')


url_feed = "https://api.waqi.info/feed/@5468"
response_feed = requests.get(url_feed, params={"token": token})
results_feed = response_feed.json()
print(results_feed)

print(results_feed.keys())

response_data_feed = results_feed['data']

print(type(response_data_feed)) #dictionary

print("contents of response_data_feed:")
print(response_data_feed.keys())
print('\n')

aqi_value = response_data_feed['aqi']
dominant_pollutant = response_data_feed['dominentpol']

print("AQI value:", aqi_value) #air quality index value
print("dominant pollutant:", dominant_pollutant) # dominant pollutant
print("\n")

iaqi_data = response_data_feed['iaqi']
print("Type of iaqi_data:")
print(type(iaqi_data)) # dictionary
print('\n')

print("Keys in iaqi (available pollutants):")
print(iaqi_data.keys())
print('\n')

print("Structure of iaqi data:")
for pollutant, data in iaqi_data.items():
    print(f"{pollutant}: {data}")
    print(f"  Type of data for {pollutant}: {type(data)}")
    if isinstance(data, dict) and 'v' in data:
        print(f"  Actual value for {pollutant}: {data['v']}")
print('\n')

# Use dominant pollutant to get its actual value from iaqi
print(f"Dominant pollutant is: {dominant_pollutant}")
if dominant_pollutant in iaqi_data:
    dominant_pollutant_value = iaqi_data[dominant_pollutant]['v']
    print(f"Value of dominant pollutant ({dominant_pollutant}): {dominant_pollutant_value}")
else:
    print(f"Dominant pollutant {dominant_pollutant} not found in iaqi data")

print('\n')


# to access the dominant polutant for a different city, you would have to change the original request
# for example, this time we used requests.get(url, params={"token": token, "keyword": "montreal"})
# if you changed the keyword to a different city, for example 'beijing' you could get the weather data for that city. 
    

