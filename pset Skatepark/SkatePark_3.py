import json
data_json = open("skaters.json")
data_dict = json.load (data_json)


for skater in data_dict:
    skater_name = skater.get('name', 'key not found')
    skater_age = skater.get ('age', 'key not found')
    skate_experience = skater.get ('is_experienced', 'key not found')
    
    if (skater_age> 13 and skate_experience == True):
        print(f"Hi {skater_name}, welcome to the skate park!")
    

