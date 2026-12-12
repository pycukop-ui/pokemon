import telebot
from random import randint
import requests


class Pokemon:
    pokemons = {}

    # Инициализация объекта (конструктор)
    def __init__(self, pokemon_trainer):

        self.pokemon_trainer = pokemon_trainer

        self.pokemon_number = randint(1, 1000)
        self.img = self.get_img()
        self.name = self.get_name()
        self.ability = self.ability()
        self.version_group = self.version_group()
        Pokemon.pokemons[pokemon_trainer] = self


    def ability(self):
        url = f"https://pokeapi.co/api/v2/pokemon/{self.pokemon_number}"
        response = requests.get(url)

        if response.status_code == 200:
            data = response.json()
            return data["abilities"][0]["ability"]["name"]
        else:
            return "Pikachu ability"

    def level_learned(self):
      url = f"https://pokeapi.co/api/v2/pokemon/{self.pokemon_number}"
      response = requests.get(url)

      if response.status_code == 200:
          data = response.json()
          return data["moves"]["move"]["version_group_details"]["level_learned_at"]
      else:
          return "https://pokeapi.co/api/v2/pokemon/1/encounters"
def version_group(self):
      url = f"https://pokeapi.co/api/v2/pokemon/{self.pokemon_number}"
      response = requests.get(url)

      if response.status_code == 200:
          data = response.json()
          return data["moves"]["move"]["version_group_details"]["version_group"]
      else:
          return "https://pokeapi.co/api/v2/pokemon/1/encounters"





    
def get_img(self):
      url = f"https://pokeapi.co/api/v2/pokemon/{self.pokemon_number}"
      response = requests.get(url)

      if response.status_code == 200:
          data = response.json()
          return data["sprites"]["other"]["official-artwork"]["front_default"]
      else:
          return "https://imgbin.com/png/fchyigwZ/pikachu-pikachu-enjoying-a-mug-png"

    # Метод для получения имени покемона через API
def get_name(self):
        url = f"https://pokeapi.co/api/v2/pokemon/{self.pokemon_number}"
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            return data["forms"][0]["name"]
        else:
            return "Pikachu"

    # Метод класса для получения информации
def info(self):
        return f"Имя твоего покемона: {self.name}.\nСпособность: {self.ability}"

    # Метод класса для получения картинки покемона
def show_img(self):
        return self.img


token = 'Token'
bot = telebot.TeleBot(token)


@bot.message_handler(commands=["go"])
def go(message):
    if message.from_user.username not in Pokemon.pokemons.keys():
        pokemon = Pokemon(message.from_user.username)
        bot.send_message(message.chat.id, pokemon.info())
        bot.send_photo(message.chat.id, pokemon.show_img())
    else:
        bot.reply_to(message, "Ты уже создал себе покемона")


bot.polling(none_stop=True)