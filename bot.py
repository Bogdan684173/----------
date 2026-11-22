import random
import io
import re

import telebot

# Словник реакцій на настрій користувача
MOOD_REPLIES = {
    "втомився": "Не перевтомлюйся! 😊 Відпочинь трохи, ти це заслужив!",
    "радію": "Оце чудово! 😁 Нехай твій гарний настрій триває якомога довше!",
    "боюся": "Не хвилюйся! 💚 У тебе все вийде. Головне — вірити в себе!",
    "сумно": "Не засмучуйся! Після дощу завжди з'являється сонце! ☀️",
    "щасливий": "Супер! 😎 Ділися своїм позитивом з іншими!"
}

# Список стандартних відповідей
DEFAULT_REPLIES = [
    "Як справи, {name}? 😊",
    "Цікаво! Розкажи мені більше, {name}! 😁",
    "Чудово, {name}! Продовжуй!",
    "Я тебе слухаю, {name}! 👀",
    "Ого! Це цікаво, {name}! 🚀"
]

SECRET_WORD = "артефакт"

SECRET_REPLY = (
    "🗝️ Вітаю, шукачу свого покликання!\n\n"
    "Ти знайшов секретний артефакт — символ нових можливостей! ✨\n\n"
    "Пам'ятай: твоя майбутня професія не обов'язково має бути "
    "вже визначена. Досліджуй, пробуй нове, розвивай свої таланти "
    "і не бійся помилятися.\n\n"
    "🌟 Найважливіше відкриття — це зрозуміти, "
    "що тобі справді цікаво!\n\n"
    "А тепер продовжуй свою подорож до професії мрії! 🚀"
)


from PIL import Image, ImageDraw, ImageFont
from telebot import types

from config import BOT_TOKEN

bot = telebot.TeleBot(BOT_TOKEN)

QUESTIONS = (
    "Які доходи тобі подобаються",
    "Як ти хочеш заробляти",
    "Скільки ти хочеш заробляти",
    "Скільки днів на тиждень ти хочеш працювати",
    "тобі подобається музика",
    "де тобі комфортно",
    "Що тобі ближче: працювати з технікою та гаджетами, з текстами та цифрами, з людьми чи з живою природою?",
    "Яка атмосфера на робочому місці приваблює тебе найбільше: затишний офіс із комп'ютером, творча майстерня, лабораторія, відкритий простір чи робота «на ногах» у різних місцях?",
    "Що для тебе важливіше в командній роботі: бути лідером і вести всіх за собою, допомагати іншим розкрити їхній потенціал чи працювати самостійно у своєму темпі?",
    "Як ти ставишся до рутинних завдань: легко справляюся, якщо розумію загальну мету; віддаю перевагу різноманітності та постійним новим задачам; мені простіше, коли все чітко розписано за інструкціями?",
    "Який формат діяльності тобі ближчий: створювати щось матеріальне своїми руками (або на екрані), аналізувати інформацію та шукати закономірності чи спілкуватися і домовлятися з людьми?",
    "Наскільки для тебе важливий стабільний графік (наприклад, з 9 до 18)? Чи тобі ближчий гнучкий розклад та робота над проєктами?",
    "Чим ти найчастіше займаєшся у вільний час за власним бажанням? (Ігри/програмування, малювання/дизайн, читання/блогінг, спорт/активності, спілкування/організація заходів)",
    "Якби тобі запропонували безкоштовно пройти складний онлайн-курс на вихідних, яку тему ти б обрав? (Психологія та спілкування, маркетинг і бізнес, програмування та IT, мистецтво й медіа, точні науки)",
    "Як ти ставишся до публічних виступів або захисту проєктів перед аудиторією? Люблю виступати і заряджаюся від цього; мені нормально, якщо потрібно; намагаюся уникати цього за можливості.",
    "Що тобі цікавіше вивчати: як влаштована людина (її думки, здоров'я, поведінка) чи як влаштований навколишній світ (технології, природа, космос, економіка)?",
    "Чи любиш ти вигадувати щось нове (історії, дизайни, правила, ідеї)? Так, постійно генерую ідеї; люблю покращувати те, що вже створено іншими; віддаю перевагу діям за перевіреними алгоритмами.",
    "Наскільки тобі цікава сфера фінансів, грошей та підприємництва? Хочу розуміти, як працюють бізнеси та інвестиції; мені цікавіша творчість або користь для суспільства; поки не замислювався про це.",
    "Що для тебе означає «успіх у роботі»? Отримувати високу зарплату та визнання; створювати крутий продукт, яким пишаються; допомагати людям і змінювати світ на краще; мати багато вільного часу для життя.",
    "Як ти реагуєш на складні завдання та критику: сприймаю як виклик і стимул стати кращим; засмучуюся, але роблю висновки; беруся лише за те, що в мене гарантовано виходить.",
    "Що важливіше в майбутній професії: стабільність, надійність і соцпакет чи динаміка, ризик і можливість швидко вирости?",
    "Наскільки для тебе важливо бачити швидкий результат своєї роботи? (Наприклад, написав код — програма одразу запрацювала) чи ти готовий працювати над довгостроковими проєктами, результат яких з'явиться через місяці або роки?",
    "Уяви, що тобі доручили нудну, але важливу справу. Як ти вчиниш? Знайду спосіб зробити її цікавою або автоматизувати; зроблю через силу, бо треба; постараюся делегувати або домовитися про інше завдання.",
    "Наскільки сильно на твій вибір професії впливають поради батьків та друзів? Це головний орієнтир; я прислухаюся, але рішення приймаю сам; спираюся виключно на власні відчуття.",
    "Як ти відновлюєш сили після важкого дня: проводячи час на самоті (книги, ігри, серіали); спілкуючись із близькими друзями; займаючись спортом або активним відпочинком?",
    "Наскільки легко ти адаптуєшся до змін планів в останню хвилину? Легко перемикаюся; відчуваю стрес, але справляюся; мені потрібен час, щоб звикнути до нового.",
    "Ким ти бачиш себе через 5 років після закінчення навчання: досвідченим спеціалістом у великій компанії; засновником власного стартапу/проєкту; вільним фрилансером, який працює з будь-якої точки світу?",
    "Наскільки ти посидючий(а)? Можу годинами сидіти за одним завданням, не відволікаючись; швидко втомлююся від одноманітної діяльності та потребую перерв і зміни обстановки.",
    "Що тобі ближче: суворо дотримуватися правил чи встановлювати власні правила гри?",
    "Який головний критерій ти обереш, якщо доведеться обирати професію прямо зараз: «щоб було цікаво», «щоб багато платили», «щоб було легко знайти роботу» чи «щоб приносити користь людям»?",
)

ANSWER_BUTTONS = ("Так", "Ні", "Більше так", "Більше ні")


def choice_scores(yes, no):
    """Кнопка лишається відповіддю навіть на відкрите питання. «Більше» трохи сильніше."""
    def stronger(source):
        return {key: value + 1 for key, value in source.items()}

    return {
        "Так": dict(yes),
        "Більше так": stronger(yes),
        "Ні": dict(no),
        "Більше ні": stronger(no),
    }


# Індекс збігається з QUESTIONS. Вільний текст важить більше за кнопку.
BUTTON_SCORES = (
    choice_scores({"business": 2}, {"teacher": 2, "doctor": 1}),
    choice_scores({"designer": 2, "musician": 1}, {"programmer": 2, "doctor": 1}),
    choice_scores({"business": 2, "programmer": 2}, {"teacher": 2, "cook": 1}),
    choice_scores({"musician": 2, "designer": 2, "photographer": 1}, {"doctor": 2, "teacher": 2}),
    choice_scores({"musician": 4}, {"programmer": 2, "doctor": 1}),
    choice_scores({"programmer": 2, "designer": 2}, {"teacher": 2, "doctor": 2}),
    choice_scores({"programmer": 2}, {"teacher": 2, "psychologist": 1}),
    choice_scores({"designer": 2, "musician": 1}, {"programmer": 2}),
    choice_scores({"business": 2}, {"programmer": 2, "designer": 1}),
    choice_scores({"programmer": 2, "doctor": 1}, {"designer": 2, "photographer": 1}),
    choice_scores({"designer": 2, "programmer": 1}, {"teacher": 2, "psychologist": 1}),
    choice_scores({"teacher": 2, "doctor": 2}, {"designer": 2, "business": 1}),
    choice_scores({"programmer": 2}, {"teacher": 2, "psychologist": 1}),
    choice_scores({"programmer": 2}, {"psychologist": 2, "teacher": 1}),
    choice_scores({"teacher": 2, "musician": 2, "business": 1}, {"programmer": 2, "designer": 1}),
    choice_scores({"doctor": 2, "psychologist": 2}, {"programmer": 2, "ecologist": 1}),
    choice_scores({"designer": 2, "business": 1, "musician": 1}, {"programmer": 2, "doctor": 1}),
    choice_scores({"business": 2, "marketer": 1}, {"teacher": 2, "designer": 1}),
    choice_scores({"business": 2, "programmer": 1}, {"teacher": 2, "doctor": 1}),
    choice_scores({"business": 2, "programmer": 1}, {"teacher": 2}),
    choice_scores({"teacher": 2, "doctor": 2}, {"business": 2, "marketer": 1}),
    choice_scores({"programmer": 2, "cook": 1, "designer": 1}, {"doctor": 2, "teacher": 1}),
    choice_scores({"programmer": 2}, {"business": 2}),
    choice_scores({"teacher": 2, "doctor": 1}, {"designer": 2, "musician": 1}),
    choice_scores({"programmer": 2, "designer": 1}, {"teacher": 2, "psychologist": 1}),
    choice_scores({"business": 2, "photographer": 1}, {"teacher": 2, "doctor": 1}),
    choice_scores({"programmer": 2, "doctor": 1}, {"business": 2, "designer": 1}),
    choice_scores({"programmer": 2, "analyst": 2}, {"photographer": 2, "cook": 1}),
    choice_scores({"doctor": 2, "teacher": 2}, {"business": 2, "designer": 1}),
    choice_scores({"designer": 2, "musician": 1}, {"business": 2, "programmer": 1}),
)

PROFESSIONS = (
    {
        "id": "designer",
        "title": "Дизайнер",
        "bg": (148, 88, 20),
        "accent": (242, 196, 124),
        "short": "Краса і ясність теж можуть бути професією.",
        "description": (
            "Дизайнер робить речі приємними й зрозумілими: інтерфейси, плакати, "
            "одяг або простір. Тобі буде добре, якщо любиш колір, форму "
            "і маленькі покращення навколо."
        ),
    },
    {
        "id": "teacher",
        "title": "Вчитель",
        "bg": (24, 110, 62),
        "accent": (154, 214, 160),
        "short": "Пояснювати складне простими словами — теж талант.",
        "description": (
            "Вчитель бачить, як інша людина зростає. Це близько, якщо подобається "
            "спілкування, стабільний тиждень і радість від чужого «тепер зрозумів»."
        ),
    },
    {
        "id": "programmer",
        "title": "Програміст",
        "bg": (22, 64, 110),
        "accent": (118, 184, 232),
        "short": "Сайти, застосунки й ігри починаються з ідеї та коду.",
        "description": (
            "Програміст збирає зрозумілі речі з логіки: сайти, програми, ігри. "
            "Гарний шлях, якщо подобається спокійний ритм, точний результат "
            "і робота, яку часто можна робити з дому."
        ),
    },
    {
        "id": "musician",
        "title": "Музикант",
        "bg": (88, 42, 122),
        "accent": (186, 132, 214),
        "short": "Звук, сцена і пісні можуть стати твоєю роботою.",
        "description": (
            "Музикант перетворює слух і характер на справу: грає, пише пісні, "
            "виступає або зводить треки. Тобі пасує, якщо музика дає енергію "
            "і хочеться ділитися нею з людьми."
        ),
    },
    {
        "id": "doctor",
        "title": "Лікар",
        "bg": (16, 102, 92),
        "accent": (142, 214, 196),
        "short": "Турбота про здоров'я людей — довгий і теплий шлях.",
        "description": (
            "Лікар допомагає людям одужувати і береже здоров'я. Професія для тих, "
            "хто готовий спокійно вчитися і бути поруч, коли іншим потрібна опора."
        ),
    },
    {
        "id": "business",
        "title": "Підприємець",
        "bg": (122, 36, 36),
        "accent": (232, 150, 138),
        "short": "Власна справа дає змогу самому обрати спосіб заробітку.",
        "description": (
            "Підприємець будує справу і сам вирішує, які доходи йому близькі. "
            "Стане в пригоді цікавість до людей, сміливість пробувати "
            "і спокій після невдалих спроб."
        ),
    },
    {
        "id": "cook",
        "title": "Кухар",
        "bg": (166, 72, 18),
        "accent": (244, 186, 120),
        "short": "Смак, кухня і турбота про гостей можуть стати роботою.",
        "description": (
            "Кухар годує людей і вигадує смаки. Професія для тих, кому подобається "
            "рух, кухня і результат, який видно одразу на тарілці."
        ),
    },
    {
        "id": "photographer",
        "title": "Фотограф",
        "bg": (36, 52, 78),
        "accent": (168, 186, 210),
        "short": "Один кадр може розповісти цілу історію.",
        "description": (
            "Фотограф ловить людей, події й міста в кадрі. Пасує, якщо комфортно "
            "спостерігати, ходити в різні місця і розповідати без зайвих слів."
        ),
    },
    {
        "id": "psychologist",
        "title": "Психолог",
        "bg": (92, 58, 110),
        "accent": (214, 176, 214),
        "short": "Слухати людину і допомагати їй зрозуміти себе.",
        "description": (
            "Психолог працює з думками, почуттями і поведінкою. Тобі близько, "
            "якщо цікаво, чому люди чинять саме так, і хочеться підтримувати їх спокійно."
        ),
    },
    {
        "id": "analyst",
        "title": "Аналітик",
        "bg": (32, 74, 96),
        "accent": (150, 196, 210),
        "short": "Цифри й тексти складаються в ясну відповідь.",
        "description": (
            "Аналітик шукає закономірності в даних і пояснює, що з них випливає. "
            "Гарний шлях, якщо подобається точність, таблиці і спокійна увага до деталей."
        ),
    },
    {
        "id": "ecologist",
        "title": "Еколог",
        "bg": (28, 96, 58),
        "accent": (156, 206, 140),
        "short": "Жива природа може бути і інтересом, і професією.",
        "description": (
            "Еколог спостерігає за природою і шукає, як людині жити з нею бережно. "
            "Пасує, якщо тягне на відкритий простір, до рослин, тварин і довгих спостережень."
        ),
    },
    {
        "id": "marketer",
        "title": "Маркетолог",
        "bg": (128, 48, 72),
        "accent": (232, 150, 170),
        "short": "Ідея доходить до людей через історію і увагу.",
        "description": (
            "Маркетолог розповідає про продукт так, щоб його зрозуміли і захотіли. "
            "Стане в пригоді, якщо цікавлять люди, бізнес і вміння домовлятися."
        ),
    },
)

TEXT_RULES = (
    (("музик", "спів", "пісн", "гітар", "піанін", "концерт", "трек", "звук"), {"musician": 4}),
    (("програм", "код", "комп", "сайт", "python", "розроб", "іт", " it"), {"programmer": 4}),
    (("дизайн", "малю", "ілюстр", "колір", "креатив", "творч"), {"designer": 4}),
    (("лікар", "медиц", "здоров", "лікув", "клінік"), {"doctor": 4}),
    (("вчител", "навча", "школ", "урок", "дітям", "дітей"), {"teacher": 4}),
    (("бізнес", "підпр", "продаж", "стартап", "своє діло", "своєю справою"), {"business": 4}),
    (("кух", "готув", "їж", "рестор", "кухар", "смак"), {"cook": 4}),
    (("фото", "камер", "зйом", "зніма", "кадр"), {"photographer": 4}),
    (("вдома", "з дому", "віддал", "тихо", "кімнат"), {"programmer": 2, "designer": 2}),
    (("сцен", "публік", "зал"), {"musician": 3}),
    (("з людьми", "серед людей", "спілкув"), {"teacher": 2, "psychologist": 2}),
    (("природ", "вулиц", "подорож", "місто"), {"photographer": 2, "ecologist": 2}),
    (("висок", "велик дохід", "багатий", "зарплат"), {"business": 3, "programmer": 2}),
    (("стабіль", "соцпакет", "надійн"), {"teacher": 2, "doctor": 2}),
    (("психол", "поведінк", "думк"), {"psychologist": 4}),
    (("маркет", "інвестиц", "фінанс"), {"marketer": 3, "business": 3}),
    (("аналіз", "законом", "цифр", "таблиц"), {"analyst": 4}),
    (("еколог", "тварин", "рослин"), {"ecologist": 4}),
    (("спорт", "тренер", "активн"), {"photographer": 1, "cook": 1, "ecologist": 1}),
    (("фріланс", "фриланс", "стартап"), {"designer": 2, "business": 3, "programmer": 1}),
    (("гаджет", "технік", "технолог"), {"programmer": 4}),
)

# Додаткові слова саме для питання з варіантами. Індекс = номер у QUESTIONS.
QUESTION_RULES = (
    (),
    (),
    (),
    (),
    (),
    (
        (("дім", "вдома", "тихо", "офіс"), {"programmer": 2, "designer": 2}),
    ),
    (
        (("технік", "гаджет"), {"programmer": 4}),
        (("текст", "цифр"), {"analyst": 4}),
        (("люд",), {"teacher": 3, "psychologist": 3}),
        (("природ",), {"ecologist": 4, "photographer": 1}),
    ),
    (
        (("офіс", "комп"), {"programmer": 4, "analyst": 2}),
        (("майстер", "творч"), {"designer": 4, "musician": 2}),
        (("лаборатор",), {"doctor": 3, "analyst": 2, "ecologist": 2}),
        (("відкрит", "на ногах", "різних місц"), {"photographer": 3, "ecologist": 3, "cook": 2}),
    ),
    (
        (("лідер", "вести"), {"business": 4, "marketer": 2}),
        (("потенціал", "допомагати іншим"), {"teacher": 4, "psychologist": 3}),
        (("самостійн", "своєму темпі", "сам"), {"programmer": 3, "designer": 2, "analyst": 2}),
    ),
    (
        (("мету", "загальну мету"), {"programmer": 2, "doctor": 2}),
        (("різноманіт", "новим задач", "нові задач"), {"designer": 3, "photographer": 3, "marketer": 2}),
        (("інструкц", "розписано"), {"doctor": 3, "analyst": 2, "cook": 2}),
    ),
    (
        (("руками", "на екрані", "створюва"), {"designer": 3, "programmer": 3, "cook": 2}),
        (("аналіз", "законом", "інформац"), {"analyst": 4, "programmer": 2}),
        (("спілкув", "домовля"), {"teacher": 3, "marketer": 3, "psychologist": 2}),
    ),
    (
        (("стабільн", "9", "18", "графік"), {"teacher": 3, "doctor": 3}),
        (("гнучк", "проєкт", "проект"), {"designer": 3, "business": 2, "programmer": 2}),
    ),
    (
        (("ігр", "програмув"), {"programmer": 4}),
        (("малюв", "дизайн"), {"designer": 4}),
        (("читан", "блог", "блогінг"), {"teacher": 2, "marketer": 2, "psychologist": 2}),
        (("спорт", "актив"), {"ecologist": 2, "photographer": 2}),
        (("організац", "заходів", "спілкув"), {"teacher": 3, "marketer": 3}),
    ),
    (
        (("психол", "спілкув"), {"psychologist": 4, "teacher": 2}),
        (("маркет", "бізнес"), {"marketer": 4, "business": 3}),
        (("програмув", "it", " іт"), {"programmer": 4}),
        (("мистец", "медіа"), {"designer": 3, "musician": 3, "photographer": 2}),
        (("точн", "наук"), {"analyst": 3, "programmer": 2, "doctor": 2}),
    ),
    (
        (("люблю виступ", "зарядж"), {"teacher": 3, "musician": 3, "business": 2}),
        (("нормально",), {"teacher": 1, "marketer": 1}),
        (("уника",), {"programmer": 3, "analyst": 3, "designer": 1}),
    ),
    (
        (("людин", "думк", "здоров", "поведін"), {"psychologist": 4, "doctor": 3}),
        (("світ", "технолог", "природ", "космос", "економік"), {"programmer": 2, "ecologist": 3, "analyst": 2, "business": 2}),
    ),
    (
        (("іде", "генеру", "вигад"), {"designer": 3, "business": 2, "musician": 2}),
        (("покращ", "вже створ"), {"programmer": 3, "designer": 2}),
        (("алгоритм", "перевірен"), {"programmer": 3, "analyst": 3, "doctor": 1}),
    ),
    (
        (("бізнес", "інвестиц", "грош", "фінанс"), {"business": 4, "marketer": 2, "analyst": 2}),
        (("творч", "суспіль"), {"designer": 3, "teacher": 3, "musician": 1}),
        (("не замислю",), {"teacher": 2, "designer": 1}),
    ),
    (
        (("зарплат", "визнан"), {"business": 4, "programmer": 2}),
        (("продукт", "пиша"), {"programmer": 3, "designer": 3}),
        (("допомага", "світ на краще", "користь"), {"teacher": 3, "doctor": 3, "psychologist": 2}),
        (("вільн", "для життя"), {"designer": 2, "photographer": 2, "musician": 2}),
    ),
    (
        (("виклик", "кращим"), {"business": 3, "programmer": 2}),
        (("засмуч", "виснов"), {"teacher": 2, "psychologist": 2}),
        (("гарантовано",), {"cook": 2, "doctor": 2, "teacher": 1}),
    ),
    (
        (("стабіль", "соцпакет", "надійн"), {"teacher": 3, "doctor": 4}),
        (("динамік", "ризик", "вирост"), {"business": 4, "marketer": 3}),
    ),
    (
        (("швидк", "одразу", "код"), {"programmer": 4, "cook": 2, "designer": 2}),
        (("довгострок", "місяц", "роки"), {"doctor": 3, "teacher": 2, "ecologist": 2}),
    ),
    (
        (("автоматиз", "цікавою"), {"programmer": 4, "analyst": 2}),
        (("через силу", "бо треба"), {"doctor": 2, "teacher": 2}),
        (("делегув", "інше завдання"), {"business": 4, "marketer": 2}),
    ),
    (
        (("головний орієнтир", "батьк"), {"teacher": 2, "doctor": 2}),
        (("рішення приймаю сам", "прислуха"), {"programmer": 2, "business": 2}),
        (("власні відчуття", "виключно"), {"designer": 3, "musician": 2, "psychologist": 1}),
    ),
    (
        (("самот", "книг", "серіал", "ігри"), {"programmer": 3, "designer": 2, "analyst": 2}),
        (("друз", "близьк"), {"teacher": 3, "psychologist": 2}),
        (("спорт", "активн"), {"ecologist": 2, "photographer": 2}),
    ),
    (
        (("легко перемик",), {"business": 3, "marketer": 2, "photographer": 2}),
        (("стрес", "справляю"), {"teacher": 2, "doctor": 1}),
        (("потрібен час", "звикнути"), {"analyst": 2, "programmer": 2, "doctor": 1}),
    ),
    (
        (("компан", "спеціаліст"), {"programmer": 3, "analyst": 2, "doctor": 2}),
        (("стартап", "засновник"), {"business": 4, "marketer": 2}),
        (("фриланс", "фріланс", "будь-якої точки"), {"designer": 3, "programmer": 3, "photographer": 2}),
    ),
    (
        (("годинами", "не відволіка"), {"programmer": 3, "analyst": 3, "designer": 1}),
        (("втомлю", "перерв", "зміни обстанов"), {"photographer": 3, "cook": 2, "teacher": 2}),
    ),
    (
        (("дотримуватися правил", "суворо"), {"doctor": 3, "teacher": 2, "analyst": 2}),
        (("власні правила", "встановлюва"), {"business": 3, "designer": 3, "musician": 2}),
    ),
    (
        (("цікаво",), {"designer": 3, "musician": 2, "psychologist": 2}),
        (("платили", "багато плат"), {"business": 4, "programmer": 2}),
        (("легко знайти",), {"programmer": 2, "teacher": 2, "doctor": 2}),
        (("користь людям", "користь"), {"teacher": 3, "doctor": 3, "psychologist": 2}),
    ),
)

if not (len(QUESTIONS) == len(BUTTON_SCORES) == len(QUESTION_RULES)):
    raise RuntimeError("Кількість питань, кнопок і правил має збігатися")

RULES_TEXT = (
    "Привіт. Я поруч як інструктор із професій.\n"
    "Тут немає неправильних відповідей — є лише твої. Я підбадьорюю і допомагаю побачити напрям.\n\n"
    "Як улаштована розмова:\n"
    "1. На старті ти читаєш правила і натискаєш «Почати».\n"
    "2. Далі завжди є кнопки:\n"
    "   • Наступне питання\n"
    "   • Пропустити питання\n"
    "   • Так\n"
    "   • Ні\n"
    "   • Більше так\n"
    "   • Більше ні\n"
    "   • Написати свою відповідь\n"
    "3. На кожне питання можна натиснути кнопку і також написати відповідь своїми словами. "
    "Я запишу обидва варіанти.\n"
    "4. У кінці я надішлю картинки й опис професій, які тобі найближчі.\n\n"
    "Будь-яке питання можна пропустити. Я все одно доведу тебе до результату."
)

PRAISE = {
    "Так": "Так — це вже вибір. Я його записав.",
    "Ні": "Ні теж корисна підказка. Дякую за чесність.",
    "Більше так": "«Більше так» звучить упевнено. Записав.",
    "Більше ні": "Добре, що ти це відчув. Записав «більше ні».",
}

sessions = {}


def load_font(size, bold=False):
    path = r"C:\Windows\Fonts\arialbd.ttf" if bold else r"C:\Windows\Fonts\arial.ttf"
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()


def empty_answer():
    return {"button": None, "text": None, "skipped": False}


def new_session():
    return {
        "phase": "menu",
        "index": 0,
        "answers": [empty_answer() for _ in QUESTIONS],
        "awaiting_text": False,
    }


def get_session(chat_id):
    if chat_id not in sessions:
        sessions[chat_id] = new_session()
    return sessions[chat_id]


def menu_keyboard():
    keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.row("Почати", "Правила")
    return keyboard


def quiz_keyboard():
    keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.row("Наступне питання", "Пропустити питання")
    keyboard.row("Так", "Ні")
    keyboard.row("Більше так", "Більше ні")
    keyboard.row("Написати свою відповідь")
    return keyboard


def remembered(answer):
    parts = []
    if answer["button"]:
        parts.append(f"кнопка «{answer['button']}»")
    if answer["text"]:
        parts.append(f"твої слова: {answer['text']}")
    if not parts:
        return ""
    return "\n\nВже записано — " + " і ".join(parts) + "."


def send_question(chat_id):
    session = get_session(chat_id)
    index = session["index"]
    session["phase"] = "question"
    text = (
        f"Питання {index + 1} із {len(QUESTIONS)}\n\n"
        f"{QUESTIONS[index]}\n\n"
        "Натисни кнопку або напиши свою відповідь. Можна зробити і те, і те. "
        "Якщо в питанні є варіанти, напиши той, що тобі ближчий."
        f"{remembered(session['answers'][index])}"
    )
    bot.send_message(chat_id, text, reply_markup=quiz_keyboard())


def add_scores(scores, delta):
    for key, value in delta.items():
        scores[key] += value


def positive_mention(text, stem):
    start = 0
    found = False
    while True:
        index = text.find(stem, start)
        if index < 0:
            break
        found = True
        window = text[max(0, index - 16): index + len(stem) + 16]
        if re.search(r"(?<![а-яіїєґa-z])(не|ні)(?![а-яіїєґa-z])", window):
            return False
        start = index + len(stem)
    return found


def apply_text(scores, index, raw_text):
    text = f" {raw_text.lower()} "
    for stems, delta in TEXT_RULES:
        if any(positive_mention(text, stem) for stem in stems):
            add_scores(scores, delta)
    for stems, delta in QUESTION_RULES[index]:
        if any(positive_mention(text, stem) for stem in stems):
            add_scores(scores, delta)

    numbers = [int(item) for item in re.findall(r"\d+", text)]
    if index == 2 and numbers:
        if max(numbers) >= 50000:
            add_scores(scores, {"business": 3, "programmer": 2})
        elif max(numbers) <= 20000:
            add_scores(scores, {"teacher": 2, "cook": 2})
    if index == 3 and numbers:
        days = max(numbers)
        if days <= 3:
            add_scores(scores, {"musician": 3, "designer": 2, "photographer": 2})
        elif days >= 5:
            add_scores(scores, {"doctor": 2, "teacher": 2, "programmer": 2})
    if index == 4 and positive_mention(text, "музик"):
        add_scores(scores, {"musician": 2})


def rank_professions(answers):
    scores = {item["id"]: 0 for item in PROFESSIONS}
    for index, answer in enumerate(answers):
        if answer["skipped"]:
            continue
        if answer["button"]:
            add_scores(scores, BUTTON_SCORES[index].get(answer["button"], {}))
        if answer["text"]:
            apply_text(scores, index, answer["text"])
    ranked = sorted(PROFESSIONS, key=lambda item: scores[item["id"]], reverse=True)
    return ranked, scores


def wrap_text(draw, text, font, max_width):
    lines = []
    for paragraph in text.split("\n"):
        current = ""
        for word in paragraph.split():
            trial = word if not current else f"{current} {word}"
            if draw.textlength(trial, font=font) <= max_width:
                current = trial
            else:
                if current:
                    lines.append(current)
                current = word
        if current:
            lines.append(current)
    return lines


def draw_symbol(draw, profession_id, cx, cy):
    ink = "white"
    if profession_id == "musician":
        draw.text((cx, cy), "♪", font=load_font(120, True), fill=ink, anchor="mm")
    elif profession_id == "programmer":
        draw.rounded_rectangle((cx - 70, cy - 50, cx + 70, cy + 50), radius=10, outline=ink, width=8)
        draw.rectangle((cx - 28, cy + 50, cx + 28, cy + 68), outline=ink, width=6)
    elif profession_id == "designer":
        draw.ellipse((cx - 55, cy - 55, cx + 10, cy + 10), outline=ink, width=8)
        draw.polygon([(cx - 10, cy + 60), (cx + 70, cy + 60), (cx + 30, cy - 40)], outline=ink)
    elif profession_id == "doctor":
        draw.rectangle((cx - 18, cy - 60, cx + 18, cy + 60), fill=ink)
        draw.rectangle((cx - 60, cy - 18, cx + 60, cy + 18), fill=ink)
    elif profession_id == "teacher":
        draw.rounded_rectangle((cx - 70, cy - 40, cx + 70, cy + 45), radius=8, outline=ink, width=8)
        draw.line((cx, cy - 40, cx, cy + 45), fill=ink, width=6)
    elif profession_id == "business":
        draw.rectangle((cx - 60, cy + 10, cx - 25, cy + 55), fill=ink)
        draw.rectangle((cx - 15, cy - 20, cx + 20, cy + 55), fill=ink)
        draw.rectangle((cx + 30, cy - 50, cx + 65, cy + 55), fill=ink)
    elif profession_id == "cook":
        draw.ellipse((cx - 70, cy - 20, cx + 70, cy + 55), outline=ink, width=8)
        draw.arc((cx - 20, cy - 75, cx + 40, cy + 5), start=200, end=340, fill=ink, width=8)
    elif profession_id == "psychologist":
        draw.ellipse((cx - 62, cy - 28, cx - 6, cy + 28), outline=ink, width=8)
        draw.ellipse((cx + 6, cy - 28, cx + 62, cy + 28), outline=ink, width=8)
    elif profession_id == "analyst":
        draw.line((cx - 60, cy + 40, cx + 60, cy - 40), fill=ink, width=8)
        draw.ellipse((cx - 64, cy + 24, cx - 36, cy + 52), fill=ink)
        draw.ellipse((cx - 14, cy - 8, cx + 14, cy + 20), fill=ink)
        draw.ellipse((cx + 36, cy - 52, cx + 64, cy - 24), fill=ink)
    elif profession_id == "ecologist":
        draw.ellipse((cx - 20, cy - 70, cx + 55, cy + 20), outline=ink, width=8)
        draw.line((cx, cy + 70, cx, cy - 10), fill=ink, width=8)
    elif profession_id == "marketer":
        draw.polygon([(cx - 60, cy - 30), (cx + 10, cy - 55), (cx + 10, cy + 55), (cx - 60, cy + 30)], outline=ink)
        draw.rectangle((cx + 10, cy - 18, cx + 70, cy + 18), outline=ink, width=8)
    else:
        draw.rounded_rectangle((cx - 75, cy - 45, cx + 75, cy + 45), radius=16, outline=ink, width=8)
        draw.ellipse((cx - 28, cy - 28, cx + 28, cy + 28), outline=ink, width=8)
        draw.ellipse((cx - 10, cy - 10, cx + 10, cy + 10), fill=ink)


def render_profession(profession):
    image = Image.new("RGB", (1080, 640), profession["bg"])
    draw = ImageDraw.Draw(image)
    draw.ellipse((70, 100, 450, 480), fill=profession["accent"])
    draw_symbol(draw, profession["id"], 260, 290)
    title_font = load_font(58, True)
    body_font = load_font(32)
    draw.text((500, 150), profession["title"], font=title_font, fill="white")
    y = 250
    for line in wrap_text(draw, profession["short"], body_font, 520)[:4]:
        draw.text((500, y), line, font=body_font, fill=(247, 243, 234))
        y += 48
    buffer = io.BytesIO()
    image.save(buffer, format="PNG")
    buffer.seek(0)
    buffer.name = f"{profession['id']}.png"
    return buffer


def show_results(chat_id):
    session = get_session(chat_id)
    session["phase"] = "done"
    session["awaiting_text"] = False
    ranked, scores = rank_professions(session["answers"])
    top = ranked[:3]
    known = sum(scores.values())
    if known == 0:
        intro = (
            "Ти майже не лишив відповідей, і це теж нормально. "
            "Ось три теплі професії, з яких можна почати придивлятися."
        )
    else:
        intro = (
            "Дякую, що пройшов питання. Ось професії, які зараз тобі найближчі. "
            "Це підтримка, а не вирок: будь-яку з них можна спробувати маленьким кроком."
        )
    bot.send_message(chat_id, intro, reply_markup=menu_keyboard())
    for place, profession in enumerate(top, start=1):
        caption = (
            f"{place}. {profession['title']}\n\n"
            f"{profession['description']}\n\n"
            "Якщо відгукнулось — цього тижня подивись одне відео або поговори з людиною цієї справи."
        )
        bot.send_photo(chat_id, render_profession(profession), caption=caption)


def go_next(chat_id, skipped):
    session = get_session(chat_id)
    if session["phase"] != "question":
        bot.send_message(chat_id, "Натисни «Почати», і я поставлю перше питання.", reply_markup=menu_keyboard())
        return
    if skipped:
        session["answers"][session["index"]] = empty_answer()
        session["answers"][session["index"]]["skipped"] = True
    session["awaiting_text"] = False
    if session["index"] + 1 >= len(QUESTIONS):
        show_results(chat_id)
        return
    session["index"] += 1
    note = "Добре, це питання пропускаємо. Далі буде інше." if skipped else "Чудово, рухаємось далі. Ти справляєшся."
    bot.send_message(chat_id, note)
    send_question(chat_id)


@bot.message_handler(commands=["start"])
def handle_start(message):
    sessions[message.chat.id] = new_session()
    bot.send_message(message.chat.id, RULES_TEXT, reply_markup=menu_keyboard())


@bot.message_handler(func=lambda message: (message.text or "") == "Правила")
def handle_rules(message):
    session = get_session(message.chat.id)
    markup = quiz_keyboard() if session["phase"] == "question" else menu_keyboard()
    bot.send_message(message.chat.id, RULES_TEXT, reply_markup=markup)


@bot.message_handler(func=lambda message: (message.text or "") == "Почати")
def handle_begin(message):
    sessions[message.chat.id] = new_session()
    bot.send_message(
        message.chat.id,
        "Починаємо. Відповідай так, як відчуваєш: кнопкою, своїми словами або обома способами.",
    )
    send_question(message.chat.id)


@bot.message_handler(func=lambda message: (message.text or "") == "Наступне питання")
def handle_next(message):
    go_next(message.chat.id, skipped=False)


@bot.message_handler(func=lambda message: (message.text or "") == "Пропустити питання")
def handle_skip(message):
    go_next(message.chat.id, skipped=True)


@bot.message_handler(func=lambda message: (message.text or "") in ANSWER_BUTTONS)
def handle_choice(message):
    session = get_session(message.chat.id)
    if session["phase"] != "question":
        bot.send_message(message.chat.id, "Спочатку натисни «Почати». Я поставлю питання, і кнопки запрацюють.", reply_markup=menu_keyboard())
        return
    choice = message.text
    answer = session["answers"][session["index"]]
    answer["button"] = choice
    answer["skipped"] = False
    session["awaiting_text"] = False
    bot.send_message(
        message.chat.id,
        PRAISE[choice] + " Якщо хочеш, допиши відповідь своїми словами або натисни «Наступне питання».",
        reply_markup=quiz_keyboard(),
    )


@bot.message_handler(func=lambda message: (message.text or "") == "Написати свою відповідь")
def handle_write_prompt(message):
    session = get_session(message.chat.id)
    if session["phase"] != "question":
        bot.send_message(message.chat.id, "Натисни «Почати», тоді я запитаю і дочекаюсь твого тексту.", reply_markup=menu_keyboard())
        return
    session["awaiting_text"] = True
    bot.send_message(
        message.chat.id,
        "Напиши відповідь одним повідомленням. Я уважно прочитаю і підбадьорю.",
        reply_markup=quiz_keyboard(),
    )



@bot.message_handler(func=lambda message: True)
def handle_free_text(message):
    session = get_session(message.chat.id)

    text = (message.text or "").strip()
    lowered_text = text.lower()

    # 1. Перевірка секретного слова
    if lowered_text == SECRET_WORD:
        bot.send_message(message.chat.id, SECRET_REPLY)
        return

    # 2. Якщо користувач не проходить тест
    if session["phase"] != "question":
        user_name = message.from_user.first_name or "мандрівнику"

        # Перевірка настрою
        for mood, reply in MOOD_REPLIES.items():
            if mood in lowered_text:
                bot.send_message(message.chat.id, reply)
                return

        # Випадкова відповідь із персональним звертанням
        reply = random.choice(DEFAULT_REPLIES)

        bot.send_message(
            message.chat.id,
            reply.format(name=user_name)
        )
        return

    # 3. Оригінальна логіка відповідей на питання тесту
    if not text:
        bot.send_message(
            message.chat.id,
            "Напиши відповідь словами або обери кнопку під питанням.",
            reply_markup=quiz_keyboard()
        )
        return

    answer = session["answers"][session["index"]]
    answer["text"] = text
    answer["skipped"] = False
    session["awaiting_text"] = False

    bot.send_message(
        message.chat.id,
        "Дякую, я прочитав твою відповідь. "
        "Вона допоможе точніше підібрати професію. "
        "Можеш ще натиснути кнопку або перейти до наступного питання.",
        reply_markup=quiz_keyboard()
    )


if __name__ == "__main__":
    print("Бот успішно запущений і слухає повідомлення...")
    bot.polling()
