import requests
import json

url = "https://api.artic.edu/api/v1/artworks/"

headers = {
    "AIC-User-Agent": "museum-crawler (byumiguano@berklee.edu)",
    "User-Agent": "museum-crawler (byumiguano@berklee.edu)",
} 

search_term = input ("What are you looking for?")
min_year= int(input ("Select the min. year for your range"))
max_year = int(input ("Select the max year for your range"))

params = { 
	'q' : search_term,
	'fields' : "title,artist_display,date_display" 
}
response = requests.get(url, params=params, headers=headers)
data = response.json()

def format_and_print(data, min_year, max_year):
  art_data = data['data']
  
  for d in art_data: 
    title = d.get ('title')
    artist = d.get ('artist_display')
    year = int(d.get('date_display'))

    if min_year <= year <= max_year:
        print (f"{title} is by {artist} which was displayed in {year}")

format_and_print(data, min_year, max_year)