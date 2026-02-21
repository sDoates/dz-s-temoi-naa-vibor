import json
import os

DATA_FILE = "gta_sa_cheats.json"

class Cheat:
    def __init__(self, code, effect, category, notes=""):
        self.id = None
        self.code = code.upper().strip()
        self.effect = effect.strip()
        self.category = category.strip()
        self.notes = notes.strip()

    def to_dict(self):
        return {
            "id": self.id,
            "code": self.code,
            "effect": self.effect,
            "category": self.category,
            "notes": self.notes
        }

    @staticmethod
    def from_dict(data):
        cheat = Cheat(data["code"], data["effect"], data["category"], data.get("notes", ""))
        cheat.id = data["id"]
        return cheat

class CheatDatabase:
    def __init__(self):
        self.cheats = []
        self.next_id = 1
        self.load_data()

    def load_data(self):
        if os.path.exists(DATA_FILE):
            try:
                with open(DATA_FILE, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self.cheats = [Cheat.from_dict(c) for c in data.get("cheats", [])]
                    self.next_id = data.get("next_id", 1)
                print(f"✓ Загружено {len(self.cheats)} читов")
            except (json.JSONDecodeError, KeyError) as e:
                print(f"⚠ Ошибка загрузки: {e}")
                self.cheats = []
                self.next_id = 1

    def save_data(self):
        try:
            data = {
                "cheats": [c.to_dict() for c in self.cheats],
                "next_id": self.next_id
            }
            with open(DATA_FILE, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            print("✓ Данные сохранены")
        except IOError as e:
            print(f"✗ Ошибка сохранения: {e}")

    def add_cheat(self, code, effect, category, notes=""):
        if not code or not effect or not category:
            print("✗ Все обязательные поля должны быть заполнены!")
            return False

        for cheat in self.cheats:
            if cheat.code == code.upper():
                print("✗ Чит с таким кодом уже существует!")
                return False

        cheat = Cheat(code, effect, category, notes)
        cheat.id = self.next_id
        self.cheats.append(cheat)
        self.next_id += 1
        print(f"✓ Чит добавлен с ID: {cheat.id}")
        return True

    def show_all(self):
        if not self.cheats:
            print("База пуста")
            return

        print("\n" + "="*90)
        print(f"{'ID':<4} {'Код':<15} {'Категория':<12} {'Эффект':<30} {'Примечание':<20}")
        print("="*90)
        for cheat in self.cheats:
            print(f"{cheat.id:<4} {cheat.code:<15} {cheat.category:<12} {cheat.effect:<30} {cheat.notes:<20}")
        print("="*90)
        print(f"Всего: {len(self.cheats)} читов")

    def get_cheat_by_id(self, cheat_id):
        for cheat in self.cheats:
            if cheat.id == cheat_id:
                return cheat
        return None

    def update_cheat(self, cheat_id, code=None, effect=None, category=None, notes=None):
        cheat = self.get_cheat_by_id(cheat_id)
        if not cheat:
            print(f"✗ Чит с ID {cheat_id} не найден!")
            return False

        if code:
            new_code = code.upper().strip()
            for c in self.cheats:
                if c.code == new_code and c.id != cheat_id:
                    print("✗ Чит с таким кодом уже существует!")
                    return False
            cheat.code = new_code

        if effect:
            cheat.effect = effect.strip()
        if category:
            cheat.category = category.strip()
        if notes is not None:
            cheat.notes = notes.strip()

        print("✓ Чит обновлен")
        return True

    def delete_cheat(self, cheat_id):
        cheat = self.get_cheat_by_id(cheat_id)
        if not cheat:
            print(f"✗ Чит с ID {cheat_id} не найден!")
            return False

        self.cheats.remove(cheat)
        print(f"✓ Чит ID {cheat_id} удален")
        return True

    def search_by_code(self, search_term):
        return [c for c in self.cheats if search_term.upper() in c.code]

    def search_by_effect(self, search_term):
        return [c for c in self.cheats if search_term.lower() in c.effect.lower()]

    def filter_by_category(self, category):
        return [c for c in self.cheats if c.category.lower() == category.lower()]

    def show_statistics(self):
        if not self.cheats:
            print("База пуста")
            return

        categories = {}
        for cheat in self.cheats:
            cat = cheat.category
            categories[cat] = categories.get(cat, 0) + 1

        print("\n📊 СТАТИСТИКА:")
        print(f"Всего читов: {len(self.cheats)}")
        print("\nПо категориям:")
        for cat, count in sorted(categories.items()):
            print(f"  {cat}: {count}")

def print_menu():
    print("\n" + "="*50)
    print("🎮 ХРАНИЛИЩЕ ЧИТОВ GTA: SAN ANDREAS")
    print("="*50)
    print("1. Показать все читы")
    print("2. Добавить чит")
    print("3. Изменить чит")
    print("4. Удалить чит")
    print("5. Поиск по коду")
    print("6. Поиск по эффекту")
    print("7. Фильтр по категории")
    print("8. Статистика")
    print("9. Сохранить")
    print("0. Выход")
    print("="*50)

def get_valid_input(prompt, allow_empty=False):
    while True:
        value = input(prompt).strip()
        if value or allow_empty:
            return value
        print("✗ Поле не может быть пустым!")

def get_valid_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("✗ Введите корректное число!")

def add_all_cheats(db):

    all_cheats = [
        # === ИГРОК ===
        ("HESOYAM", "Здоровье, броня, $250,000", "Игрок"),
        ("BAGUVIX", "Бессмертие (огнестрельное)", "Игрок"),
        ("CVWKXAM", "Бессмертие (полное)", "Игрок"),
        ("KANGAROO", "Суперпрыжок", "Игрок"),
        ("IAVENJQ", "Максимум здоровья", "Игрок"),
        ("AEDUWNV", "Бесконечная выносливость", "Игрок"),
        ("IOJUFZN", "Режим бунта", "Игрок"),
        ("PRIEBJ", "Соблазнение", "Игрок"),
        ("HELLOLADIES", "Максимум сексуальности", "Игрок"),
        ("BTCDBCB", "Толстый", "Игрок"),
        ("KVGYZQK", "Худой", "Игрок"),
        ("JYSDSOD", "Максимум мышечной массы", "Игрок"),
        ("OGXYSDP", "Средняя мышечная масса", "Игрок"),
        ("AJLOJYQY", "Пешеходы атакуют друг друга", "Игрок"),
        ("BAGOWPG", "Награда за голову", "Игрок"),
        ("FOOOXFT", "Все вооружены", "Игрок"),
        ("SZMAIMR", "Агрессивные водители", "Игрок"),
        ("MROEMZH", "Банды везде", "Игрок"),
        ("BIFBUZZ", "Банды контролируют улицы", "Игрок"),
        ("AFZLLQLL", "Солнечно", "Игрок"),
        ("ICIKPYH", "Очень солнечно", "Игрок"),
        ("ALNSFMZO", "Облачно", "Игрок"),
        ("AUIFRVQS", "Дождливо", "Игрок"),
        ("CFVFGMJ", "Туман", "Игрок"),
        ("YSOHNUL", "Быстрое время", "Игрок"),
        ("PPGWJHT", "Быстрая игра", "Игрок"),
        ("LIYOAAY", "Медленная игра", "Игрок"),

        # === ОРУЖИЕ ===
        ("LXGIWYL", "Набор оружия 1 (любитель)", "Оружие"),
        ("KJKSZPJ", "Набор оружия 2 (профи)", "Оружие"),
        ("UZUMYMW", "Набор оружия 3 (псих)", "Оружие"),
        ("NCSGDAG", "Стрельба на ходу", "Оружие"),
        ("OUIQDMW", "Прицеливание в машине", "Оружие"),

        # === ТРАНСПОРТ ===
        ("AIWPRTON", "Танк Rhino", "Транспорт"),
        ("ROCKETMAN", "Реактивный ранец", "Транспорт"),
        ("YECGAA", "Парашют", "Транспорт"),
        ("JUMPJET", "Самолёт Hydra", "Транспорт"),
        ("KGGGDKP", "Катер-амфибия", "Транспорт"),
        ("VROCKPOKEY", "Гоночная машина 1", "Транспорт"),
        ("VPJTQWV", "Гоночная машина 2", "Транспорт"),
        ("WHERESTHEFUN", "Гоночная машина 3", "Транспорт"),
        ("RIPAZHA", "Самолёт Stunt", "Транспорт"),
        ("MONSTERMASH", "Грузовик-монстр", "Транспорт"),
        ("PDNEJOH", "Гоночная машина 4", "Транспорт"),
        ("VTYQDSD", "Гоночная машина 5", "Транспорт"),
        ("FLYINGFISH", "Летающая машина", "Транспорт"),
        ("AMOMHRER", "Грузовик с прицепом", "Транспорт"),
        ("EEGCYXT", "Бульдозер", "Транспорт"),
        ("URKQSRK", "Гоночная машина 6", "Транспорт"),
        ("AGBDLCID", "Монстр-трак 2", "Транспорт"),
        ("OHDUDE", "Вертолёт Hunter", "Транспорт"),
        ("AKJJYGLC", "Квадроцикл", "Транспорт"),
        ("ITSALLBULL", "Бульдозер", "Транспорт"),
        ("CQZIJMB", "Грузовик-монстр", "Транспорт"),

        # === ПОЛИЦИЯ И РОЗЫСК ===
        ("TURNUPTHEHEAT", "+2 звезды розыска", "Полиция"),
        ("TURNDOWNTHEHEAT", "0 звёзд розыска", "Полиция"),
        ("BRINGITON", "6 звёзд розыска", "Полиция"),
        ("AEZAKMI", "Никогда не ловят", "Полиция"),
        ("YOUWONTTAKEMEALIVE", "2 звезды розыска", "Полиция"),

        # === СПЕЦИАЛЬНЫЕ ===
        ("SPEEDITUP", "Ускорение времени", "Специальные"),
        ("SLOWITDOWN", "Замедление времени", "Специальные"),
        ("NATURALTALENT", "Максимум навыков", "Специальные"),
        ("WORSHIPME", "Максимум уважения", "Специальные"),
        ("STATEOFEMERGENCY", "Хаос в городе", "Специальные"),
        ("TIMEFLIESWHENYOU", "Быстрое время", "Специальные"),
        ("BLUESUEDESHOES", "Элвис Пресли", "Специальные"),
        ("GOODBYECRUELWORLD", "Самоубийство", "Специальные"),
        ("PLEASANTLYWARM", "Солнечно", "Специальные"),
        ("TOODAMNHOT", "Очень солнечно", "Специальные"),
        ("GHOSTTOWN", "Меньше пешеходов", "Специальные"),
        ("NINJATOWN", "Ниндзя", "Специальные"),
        ("BUBBLECARS", "Машины в пузырях", "Специальные"),
        ("CRAZYTOWN", "Все сходят с ума", "Специальные"),
        ("GREENLIGHT", "Все светофоры зелёные", "Специальные"),
        ("GUSHTHEFISH", "Пешеходы в воде", "Специальные"),
        ("WHEELSONLYPLEASE", "Видны только колёса", "Специальные"),
        ("SEAWAYS", "Машины плавают", "Специальные"),
        ("EVERYONEISRICH", "Все богатые", "Специальные"),
        ("RUBBISHCARS", "Машины из мусора", "Специальные"),
        ("STAYSAFE", "Пешеходы добрые", "Специальные"),
        ("ONLYHOMIESALLOWED", "Только банды", "Специальные"),
        ("PROFESSIONALKILLER", "Набор убийцы", "Специальные"),
        ("THGLOJ", "Меньше трафика", "Специальные"),
        ("FVTMNBZ", "Только сельский транспорт", "Специальные"),
        ("BDGGGG", "Пешеходы с оружием", "Специальные"),
        ("ZSOXFSQ", "Замедление времени 2", "Специальные"),
        ("UNBELIEVABLESTUNTS", "Трюки", "Специальные"),
        ("STICKLIKEGLUE", "Замедление времени", "Специальные"),
        ("FLYINGTOSTAGE", "Самолёт", "Специальные"),
        ("AMOMHRER", "Танкер", "Специальные"),
        ("AKJJYGLC", "Квадроцикл", "Специальные"),
        ("GAMBLER", "Азарные игры", "Специальные"),
        ("BETTERNOTHANNOBODY", "Банды с оружием", "Специальные"),
        ("SURROUNDEDBYNIGGAS", "Банды вокруг", "Специальные"),
        ("DULLSKULL", "Пасхалка", "Специальные"),
    ]

    count = 0
    for code, effect, category in all_cheats:
        if db.add_cheat(code, effect, category):
            count += 1

    db.save_data()
    print(f"\n✓ Добавлено {count} уникальных читов в базу!")
    return count
def main():
    db = CheatDatabase()

    if not db.cheats:
        print("\n📥 База пуста. Загружаем все читы GTA: San Andreas...")
        add_all_cheats(db)

    while True:
        print_menu()
        choice = input("Выберите действие: ").strip()

        if choice == "1":
            db.show_all()

        elif choice == "2":
            print("\n📝 ДОБАВЛЕНИЕ ЧИТА:")
            code = get_valid_input("Код чита: ")
            effect = get_valid_input("Эффект: ")
            category = get_valid_input("Категория (оружие/транспорт/игрок/полиция/специальные): ")
            notes = get_valid_input("Примечание (необязательно): ", allow_empty=True)

            if db.add_cheat(code, effect, category, notes):
                db.save_data()

        elif choice == "3":
            print("\n✏️ ИЗМЕНЕНИЕ ЧИТА:")
            cheat_id = get_valid_int("ID чита для изменения: ")
            cheat = db.get_cheat_by_id(cheat_id)

            if cheat:
                print(f"Текущий: {cheat.code} - {cheat.effect}")
                print("(оставьте пустым для сохранения текущего значения)")
                code = get_valid_input(f"Новый код [{cheat.code}]: ", allow_empty=True)
                effect = get_valid_input(f"Новый эффект [{cheat.effect}]: ", allow_empty=True)
                category = get_valid_input(f"Новая категория [{cheat.category}]: ", allow_empty=True)
                notes = get_valid_input(f"Новое примечание [{cheat.notes}]: ", allow_empty=True)

                if db.update_cheat(cheat_id, code or None, effect or None,
                                   category or None, notes or None):
                    db.save_data()

        elif choice == "4":
            print("\n🗑️ УДАЛЕНИЕ ЧИТА:")
            cheat_id = get_valid_int("ID чита для удаления: ")
            if db.delete_cheat(cheat_id):
                db.save_data()

        elif choice == "5":
            search = get_valid_input("Введите часть кода: ")
            results = db.search_by_code(search)
            if results:
                print(f"\nНайдено: {len(results)}")
                for c in results:
                    print(f"  {c.id}: {c.code} - {c.effect}")
            else:
                print("✗ Ничего не найдено")

        elif choice == "6":
            search = get_valid_input("Введите текст эффекта: ")
            results = db.search_by_effect(search)
            if results:
                print(f"\nНайдено: {len(results)}")
                for c in results:
                    print(f"  {c.id}: {c.code} - {c.effect}")
            else:
                print("✗ Ничего не найдено")

        elif choice == "7":
            category = get_valid_input("Категория: ")
            results = db.filter_by_category(category)
            if results:
                print(f"\nНайдено: {len(results)} читов в категории '{category}'")
                for c in results:
                    print(f"  {c.id}: {c.code} - {c.effect}")
            else:
                print("✗ Ничего не найдено")

        elif choice == "8":
            db.show_statistics()

        elif choice == "9":
            db.save_data()

        elif choice == "0":
            print("\n👋 До свидания!")
            break

        else:
            print("✗ Неверная команда!")

        input("\nНажмите Enter для продолжения...")

if __name__ == "__main__":
    main()