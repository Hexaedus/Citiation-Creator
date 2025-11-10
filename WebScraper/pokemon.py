import requests

base_url = "https://pokeapi.co/api/v2/"

def get_pokemon(name):
    url = f"{base_url}pokemon/{name}"
    response = requests.get(url)
    poke_data = response.json()

    types = [item["type"]["name"] for item in poke_data["types"]]
    type_list = " / ".join(types)

    abilities = [item["ability"]["name"] for item in poke_data["abilities"]]
    abilities_list = ", ".join(abilities)

    if poke_data:
        print(f"Name: {poke_data["name"]}".upper())
        print(f"Typing: {type_list}.".upper())
        print(f"Abilities: {abilities_list}.".upper())


pokemon_name = input("Which Pokemon do you want to know about?")
get_pokemon(pokemon_name)