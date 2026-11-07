import json

data_json = open("ramps.json")
data_dict = json.load (data_json)


both = data_dict.items()
for k, v in both:
    print (f"{k}'s favorite ramp is the {v}! Tubular!")