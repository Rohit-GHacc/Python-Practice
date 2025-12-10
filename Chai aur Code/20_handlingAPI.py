# install requests using pip first: pip3 install requests
import requests

def fetchData():
    url = 'https://api.freeapi.app/api/v1/public/randomusers/user/random'
    response = requests.get(url)
    # print(response)
    data = response.json()
    # print(data)
    if data['success'] == True and 'data' in data:
        name = data['data']['name']
        name = name['title'] +' '+ name['first'] + ' '+ name['last']
        country = data['data']['location']['country']
        return name,country
    else:
        raise Exception("Data not found")

def main():
    name , country =  fetchData()
    print(f"{name} from {country}")

if __name__ == '__main__':
    main()