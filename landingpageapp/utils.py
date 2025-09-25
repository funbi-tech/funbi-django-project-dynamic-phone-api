import requests

def get_phone_data_from_api():
    url = "https://api.restful-api.dev/objects"
    response = requests.get(url)

    result = response.json()
    #print(result[0]['name'],"rr")
    #result[0]['name'],result[3]['data']['color'],result[3]['data']['price']

    return result[0]['name'],result[3]['data']['color'],result[3]['data']['price']