import requests
import telebot
from random import randint

token = "сюда вставь свой токен от @BotFather"

API_URL = "https://pokeapi.co/api/v2/pokemon/{}"


class Pokemon:
    pokemons = {}

    def __init__(self, pokemon_trainer):
        self.pokemon_trainer = pokemon_trainer
        self.pokemon_number = randint(1, 1000)
        self.img = self.get_img()
        self.name = self.get_name()
        self.hp = randint(50, 100)
        self.power = randint(40, 70)
        self.ability = self.get_ability()
        Pokemon.pokemons[pokemon_trainer] = self

    def get_data(self):
        try:
            response = requests.get(API_URL.format(self.pokemon_number), timeout=5)
            if response.status_code == 200:
                return response.json()
        except requests.RequestException:
            pass
        return None

    def get_ability(self):
        data = self.get_data()
        if data:
            return data["abilities"][0]["ability"]["name"]
        return "неизвестная способность"

    def get_img(self):
        data = self.get_data()
        if data:
            return data["sprites"]["other"]["official-artwork"]["front_default"]
        return "https://imgbin.com/png/fchyigwZ/pikachu-pikachu-enjoying-a-mug-png"

    def get_name(self):
        data = self.get_data()
        if data:
            return data["forms"][0]["name"]
        return "Pikachu"

    def info(self):
        return (f"Имя твоего покемона: {self.name}\n"
                f"Способность: {self.ability}\n"
                f"HP: {self.hp}, Сила: {self.power}")

    def show_img(self):
        return self.img

    def attack(self, enemy):
        if isinstance(enemy, Wizard) and randint(1, 5) == 1:
            return "щит использован!"
        if enemy.hp > self.power:
            enemy.hp -= self.power
            return f"Сражение @{self.pokemon_trainer} с @{enemy.pokemon_trainer}"
        enemy.hp = 0
        return f"Победа @{self.pokemon_trainer} над @{enemy.pokemon_trainer}!"


class Wizard(Pokemon):
    def attack(self, enemy):
        return super().attack(enemy)


class Fighter(Pokemon):
    def attack(self, enemy):
        super_power = randint(5, 15)
        self.power += super_power
        result = super().attack(enemy)
        self.power -= super_power
        return f"{result}\nИспользована суператака: +{super_power}"


bot = telebot.TeleBot(token)


@bot.message_handler(commands=["go"])
def go(message):
    if message.from_user.username not in Pokemon.pokemons:
        chance = randint(1, 3)
        if chance == 1:
            pokemon = Pokemon(message.from_user.username)
        elif chance == 2:
            pokemon = Wizard(message.from_user.username)
        else:
            pokemon = Fighter(message.from_user.username)
        bot.send_message(message.chat.id, pokemon.info())
        bot.send_photo(message.chat.id, pokemon.show_img())
    else:
        bot.reply_to(message, "Ты уже создал себе покемона")


@bot.message_handler(commands=["attack"])
def attack_pok(message):
    if message.reply_to_message:
        attacker = message.from_user.username
        target = message.reply_to_message.from_user.username
        if attacker in Pokemon.pokemons and target in Pokemon.pokemons:
            result = Pokemon.pokemons[attacker].attack(Pokemon.pokemons[target])
            bot.send_message(message.chat.id, result)
        else:
            bot.reply_to(message, "У одного из вас нет покемона — создай его командой /go")
    else:
        bot.reply_to(message, "Ответь этой командой на сообщение того, кого хочешь атаковать")


bot.polling(none_stop=True)
