import requests
response = requests.get(
  'https://api.restcountries.com/countries/v5?q=canada',
  headers={'Authorization': 'Bearer rc_live_c4ceecb5dbe54f1f9a3be61699450ec5'}
)
data = response.json()



