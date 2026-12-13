country_names = input().split(", ")
capital_names = input().split(", ")
capitals = {country_names: capital_names for country_names,capital_names in zip(country_names,capital_names)}

for key,value in capitals.items():
    print(f"{key} -> {value}")