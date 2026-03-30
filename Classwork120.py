import requests

# Pick your Pokémon here
response = requests.get("https://pokeapi.co/api/v2/pokemon/gengar")
pokemon_data = response.json()

# Print name
print(pokemon_data["name"])

# Print weight
print(pokemon_data["weight"])

# Print abilities
for ability in pokemon_data["abilities"]:
    print(ability["ability"]["name"])

# Print image link
print(pokemon_data["sprites"]["front_default"])