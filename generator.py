#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Polsking — генератор сайта v11 (Native TTS + Huge Content).
Запуск: python3 polsking.py
"""

import base64
import json


def uri(svg: str) -> str:
    svg = " ".join(svg.split())
    return "data:image/svg+xml;base64," + base64.b64encode(svg.encode("utf-8")).decode("ascii")


# ─────────────────────────── SVG-ассеты ────────────────────────────

OVERLAYS = {
    "none": "",
    "glasses": "<path d='M 55 95 Q 78 110 100 95 Q 122 110 145 95' stroke='#1a1a1a' stroke-width='6' fill='none'/><circle cx='65' cy='105' r='18' fill='rgba(0,0,0,0.1)' stroke='#1a1a1a' stroke-width='4'/><circle cx='135' cy='105' r='18' fill='rgba(0,0,0,0.1)' stroke='#1a1a1a' stroke-width='4'/>",
    "tie": "<path d='M 95 150 L 105 150 L 110 180 L 100 195 L 90 180 Z' fill='#1cb0f6' stroke='#1899d6' stroke-width='2'/>",
    "cap": "<path d='M 50 45 C 50 10, 150 10, 150 45 Z' fill='#58cc02' stroke='#46a302' stroke-width='3'/><rect x='45' y='45' width='110' height='10' rx='5' fill='#46a302'/>",
    "top_hat": "<rect x='60' y='10' width='80' height='50' fill='#2c3e50'/><rect x='45' y='55' width='110' height='10' rx='5' fill='#1a252f'/><rect x='60' y='35' width='80' height='8' fill='#c8102e'/>",
    "bowtie": "<path d='M 100 160 L 70 145 L 70 175 Z' fill='#ff4b4b' stroke='#c8102e' stroke-width='2'/><path d='M 100 160 L 130 145 L 130 175 Z' fill='#ff4b4b' stroke='#c8102e' stroke-width='2'/><circle cx='100' cy='160' r='5' fill='#c8102e'/>",
    "monocle": "<circle cx='78' cy='105' r='20' fill='rgba(255,255,255,0.1)' stroke='#f5c842' stroke-width='4'/><path d='M 78 125 L 70 160' stroke='#f5c842' stroke-width='3'/>",
    "crown_rich": "<path d='M 45 62 L 60 15 L 80 45 L 100 5 L 120 45 L 140 15 L 155 62 Z' fill='#f5c842' stroke='#c8102e' stroke-width='3' stroke-linejoin='round'/><circle cx='100' cy='25' r='4' fill='#c8102e'/><circle cx='70' cy='30' r='4' fill='#1cb0f6'/><circle cx='130' cy='30' r='4' fill='#1cb0f6'/>",
    "santa": "<path d='M 40 50 Q 100 -20 160 50 L 140 60 Q 100 20 60 60 Z' fill='#ff4b4b'/><circle cx='160' cy='50' r='12' fill='#fff'/><rect x='40' y='50' width='120' height='15' rx='5' fill='#fff'/>",
    "cowboy": "<path d='M 40 60 Q 100 20 160 60 Q 170 60 170 70 Q 100 80 30 70 Q 30 60 40 60 Z' fill='#8b5a2b'/><path d='M 60 60 Q 100 10 140 60 Z' fill='#a0522d'/>",
    "headphones": "<path d='M 40 120 A 60 60 0 0 1 160 120' stroke='#333' stroke-width='10' fill='none'/><rect x='30' y='110' width='20' height='40' rx='10' fill='#333'/><rect x='150' y='110' width='20' height='40' rx='10' fill='#333'/>",
    "cat_ears": "<path d='M 50 50 L 30 10 L 80 40 Z' fill='#f5c842'/><path d='M 150 50 L 170 10 L 120 40 Z' fill='#f5c842'/>"
}

EAGLE_BASE_SVG = """<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 200 200'><circle cx='100' cy='115' r='72' fill='#fff' stroke='#c8102e' stroke-width='5'/><path d='M 55 62 L 68 28 L 84 50 L 100 20 L 116 50 L 132 28 L 145 62 Z' fill='#f5c842' stroke='#c8102e' stroke-width='3.5' stroke-linejoin='round'/><ellipse cx='78' cy='105' rx='10' ry='12' fill='#1a1a1a'/><ellipse cx='122' cy='105' rx='10' ry='12' fill='#1a1a1a'/><circle cx='81' cy='101' r='3.5' fill='#fff'/><circle cx='125' cy='101' r='3.5' fill='#fff'/><path d='M 86 128 L 100 158 L 114 128 Z' fill='#f5c842' stroke='#c8102e' stroke-width='3' stroke-linejoin='round'/><circle cx='58' cy='125' r='9' fill='#ffb3b3' opacity='0.55'/><circle cx='142' cy='125' r='9' fill='#ffb3b3' opacity='0.55'/>%%OVERLAY%%</svg>"""

HEART = """<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'><path d='M12 21.35l-1.45-1.32C5.4 15.36 2 12.28 2 8.5 2 5.42 4.42 3 7.5 3c1.74 0 3.41.81 4.5 2.09C13.09 3.81 14.76 3 16.5 3 19.58 3 22 5.42 22 8.5c0 3.78-3.4 6.86-8.55 11.54L12 21.35z' fill='#ff4b4b'/></svg>"""
STAR = """<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'><path d='M12 2l2.9 6.9 7.1.6-5.4 4.7 1.7 7.2L12 17.3l-6.3 4.1 1.7-7.2L2 9.5l7.1-.6z' fill='#ffc800'/></svg>"""
FLAME = """<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'><path d='M13 2c0 4-5 5-5 10a4 4 0 0 0 8 0c0-3-2-4-3-6 .9 0 2-.9 2-2-1 .9-2 .9-2 .9z' fill='#ff9600'/></svg>"""
SPEAKER = """<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='#1cb0f6'><path d='M3 9v6h4l5 5V4L7 9H3zm13.5 3c0-1.77-1.02-3.29-2.5-4.03v8.05c1.48-.73 2.5-2.25 2.5-4.02zM14 3.23v2.06c2.89.86 5 3.54 5 6.71s-2.11 5.85-5 6.71v2.06c4.01-.91 7-4.49 7-8.77s-2.99-7.86-7-8.77z'/></svg>"""
NEWS_ICON = """<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='currentColor'><path d='M20 3H4c-1.1 0-2 .9-2 2v14c0 1.1.9 2 2 2h16c1.1 0 2-.9 2-2V5c0-1.1-.9-2-2-2zM9 17H5v-2h4v2zm0-4H5v-2h4v2zm0-4H5V7h4v2zm10 8h-8v-2h8v2zm0-4h-8v-2h8v2zm0-4h-8V7h8v2z'/></svg>"""
SHOP_ICON = """<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='currentColor'><path d='M18 6h-2c0-2.21-1.79-4-4-4S8 3.79 8 6H6c-1.1 0-2 .9-2 2v12c0 1.1.9 2 2 2h12c1.1 0 2-.9 2-2V8c0-1.1-.9-2-2-2zm-6-2c1.1 0 2 .9 2 2h-4c0-1.1.9-2 2-2zm6 16H6V8h12v12z'/></svg>"""
BACK_ICON = """<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='currentColor'><path d='M20 11H7.83l5.59-5.59L12 4l-8 8 8 8 1.41-1.41L7.83 13H20v-2z'/></svg>"""

FLAG_PL = """<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 60 40'><defs><clipPath id='p'><rect width='60' height='40' rx='4'/></clipPath></defs><g clip-path='url(#p)'><rect width='60' height='20' fill='#fff'/><rect y='20' width='60' height='20' fill='#dc143c'/></g></svg>"""
FLAG_RU = """<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 60 40'><defs><clipPath id='r'><rect width='60' height='40' rx='4'/></clipPath></defs><g clip-path='url(#r)'><rect width='60' height='13.33' fill='#fff'/><rect y='13.33' width='60' height='13.34' fill='#0039a6'/><rect y='26.67' width='60' height='13.33' fill='#d52b1e'/></g></svg>"""
FLAG_GB = """<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 60 40'><defs><clipPath id='g'><rect width='60' height='40' rx='4'/></clipPath></defs><g clip-path='url(#g)'><rect width='60' height='40' fill='#012169'/><path d='M0 0L60 40M60 0L0 40' stroke='#fff' stroke-width='8'/><path d='M0 0L60 40M60 0L0 40' stroke='#c8102e' stroke-width='3'/><path d='M30 0V40M0 20H60' stroke='#fff' stroke-width='14'/><path d='M30 0V40M0 20H60' stroke='#c8102e' stroke-width='7'/></g></svg>"""

IMAGES = {
    "heart": uri(HEART), "star": uri(STAR), "flame": uri(FLAME),
    "speaker": uri(SPEAKER), "news_icon": uri(NEWS_ICON), "shop_icon": uri(SHOP_ICON),
    "back_icon": uri(BACK_ICON),
    "flag_pl": uri(FLAG_PL), "flag_ru": uri(FLAG_RU), "flag_gb": uri(FLAG_GB)
}

# ─────────────────────────── Контент ────────────────────────────

SHOP_ITEMS = [
    {"id": "glasses", "name": "Очки", "price": 100, "desc": "Умный вид"},
    {"id": "santa", "name": "Шапка Санты", "price": 150, "desc": "Праздник к нам приходит"},
    {"id": "bowtie", "name": "Бабочка", "price": 150, "desc": "Джентльмен"},
    {"id": "tie", "name": "Галстук", "price": 150, "desc": "Официальный стиль"},
    {"id": "cap", "name": "Кепка", "price": 200, "desc": "Спортивный стиль"},
    {"id": "cowboy", "name": "Шляпа", "price": 250, "desc": "Как у Индианы Джонса"},
    {"id": "top_hat", "name": "Цилиндр", "price": 250, "desc": "Магия"},
    {"id": "headphones", "name": "Наушники", "price": 300, "desc": "Меломан"},
    {"id": "monocle", "name": "Монокль", "price": 300, "desc": "Аристократ"},
    {"id": "cat_ears", "name": "Кошачьи ушки", "price": 400, "desc": "Ня"},
    {"id": "crown_rich", "name": "Корона+", "price": 500, "desc": "Король Польскинга"}
]

NEWS_DATA = {
    "ru": [
        {"topic": "Наука", "title": "Nowe odkrycie w Polsce", "text": "Naukowcy z Uniwersytetu Warszawskiego odkryli nowy gatunek grzyba w Puszczy Białowieskiej.", "trans": "Учёные из Варшавского университета обнаружили новый вид гриба в Беловежской пуще."},
        {"topic": "Спорт", "title": "Polska wygrywa mecz", "text": "Reprezentacja Polski w piłce nożnej wygrała wczorajszy mecz towarzyski 2:0.", "trans": "Сборная Польши по футболу выиграла вчерашний товарищеский матч со счётом 2:0."},
        {"topic": "Культура", "title": "Festiwal muzyczny", "text": "W Krakowie rozpoczął się coroczny festiwal muzyki klasycznej poświęcony Fryderykowi Chopinowi.", "trans": "В Кракове начался ежегодный фестиваль классической музыки, посвящённый Фредерику Шопену."},
        {"topic": "Технологии", "title": "Nowa aplikacja", "text": "Polska firma technologiczna stworzyła aplikację do nauki języków obcych.", "trans": "Польская технологическая компания создала приложение для изучения иностранных языков."}
    ],
    "en": [
        {"topic": "Science", "title": "New discovery in Poland", "text": "Scientists from the University of Warsaw have discovered a new species of fungus in the Białowieża Forest.", "trans": "Scientists from the University of Warsaw discovered a new fungus species in the Białowieża Forest."},
        {"topic": "Sports", "title": "Poland wins the match", "text": "The Polish national football team won yesterday's friendly match 2:0.", "trans": "The Polish national football team won yesterday's friendly match 2:0."},
        {"topic": "Culture", "title": "Music festival", "text": "The annual classical music festival dedicated to Fryderyk Chopin has begun in Krakow.", "trans": "The annual classical music festival dedicated to Fryderyk Chopin has begun in Krakow."},
        {"topic": "Tech", "title": "New app", "text": "A Polish tech company has created an app for learning foreign languages.", "trans": "A Polish tech company has created an app for learning foreign languages."}
    ]
}

COURSES = {
    "ru": {
        "sections": [
            {
                "title": "Секция 1: Начало пути",
                "units": [
                    {"title": "Основы", "lessons": [
                        {"title": "Приветствия", "exercises": [
                            {"type": "choice", "prompt": "Cześć", "answer": "Привет", "options": ["Привет", "Пока", "Спасибо"]},
                            {"type": "choice", "prompt": "Do widzenia", "answer": "До свидания", "options": ["До свидания", "Доброе утро", "Извините"]},
                            {"type": "translate", "prompt": "Доброе утро", "answer": "Dzień dobry", "bank": ["Dzień", "dobry", "Cześć", "do"]},
                        ]},
                        {"title": "Да и нет", "exercises": [
                            {"type": "choice", "prompt": "Tak", "answer": "Да", "options": ["Да", "Нет", "Может"]},
                            {"type": "translate", "prompt": "Да, спасибо", "answer": "Tak, dziękuję", "bank": ["Tak", "dziękuję", "proszę", "nie"]},
                        ]},
                        {"title": "Вежливость", "exercises": [
                            {"type": "choice", "prompt": "Przepraszam", "answer": "Извините", "options": ["Извините", "Спасибо", "Пожалуйста"]},
                            {"type": "translate", "prompt": "Пожалуйста", "answer": "Proszę", "bank": ["Proszę", "Dziękuję", "Tak", "Nie"]},
                        ]}
                    ]},
                    {"title": "Люди", "lessons": [
                        {"title": "Местоимения", "exercises": [
                            {"type": "choice", "prompt": "ja", "answer": "я", "options": ["я", "ты", "он"]},
                            {"type": "choice", "prompt": "ty", "answer": "ты", "options": ["ты", "я", "она"]},
                            {"type": "match", "prompt": "Соедини пары", "pairs": [["on", "он"], ["ona", "она"], ["my", "мы"]]},
                        ]},
                        {"title": "Знакомство", "exercises": [
                            {"type": "choice", "prompt": "Nazywam się", "answer": "Меня зовут", "options": ["Меня зовут", "Как дела", "До свидания"]},
                            {"type": "translate", "prompt": "Меня зовут Анна", "answer": "Nazywam się Anna", "bank": ["Nazywam", "się", "Anna", "jestem"]},
                        ]},
                        {"title": "Внешность", "exercises": [
                            {"type": "choice", "prompt": "wysoki", "answer": "высокий", "options": ["высокий", "низкий", "молодой"]},
                            {"type": "translate", "prompt": "молодая", "answer": "młoda", "bank": ["młoda", "stara", "wysoka", "niska"]},
                        ]}
                    ]},
                    {"title": "Семья", "lessons": [
                        {"title": "Родственники", "exercises": [
                            {"type": "match", "prompt": "Соедини пары", "pairs": [["mama", "мама"], ["tata", "папа"], ["brat", "брат"], ["siostra", "сестра"]]},
                            {"type": "translate", "prompt": "моя мама", "answer": "moja mama", "bank": ["moja", "mama", "tata", "brat"]},
                        ]},
                        {"title": "Дом", "exercises": [
                            {"type": "choice", "prompt": "dom", "answer": "дом", "options": ["дом", "квартира", "комната"]},
                            {"type": "choice", "prompt": "kuchnia", "answer": "кухня", "options": ["кухня", "ванная", "спальня"]},
                        ]},
                        {"title": "Домашние дела", "exercises": [
                            {"type": "choice", "prompt": "gotować", "answer": "готовить", "options": ["готовить", "убирать", "мыть"]},
                            {"type": "translate", "prompt": "я готовлю", "answer": "gotuję", "bank": ["gotuję", "sprzątam", "myję", "jem"]},
                        ]}
                    ]},
                    {"title": "Цвета", "lessons": [
                        {"title": "Основные цвета", "exercises": [
                            {"type": "choice", "prompt": "czerwony", "answer": "красный", "options": ["красный", "синий", "зелёный"]},
                            {"type": "translate", "prompt": "синий", "answer": "niebieski", "bank": ["niebieski", "czerwony", "zielony", "żółty"]},
                        ]},
                        {"title": "Оттенки", "exercises": [
                            {"type": "choice", "prompt": "różowy", "answer": "розовый", "options": ["розовый", "фиолетовый", "серый"]},
                            {"type": "match", "prompt": "Соедини пары", "pairs": [["czarny", "черный"], ["biały", "белый"], ["brązowy", "коричневый"]]},
                        ]},
                        {"title": "Согласование", "exercises": [
                            {"type": "choice", "prompt": "czerwone jabłko", "answer": "красное яблоко", "options": ["красное яблоко", "красный дом", "красная машина"]},
                            {"type": "translate", "prompt": "зелёная трава", "answer": "zielona trawa", "bank": ["zielona", "trawa", "zielony", "dom"]},
                        ]}
                    ]},
                    {"title": "Еда", "lessons": [
                        {"title": "Продукты", "exercises": [
                            {"type": "match", "prompt": "Соедини слова", "pairs": [["woda", "вода"], ["chleb", "хлеб"], ["mleko", "молоко"], ["ser", "сыр"]]},
                            {"type": "translate", "prompt": "вода и хлеб", "answer": "woda i chleb", "bank": ["woda", "i", "chleb", "mleko"]},
                        ]},
                        {"title": "Напитки", "exercises": [
                            {"type": "choice", "prompt": "herbata", "answer": "чай", "options": ["чай", "кофе", "сок"]},
                            {"type": "choice", "prompt": "kawa", "answer": "кофе", "options": ["кофе", "чай", "вода"]},
                        ]},
                        {"title": "В ресторане", "exercises": [
                            {"type": "choice", "prompt": "kelner", "answer": "официант", "options": ["официант", "повар", "меню"]},
                            {"type": "translate", "prompt": "Счёт, пожалуйста", "answer": "Rachunek, proszę", "bank": ["Rachunek", "proszę", "menu", "kelner"]},
                        ]}
                    ]},
                    {"title": "Одежда", "lessons": [
                        {"title": "Вещи", "exercises": [
                            {"type": "match", "prompt": "Соедини пары", "pairs": [["koszula", "рубашка"], ["spodnie", "штаны"], ["sukienka", "платье"], ["kurtka", "куртка"]]},
                            {"type": "translate", "prompt": "белая рубашка", "answer": "biała koszula", "bank": ["biała", "koszula", "czarna", "sukienka"]},
                        ]},
                        {"title": "Обувь", "exercises": [
                            {"type": "choice", "prompt": "buty", "answer": "обувь", "options": ["обувь", "шапка", "шарф"]},
                            {"type": "choice", "prompt": "czapka", "answer": "шапка", "options": ["шапка", "кепка", "шляпа"]},
                        ]},
                        {"title": "В магазине", "exercises": [
                            {"type": "translate", "prompt": "Сколько это стоит?", "answer": "Ile to kosztuje?", "bank": ["Ile", "to", "kosztuje", "gdzie"]},
                            {"type": "choice", "prompt": "przymierzalnia", "answer": "примерочная", "options": ["примерочная", "касса", "витрина"]},
                        ]}
                    ]},
                    {"title": "Погода", "lessons": [
                        {"title": "Явления", "exercises": [
                            {"type": "choice", "prompt": "słońce", "answer": "солнце", "options": ["солнце", "дождь", "снег"]},
                            {"type": "match", "prompt": "Соедини пары", "pairs": [["deszcz", "дождь"], ["śnieg", "снег"], ["wiatr", "ветер"]]},
                        ]},
                        {"title": "Температура", "exercises": [
                            {"type": "choice", "prompt": "ciepło", "answer": "тепло", "options": ["тепло", "холодно", "жарко"]},
                            {"type": "translate", "prompt": "Сегодня холодно", "answer": "Dzisiaj jest zimno", "bank": ["Dzisiaj", "jest", "zimno", "ciepło"]},
                        ]},
                        {"title": "Времена года", "exercises": [
                            {"type": "match", "prompt": "Соедини пары", "pairs": [["wiosna", "весна"], ["lato", "лето"], ["jesień", "осень"], ["zima", "зима"]]},
                            {"type": "choice", "prompt": "Lubię lato", "answer": "Я люблю лето", "options": ["Я люблю лето", "Я люблю зиму", "Я люблю весну"]},
                        ]}
                    ]},
                    {"title": "В городе", "lessons": [
                        {"title": "Места", "exercises": [
                            {"type": "match", "prompt": "Соедини пары", "pairs": [["sklep", "магазин"], ["szpital", "больница"], ["szkoła", "школа"], ["park", "парк"]]},
                            {"type": "translate", "prompt": "Я иду в магазин", "answer": "Idę do sklepu", "bank": ["Idę", "do", "sklepu", "sklep"]},
                        ]},
                        {"title": "Направления", "exercises": [
                            {"type": "choice", "prompt": "w lewo", "answer": "налево", "options": ["налево", "направо", "прямо"]},
                            {"type": "choice", "prompt": "prosto", "answer": "прямо", "options": ["прямо", "налево", "назад"]},
                        ]},
                        {"title": "Транспорт", "exercises": [
                            {"type": "choice", "prompt": "autobus", "answer": "автобус", "options": ["автобус", "трамвай", "метро"]},
                            {"type": "translate", "prompt": "Где автобусная остановка?", "answer": "Gdzie jest przystanek autobusowy?", "bank": ["Gdzie", "jest", "przystanek", "autobusowy"]},
                        ]}
                    ]}
                ]
            },
            {
                "title": "Секция 2: Уверенный пользователь",
                "units": [
                    {"title": "Числа", "lessons": [
                        {"title": "От 1 до 10", "exercises": [
                            {"type": "match", "prompt": "Соедини пары", "pairs": [["jeden", "1"], ["dwa", "2"], ["trzy", "3"], ["cztery", "4"]]},
                            {"type": "choice", "prompt": "pięć", "answer": "5", "options": ["5", "6", "7"]},
                        ]},
                        {"title": "От 11 до 20", "exercises": [
                            {"type": "choice", "prompt": "jedenaście", "answer": "11", "options": ["11", "12", "13"]},
                            {"type": "translate", "prompt": "двадцать", "answer": "dwadzieścia", "bank": ["dwadzieścia", "trzydzieści", "dziesięć", "piętnaście"]},
                        ]},
                        {"title": "Время", "exercises": [
                            {"type": "choice", "prompt": "godzina", "answer": "час", "options": ["час", "минута", "секунда"]},
                            {"type": "translate", "prompt": "Который час?", "answer": "Która godzina?", "bank": ["Która", "godzina", "minuta", "czas"]},
                        ]}
                    ]},
                    {"title": "Винительный", "lessons": [
                        {"title": "Biernik (Иметь)", "exercises": [
                            {"type": "choice", "prompt": "Mam kota", "answer": "У меня есть кот", "options": ["У меня есть кот", "У меня есть собака", "Я люблю кота"]},
                            {"type": "translate", "prompt": "У меня есть собака", "answer": "Mam psa", "bank": ["Mam", "psa", "kota", "kot"]},
                        ]},
                        {"title": "Biernik (Действия)", "exercises": [
                            {"type": "translate", "prompt": "Я пью кофе", "answer": "Piję kawę", "bank": ["Piję", "kawę", "kawa", "mam"]},
                            {"type": "choice", "prompt": "Jem chleb", "answer": "Я ем хлеб", "options": ["Я ем хлеб", "Я пью воду", "Я вижу хлеб"]},
                        ]},
                        {"title": "Biernik (Видеть)", "exercises": [
                            {"type": "choice", "prompt": "Czytam książkę", "answer": "Я читаю книгу", "options": ["Я читаю книгу", "Я пишу книгу", "Я вижу книгу"]},
                            {"type": "translate", "prompt": "Я вижу дом", "answer": "Widzę dom", "bank": ["Widzę", "dom", "mam", "czytam"]},
                        ]}
                    ]},
                    {"title": "Путешествия", "lessons": [
                        {"title": "Транспорт", "exercises": [
                            {"type": "match", "prompt": "Соедини пары", "pairs": [["pociąg", "поезд"], ["samolot", "самолет"], ["autobus", "автобус"]]},
                            {"type": "choice", "prompt": "Idę na dworzec", "answer": "Я иду на вокзал", "options": ["Я иду на вокзал", "Я иду в аэропорт", "Я иду домой"]}
                        ]},
                        {"title": "Отель", "exercises": [
                            {"type": "choice", "prompt": "rezerwacja", "answer": "бронирование", "options": ["бронирование", "ключ", "номер"]},
                            {"type": "translate", "prompt": "У меня есть бронь", "answer": "Mam rezerwację", "bank": ["Mam", "rezerwację", "hotel", "klucz"]},
                        ]},
                        {"title": "Аэропорт", "exercises": [
                            {"type": "choice", "prompt": "walizka", "answer": "чемодан", "options": ["чемодан", "билет", "паспорт"]},
                            {"type": "translate", "prompt": "Где мой багаж?", "answer": "Gdzie jest mój bagaż?", "bank": ["Gdzie", "jest", "mój", "bagaż"]},
                        ]}
                    ]},
                    {"title": "Творительный", "lessons": [
                        {"title": "Narzędnik (Кем быть)", "exercises": [
                            {"type": "choice", "prompt": "Jestem studentem", "answer": "Я студент", "options": ["Я студент", "Я врач", "Я учитель"]},
                            {"type": "translate", "prompt": "Я врач", "answer": "Jestem lekarzem", "bank": ["Jestem", "lekarzem", "studentem", "nauczycielem"]},
                        ]},
                        {"title": "Narzędnik (Интерес)", "exercises": [
                            {"type": "translate", "prompt": "Я интересуюсь спортом", "answer": "Interesuję się sportem", "bank": ["Interesuję", "się", "sportem", "sport"]},
                            {"type": "choice", "prompt": "Interesuję się muzyką", "answer": "Я интересуюсь музыкой", "options": ["Я интересуюсь музыкой", "Я слушаю музыку", "Я играю музыку"]},
                        ]},
                        {"title": "Narzędnik (С кем)", "exercises": [
                            {"type": "choice", "prompt": "Idę z psem", "answer": "Я иду с собакой", "options": ["Я иду с собакой", "Я иду с котом", "Я иду домой"]},
                            {"type": "translate", "prompt": "с другом", "answer": "z kolegą", "bank": ["z", "kolegą", "kolega", "psem"]},
                        ]}
                    ]},
                    {"title": "Профессии", "lessons": [
                        {"title": "Кем работать", "exercises": [
                            {"type": "match", "prompt": "Соедини пары", "pairs": [["lekarz", "врач"], ["nauczyciel", "учитель"], ["kucharz", "повар"]]},
                            {"type": "choice", "prompt": "Jestem lekarzem", "answer": "Я врач", "options": ["Я врач", "Я учитель", "Я повар"]},
                        ]},
                        {"title": "Офис", "exercises": [
                            {"type": "choice", "prompt": "komputer", "answer": "компьютер", "options": ["компьютер", "стол", "стул"]},
                            {"type": "translate", "prompt": "Я работаю в офисе", "answer": "Pracuję w biurze", "bank": ["Pracuję", "w", "biurze", "domu"]},
                        ]},
                        {"title": "Животные", "exercises": [
                            {"type": "match", "prompt": "Соедини пары", "pairs": [["pies", "собака"], ["kot", "кот"], ["koń", "лошадь"], ["ptak", "птица"]]},
                            {"type": "translate", "prompt": "Я люблю собак", "answer": "Kocham psy", "bank": ["Kocham", "psy", "koty", "ptaki"]},
                        ]}
                    ]},
                    {"title": "Хобби", "lessons": [
                        {"title": "Спорт", "exercises": [
                            {"type": "choice", "prompt": "grać w piłkę", "answer": "играть в футбол", "options": ["играть в футбол", "играть в теннис", "плавать"]},
                            {"type": "translate", "prompt": "Я люблю плавать", "answer": "Lubię pływać", "bank": ["Lubię", "pływać", "grać", "biegać"]},
                        ]},
                        {"title": "Музыка", "exercises": [
                            {"type": "choice", "prompt": "słuchać muzyki", "answer": "слушать музыку", "options": ["слушать музыку", "играть на гитаре", "петь"]},
                            {"type": "translate", "prompt": "Я играю на гитаре", "answer": "Gram na gitarze", "bank": ["Gram", "na", "gitarze", "słucham"]},
                        ]},
                        {"title": "Чтение", "exercises": [
                            {"type": "choice", "prompt": "książka", "answer": "книга", "options": ["книга", "газета", "журнал"]},
                            {"type": "translate", "prompt": "Я читаю книгу", "answer": "Czytam książkę", "bank": ["Czytam", "książkę", "gazetę", "piszę"]},
                        ]}
                    ]}
                ]
            },
            {
                "title": "Секция 3: Продвинутый польский",
                "units": [
                    {"title": "Прошедшее время", "lessons": [
                        {"title": "Мужской род", "exercises": [
                            {"type": "choice", "prompt": "byłem", "answer": "я был", "options": ["я был", "я была", "ты был"]},
                            {"type": "translate", "prompt": "Я был в магазине", "answer": "Byłem w sklepie", "bank": ["Byłem", "w", "sklepie", "była"]},
                        ]},
                        {"title": "Женский род", "exercises": [
                            {"type": "choice", "prompt": "byłam", "answer": "я была", "options": ["я была", "я был", "она была"]},
                            {"type": "translate", "prompt": "Она читала книгу", "answer": "Ona czytała książkę", "bank": ["Ona", "czytała", "książkę", "czytał"]},
                        ]},
                        {"title": "Множественное число", "exercises": [
                            {"type": "choice", "prompt": "byliśmy", "answer": "мы были", "options": ["мы были", "вы были", "они были"]},
                            {"type": "translate", "prompt": "Они пошли домой", "answer": "Poszli do domu", "bank": ["Poszli", "do", "domu", "poszły"]},
                        ]}
                    ]},
                    {"title": "Будущее время", "lessons": [
                        {"title": "Планы", "exercises": [
                            {"type": "choice", "prompt": "będę", "answer": "я буду", "options": ["я буду", "ты будешь", "он будет"]},
                            {"type": "translate", "prompt": "Я буду читать", "answer": "Będę czytać", "bank": ["Będę", "czytać", "czytałem", "będziesz"]},
                        ]},
                        {"title": "Собираться", "exercises": [
                            {"type": "choice", "prompt": "zamierzam", "answer": "я собираюсь", "options": ["я собираюсь", "я хочу", "я должен"]},
                            {"type": "translate", "prompt": "Я собираюсь поехать в Польшу", "answer": "Zamierzam pojechać do Polski", "bank": ["Zamierzam", "pojechać", "do", "Polski"]},
                        ]},
                        {"title": "Вероятность", "exercises": [
                            {"type": "choice", "prompt": "może", "answer": "может быть", "options": ["может быть", "точно", "никогда"]},
                            {"type": "translate", "prompt": "Возможно, пойдёт дождь", "answer": "Może będzie padać", "bank": ["Może", "będzie", "padać", "jest"]},
                        ]}
                    ]},
                    {"title": "Родительный", "lessons": [
                        {"title": "Dopełniacz (Отсутствие)", "exercises": [
                            {"type": "choice", "prompt": "Nie ma mleka", "answer": "Нет молока", "options": ["Нет молока", "Есть молоко", "Я пью молоко"]},
                            {"type": "translate", "prompt": "У меня нет времени", "answer": "Nie mam czasu", "bank": ["Nie", "mam", "czasu", "czas"]},
                        ]},
                        {"title": "Dopełniacz (Из чего)", "exercises": [
                            {"type": "choice", "prompt": "z Polski", "answer": "из Польши", "options": ["из Польши", "в Польше", "в Польшу"]},
                            {"type": "translate", "prompt": "Чашка чая", "answer": "Filiżanka herbaty", "bank": ["Filiżanka", "herbaty", "herbata", "kawa"]},
                        ]},
                        {"title": "Dopełniacz (Принадлежность)", "exercises": [
                            {"type": "choice", "prompt": "dom ojca", "answer": "дом отца", "options": ["дом отца", "дом отцу", "дом с отцом"]},
                            {"type": "translate", "prompt": "Книга брата", "answer": "Książka brata", "bank": ["Książka", "brata", "brat", "siostry"]},
                        ]}
                    ]},
                    {"title": "Дательный", "lessons": [
                        {"title": "Celownik (Кому)", "exercises": [
                            {"type": "choice", "prompt": "Daję mu", "answer": "Я даю ему", "options": ["Я даю ему", "Я вижу его", "Я с ним"]},
                            {"type": "translate", "prompt": "Я помогаю маме", "answer": "Pomagam mamie", "bank": ["Pomagam", "mamie", "mama", "bratu"]},
                        ]},
                        {"title": "Celownik (Нравится)", "exercises": [
                            {"type": "choice", "prompt": "Podoba mi się", "answer": "Мне нравится", "options": ["Мне нравится", "Я нравлюсь", "Ему нравится"]},
                            {"type": "translate", "prompt": "Мне нравится этот дом", "answer": "Podoba mi się ten dom", "bank": ["Podoba", "mi", "się", "ten", "dom"]},
                        ]},
                        {"title": "Celownik (Предлоги)", "exercises": [
                            {"type": "choice", "prompt": "dzięki tobie", "answer": "благодаря тебе", "options": ["благодаря тебе", "из-за тебя", "с тобой"]},
                            {"type": "translate", "prompt": "Я иду к врачу", "answer": "Idę do lekarza", "bank": ["Idę", "do", "lekarza", "lekarz"]},
                        ]}
                    ]},
                    {"title": "Предложный", "lessons": [
                        {"title": "Miejscownik (Где)", "exercises": [
                            {"type": "choice", "prompt": "w Warszawie", "answer": "в Варшаве", "options": ["в Варшаве", "в Варшаву", "из Варшавы"]},
                            {"type": "translate", "prompt": "Я живу в Польше", "answer": "Mieszkam w Polsce", "bank": ["Mieszkam", "w", "Polsce", "Polska"]},
                        ]},
                        {"title": "Miejscownik (О чем)", "exercises": [
                            {"type": "choice", "prompt": "myślę o tobie", "answer": "я думаю о тебе", "options": ["я думаю о тебе", "я говорю с тобой", "я иду к тебе"]},
                            {"type": "translate", "prompt": "Мы говорим о работе", "answer": "Rozmawiamy o pracy", "bank": ["Rozmawiamy", "o", "pracy", "praca"]},
                        ]},
                        {"title": "Miejscownik (На чем)", "exercises": [
                            {"type": "choice", "prompt": "na stole", "answer": "на столе", "options": ["на столе", "на стол", "со стола"]},
                            {"type": "translate", "prompt": "Книга на полке", "answer": "Książka na półce", "bank": ["Książka", "na", "półce", "półka"]},
                        ]}
                    ]}
                ]
            },
            {
                "title": "Секция 4: Специализация",
                "units": [
                    {"title": "Бизнес", "lessons": [
                        {"title": "Офис", "exercises": [
                            {"type": "choice", "prompt": "spotkanie", "answer": "встреча", "options": ["встреча", "проект", "фирма"]},
                            {"type": "translate", "prompt": "У меня встреча", "answer": "Mam spotkanie", "bank": ["Mam", "spotkanie", "projekt", "firma"]},
                        ]},
                        {"title": "Работа", "exercises": [
                            {"type": "choice", "prompt": "pracować", "answer": "работать", "options": ["работать", "отдыхать", "учиться"]},
                            {"type": "translate", "prompt": "Я работаю в фирме", "answer": "Pracuję w firmie", "bank": ["Pracuję", "w", "firmie", "biurze"]},
                        ]},
                        {"title": "Деньги", "exercises": [
                            {"type": "choice", "prompt": "pieniądze", "answer": "деньги", "options": ["деньги", "банк", "карта"]},
                            {"type": "translate", "prompt": "У меня нет денег", "answer": "Nie mam pieniędzy", "bank": ["Nie", "mam", "pieniędzy", "pieniądze"]},
                        ]}
                    ]},
                    {"title": "Здоровье", "lessons": [
                        {"title": "Симптомы", "exercises": [
                            {"type": "choice", "prompt": "ból głowy", "answer": "головная боль", "options": ["головная боль", "боль в животе", "температура"]},
                            {"type": "translate", "prompt": "У меня болит голова", "answer": "Boli mnie głowa", "bank": ["Boli", "mnie", "głowa", "brzuch"]},
                        ]},
                        {"title": "Врач", "exercises": [
                            {"type": "choice", "prompt": "lekarstwo", "answer": "лекарство", "options": ["лекарство", "рецепт", "больница"]},
                            {"type": "translate", "prompt": "Я иду к врачу", "answer": "Idę do lekarza", "bank": ["Idę", "do", "lekarza", "szpitala"]},
                        ]},
                        {"title": "Тело", "exercises": [
                            {"type": "match", "prompt": "Соедини пары", "pairs": [["głowa", "голова"], ["ręka", "рука"], ["noga", "нога"], ["oko", "глаз"]]},
                            {"type": "translate", "prompt": "У меня длинные ноги", "answer": "Mam długie nogi", "bank": ["Mam", "długie", "nogi", "ręce"]},
                        ]}
                    ]},
                    {"title": "Эмоции", "lessons": [
                        {"title": "Чувства", "exercises": [
                            {"type": "choice", "prompt": "szczęśliwy", "answer": "счастливый", "options": ["счастливый", "грустный", "злой"]},
                            {"type": "translate", "prompt": "Я очень счастлив", "answer": "Jestem bardzo szczęśliwy", "bank": ["Jestem", "bardzo", "szczęśliwy", "smutny"]},
                        ]},
                        {"title": "Характер", "exercises": [
                            {"type": "choice", "prompt": "mądry", "answer": "умный", "options": ["умный", "глупый", "добрый"]},
                            {"type": "match", "prompt": "Соедини пары", "pairs": [["miły", "милый"], ["zły", "злой"], ["wesoły", "веселый"]]},
                        ]},
                        {"title": "Реакции", "exercises": [
                            {"type": "choice", "prompt": "Boję się", "answer": "Я боюсь", "options": ["Я боюсь", "Я радуюсь", "Я злюсь"]},
                            {"type": "translate", "prompt": "Не бойся", "answer": "Nie bój się", "bank": ["Nie", "bój", "się", "jest"]},
                        ]}
                    ]},
                    {"title": "Технологии", "lessons": [
                        {"title": "Гаджеты", "exercises": [
                            {"type": "choice", "prompt": "telefon", "answer": "телефон", "options": ["телефон", "компьютер", "планшет"]},
                            {"type": "translate", "prompt": "Мой телефон сломался", "answer": "Mój telefon się zepsuł", "bank": ["Mój", "telefon", "się", "zepsuł"]},
                        ]},
                        {"title": "Интернет", "exercises": [
                            {"type": "choice", "prompt": "internet", "answer": "интернет", "options": ["интернет", "сайт", "пароль"]},
                            {"type": "translate", "prompt": "Нет доступа к интернету", "answer": "Brak dostępu do internetu", "bank": ["Brak", "dostępu", "do", "internetu"]},
                        ]},
                        {"title": "Действия", "exercises": [
                            {"type": "choice", "prompt": "pobierać", "answer": "скачивать", "options": ["скачивать", "загружать", "удалять"]},
                            {"type": "translate", "prompt": "Я скачиваю файл", "answer": "Pobieram plik", "bank": ["Pobieram", "plik", "wysyłam", "katalog"]},
                        ]}
                    ]},
                    {"title": "Природа", "lessons": [
                        {"title": "Пейзажи", "exercises": [
                            {"type": "match", "prompt": "Соедини пары", "pairs": [["góry", "горы"], ["morze", "море"], ["las", "лес"], ["jezioro", "озеро"]]},
                            {"type": "translate", "prompt": "Я люблю горы", "answer": "Kocham góry", "bank": ["Kocham", "góry", "morze", "las"]},
                        ]},
                        {"title": "Растения", "exercises": [
                            {"type": "choice", "prompt": "drzewo", "answer": "дерево", "options": ["дерево", "цветок", "трава"]},
                            {"type": "translate", "prompt": "Красивые цветы", "answer": "Piękne kwiaty", "bank": ["Piękne", "kwiaty", "drzewa", "trawa"]},
                        ]},
                        {"title": "Животные", "exercises": [
                            {"type": "choice", "prompt": "niedźwiedź", "answer": "медведь", "options": ["медведь", "волк", "лиса"]},
                            {"type": "translate", "prompt": "В лесу живут волки", "answer": "W lesie żyją wilki", "bank": ["W", "lesie", "żyją", "wilki"]},
                        ]}
                    ]}
                ]
            }
        ]
    },
    "en": {
        "sections": [
            {
                "title": "Section 1: Basics",
                "units": [
                    {"title": "Basics", "lessons": [
                        {"title": "Greetings", "exercises": [
                            {"type": "choice", "prompt": "Cześć", "answer": "Hello", "options": ["Hello", "Bye", "Thanks"]},
                            {"type": "translate", "prompt": "Good morning", "answer": "Dzień dobry", "bank": ["Dzień", "dobry", "Cześć", "do"]},
                        ]},
                        {"title": "Yes/No", "exercises": [
                            {"type": "choice", "prompt": "Tak", "answer": "Yes", "options": ["Yes", "No", "Maybe"]},
                            {"type": "translate", "prompt": "Yes, thank you", "answer": "Tak, dziękuję", "bank": ["Tak", "dziękuję", "proszę", "nie"]},
                        ]},
                        {"title": "Politeness", "exercises": [
                            {"type": "choice", "prompt": "Przepraszam", "answer": "Sorry", "options": ["Sorry", "Thanks", "Please"]},
                        ]}
                    ]},
                    {"title": "Family", "lessons": [
                        {"title": "Members", "exercises": [
                            {"type": "match", "prompt": "Match the pairs", "pairs": [["mama", "mom"], ["tata", "dad"], ["brat", "brother"], ["siostra", "sister"]]},
                        ]},
                        {"title": "Home", "exercises": [
                            {"type": "choice", "prompt": "dom", "answer": "house", "options": ["house", "flat", "room"]},
                        ]},
                        {"title": "Chores", "exercises": [
                            {"type": "choice", "prompt": "gotować", "answer": "to cook", "options": ["to cook", "to clean", "to wash"]},
                        ]}
                    ]},
                    {"title": "Clothes", "lessons": [
                        {"title": "Items", "exercises": [
                            {"type": "match", "prompt": "Match the pairs", "pairs": [["koszula", "shirt"], ["spodnie", "pants"], ["sukienka", "dress"]]},
                        ]},
                        {"title": "Shoes", "exercises": [
                            {"type": "choice", "prompt": "buty", "answer": "shoes", "options": ["shoes", "hat", "scarf"]},
                        ]},
                        {"title": "In shop", "exercises": [
                            {"type": "translate", "prompt": "How much is it?", "answer": "Ile to kosztuje?", "bank": ["Ile", "to", "kosztuje", "gdzie"]},
                        ]}
                    ]},
                    {"title": "Weather", "lessons": [
                        {"title": "Phenomena", "exercises": [
                            {"type": "choice", "prompt": "słońce", "answer": "sun", "options": ["sun", "rain", "snow"]},
                        ]},
                        {"title": "Temperature", "exercises": [
                            {"type": "choice", "prompt": "ciepło", "answer": "warm", "options": ["warm", "cold", "hot"]},
                        ]},
                        {"title": "Seasons", "exercises": [
                            {"type": "match", "prompt": "Match the pairs", "pairs": [["wiosna", "spring"], ["lato", "summer"], ["jesień", "autumn"], ["zima", "winter"]]},
                        ]}
                    ]}
                ]
            }
        ]
    }
}

HTML = r"""<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
<title>Polsking</title>
<link rel="icon" type="image/svg+xml" href="data:image/svg+xml;base64,%%FAVICON%%">
<link href="https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;700;800;900&display=swap" rel="stylesheet">
<style>
:root {
  --bg: #f7f7f7; --app-bg: #fff; --text: #4b4b4b; --text-muted: #888; --border: #e5e5e5;
  --primary: #c8102e; --primary-dark: #8b0a1f; --primary-light: #fff5f7;
  --success: #58cc02; --success-dark: #4aa800; --success-bg: #ebffdc;
  --error: #ff4b4b; --error-dark: #d03030; --error-bg: #ffecec;
  --gold: #ffc800; --gold-dark: #d1a200; --gold-bg: #fff9e6;
  --shadow: rgba(0,0,0,0.05); --blue: #1cb0f6;
}
[data-theme="dark"] {
  --bg: #131f24; --app-bg: #1a2930; --text: #f1f7fb; --text-muted: #8fa3b0; --border: #37464f;
  --primary: #ff4b4b; --primary-dark: #b52b2b; --primary-light: #2a1a1a;
  --success: #58cc02; --success-dark: #4aa800; --success-bg: #1e3311;
  --error: #ff4b4b; --error-dark: #d03030; --error-bg: #331a1a;
  --gold: #ffc800; --gold-dark: #d1a200; --gold-bg: #2e260a;
  --shadow: rgba(0,0,0,0.3); --blue: #1899d6;
}
* { box-sizing: border-box; margin: 0; padding: 0; -webkit-tap-highlight-color: transparent; }
body { font-family: 'Nunito', system-ui, sans-serif; background: var(--bg); color: var(--text); min-height: 100vh; transition: background 0.3s, color 0.3s; }
.app { max-width: 600px; margin: 0 auto; min-height: 100vh; background: var(--app-bg); box-shadow: 0 0 40px var(--shadow); display: flex; flex-direction: column; }
button { font-family: inherit; }

.lang-screen { padding: 40px 24px; text-align: center; flex: 1; display: flex; flex-direction: column; justify-content: center; }
.mascot { width: 140px; height: 140px; margin: 16px auto 24px; display: block; }
.brand { font-size: 36px; font-weight: 900; color: var(--primary); letter-spacing: -1px; }
.lang-options { display: flex; flex-direction: column; gap: 12px; max-width: 340px; margin: 32px auto 16px; width: 100%; }
.lang-btn { display: flex; align-items: center; gap: 14px; padding: 16px 18px; border: 2px solid var(--border); background: var(--app-bg); border-radius: 16px; font-weight: 700; font-size: 16px; cursor: pointer; box-shadow: 0 4px 0 var(--border); color: var(--text); transition: transform 0.1s; }
.lang-btn:active { transform: translateY(2px); box-shadow: 0 2px 0 var(--border); }
.lang-btn img { width: 38px; border-radius: 4px; }

.top-bar { display: flex; align-items: center; justify-content: space-between; padding: 12px 16px; border-bottom: 2px solid var(--border); position: sticky; top: 0; background: var(--app-bg); z-index: 10; }
.top-left { display: flex; align-items: center; gap: 10px; }
.top-center { display: flex; align-items: center; gap: 8px; }
.top-right { display: flex; align-items: center; gap: 10px; }
.brand-small { font-weight: 900; color: var(--primary); font-size: 18px; cursor: pointer; display: flex; align-items: center; gap: 6px; }
.icon-btn { width: 36px; height: 36px; border-radius: 10px; border: 2px solid var(--border); background: var(--app-bg); box-shadow: 0 3px 0 var(--border); cursor: pointer; display: flex; align-items: center; justify-content: center; color: var(--text-muted); transition: transform 0.1s; padding: 0; }
.icon-btn:active { transform: translateY(2px); box-shadow: 0 1px 0 var(--border); }
.icon-btn img { width: 18px; height: 18px; }
.stat { display: flex; align-items: center; gap: 4px; font-weight: 800; color: var(--text-muted); font-size: 15px; }
.stat img { width: 20px; height: 20px; }

.map-screen { padding: 16px; flex: 1; overflow-y: auto; }
.section-header { font-size: 20px; font-weight: 900; color: var(--text); margin: 24px 0 10px; padding: 0 8px; }
.unit-header { color: #fff; padding: 16px 22px; border-radius: 18px; margin: 16px 0 8px; font-weight: 900; font-size: 18px; }
.unit-header small { display: block; font-weight: 700; opacity: 0.8; font-size: 11px; text-transform: uppercase; letter-spacing: 1.5px; margin-bottom: 3px; }
.lessons-path { display: flex; flex-direction: column; align-items: center; gap: 20px; padding: 16px 0 24px; }
.lesson-item { display: flex; flex-direction: column; align-items: center; gap: 6px; }
@media (min-width: 400px) { .lesson-item:nth-child(4n+1) { transform: translateX(-40px); } .lesson-item:nth-child(4n+3) { transform: translateX(40px); } }
.lesson-btn { width: 74px; height: 74px; border-radius: 50%; border: none; cursor: pointer; display: flex; align-items: center; justify-content: center; transition: transform 0.1s; color: #fff; }
.lesson-btn:active:not(:disabled) { transform: translateY(3px) !important; }
.lesson-btn.locked { background: var(--border); box-shadow: 0 6px 0 rgba(0,0,0,0.1); cursor: not-allowed; }
.lesson-btn.completed { background: var(--gold); box-shadow: 0 6px 0 var(--gold-dark); }
.lesson-btn.available { cursor: pointer; }
.lesson-label { font-size: 12px; font-weight: 800; color: var(--text-muted); text-transform: uppercase; text-align: center; max-width: 100px; }

.lesson-screen { padding: 16px 20px; min-height: 100vh; display: flex; flex-direction: column; position: relative; }
.lesson-top { display: flex; align-items: center; gap: 14px; margin-bottom: 26px; }
.progress-bar { flex: 1; height: 16px; background: var(--border); border-radius: 8px; overflow: hidden; }
.progress-fill { height: 100%; background: var(--gold); transition: width 0.35s; border-radius: 8px; }
.close-btn { background: none; border: none; font-size: 26px; cursor: pointer; color: var(--text-muted); padding: 0 8px; }
.lesson-content { flex: 1; z-index: 2; }
.mascot-lesson { position: fixed; bottom: 80px; right: 20px; width: 80px; height: 80px; opacity: 0.15; pointer-events: none; z-index: 1; }

.prompt-label { font-size: 12px; text-transform: uppercase; color: var(--text-muted); font-weight: 800; letter-spacing: 1.2px; margin-bottom: 12px; }
.prompt-row { display: flex; align-items: center; gap: 12px; margin-bottom: 12px; }
.prompt { font-size: 26px; font-weight: 900; color: var(--text); }
.tts-btn { background: none; border: none; cursor: pointer; width: 32px; height: 32px; display: flex; align-items: center; justify-content: center; opacity: 0.7; padding: 0;}
.tts-btn:hover { opacity: 1; }
.tts-btn img { width: 100%; height: 100%; }

.options { display: flex; flex-direction: column; gap: 12px; margin: 20px 0; }
.option-btn { padding: 16px 20px; border: 2px solid var(--border); background: var(--app-bg); border-radius: 14px; text-align: left; font-size: 16px; font-weight: 700; cursor: pointer; box-shadow: 0 3px 0 var(--border); color: var(--text); transition: transform 0.08s; }
.option-btn:active:not(:disabled) { transform: translateY(2px); box-shadow: 0 1px 0 var(--border); }
.option-btn.selected { border-color: var(--primary); background: var(--primary-light); color: var(--primary); box-shadow: 0 3px 0 var(--primary); }
.option-btn.correct { border-color: var(--success); background: var(--success-bg); color: var(--success-dark); box-shadow: 0 3px 0 var(--success); }
.option-btn.wrong { border-color: var(--error); background: var(--error-bg); color: var(--error-dark); box-shadow: 0 3px 0 var(--error); }

.translate-area { min-height: 90px; border-bottom: 2px solid var(--border); padding: 10px 0; display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 20px; }
.bank { display: flex; flex-wrap: wrap; gap: 8px; }
.word-btn { padding: 10px 16px; border: 2px solid var(--border); background: var(--app-bg); border-radius: 12px; font-weight: 700; font-size: 16px; cursor: pointer; box-shadow: 0 3px 0 var(--border); color: var(--text); }
.word-btn.used { opacity: 0.25; pointer-events: none; box-shadow: none; }
.word-btn.in-answer { border-color: var(--primary); color: var(--primary); background: var(--primary-light); box-shadow: 0 3px 0 var(--primary); }

.match-grid { display: flex; gap: 16px; margin: 20px 0; }
.match-col { flex: 1; display: flex; flex-direction: column; gap: 10px; }
.match-btn { padding: 14px 16px; border: 2px solid var(--border); background: var(--app-bg); border-radius: 12px; font-weight: 700; font-size: 15px; cursor: pointer; box-shadow: 0 3px 0 var(--border); color: var(--text); text-align: center; }
.match-btn.selected { border-color: var(--primary); background: var(--primary-light); color: var(--primary); box-shadow: 0 3px 0 var(--primary); }
.match-btn.matched { border-color: var(--success); background: var(--success-bg); color: var(--success-dark); box-shadow: 0 3px 0 var(--success); opacity: 0.5; pointer-events: none; }

.feedback { padding: 16px 20px; border-top: 2px solid var(--border); background: var(--app-bg); position: sticky; bottom: 0; margin: 20px -20px -16px; z-index: 3; }
.feedback.correct-bg { background: var(--success-bg); border-top-color: var(--success); }
.feedback.wrong-bg { background: var(--error-bg); border-top-color: var(--error); }
.feedback-msg { font-weight: 900; font-size: 20px; margin-bottom: 8px; }
.feedback-msg.correct { color: var(--success-dark); }
.feedback-msg.wrong { color: var(--error-dark); }
.btn { padding: 14px 24px; border-radius: 14px; border: none; font-weight: 900; font-size: 15px; cursor: pointer; text-transform: uppercase; letter-spacing: 1px; }
.btn:active:not(:disabled) { transform: translateY(2px); }
.btn[disabled] { opacity: 0.45; cursor: not-allowed; }
.btn-primary { background: var(--primary); color: #fff; box-shadow: 0 4px 0 var(--primary-dark); }
.btn-secondary { background: var(--app-bg); color: var(--primary); border: 2px solid var(--border); box-shadow: 0 4px 0 var(--border); }
.btn-check { width: 100%; }

.result-screen { padding: 48px 24px; text-align: center; flex: 1; display: flex; flex-direction: column; justify-content: center; }
.result-screen h1 { font-size: 30px; color: var(--gold); margin: 8px 0 16px; }
.result-sub { color: var(--text-muted); font-weight: 600; }
.result-stats { display: flex; justify-content: center; gap: 20px; margin: 28px 0; }
.result-stat { flex: 1; max-width: 130px; padding: 18px 10px; border-radius: 16px; background: var(--bg); border: 2px solid var(--gold); }
.result-stat-label { font-size: 11px; color: var(--text-muted); font-weight: 800; text-transform: uppercase; margin-bottom: 6px; }
.result-stat-value { font-size: 26px; font-weight: 900; color: var(--gold-dark); }

.page-screen { padding: 20px; flex: 1; overflow-y: auto; }
.page-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 16px; }
.page-title { font-size: 26px; font-weight: 900; }
.news-card { background: var(--app-bg); border: 2px solid var(--border); border-radius: 16px; padding: 16px; margin-bottom: 16px; box-shadow: 0 4px 0 var(--border); }
.news-topic { font-size: 11px; font-weight: 800; color: var(--primary); text-transform: uppercase; margin-bottom: 6px; }
.news-title { font-size: 18px; font-weight: 900; margin-bottom: 10px; display: flex; align-items: center; gap: 8px; }
.news-text { font-size: 15px; font-weight: 600; margin-bottom: 8px; display: flex; align-items: center; gap: 8px; }
.news-trans { font-size: 14px; color: var(--text-muted); font-style: italic; border-left: 3px solid var(--border); padding-left: 10px; margin-top: 8px; }
.shop-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 16px; }
.shop-item { background: var(--app-bg); border: 2px solid var(--border); border-radius: 16px; padding: 16px; text-align: center; box-shadow: 0 4px 0 var(--border); }
.shop-item.equipped { border-color: var(--success); background: var(--success-bg); }
.shop-title { font-weight: 900; font-size: 16px; margin: 10px 0 4px; }
.shop-price { font-weight: 800; color: var(--gold-dark); font-size: 14px; display: flex; justify-content: center; align-items: center; gap: 4px; }
.shop-price img { width: 16px; }
.shop-btn { margin-top: 10px; width: 100%; padding: 10px; font-size: 14px; }
</style>
</head>
<body>
<audio id="sfx-apply" src="apply.mp3" preload="auto"></audio>
<audio id="sfx-deny" src="deny.mp3" preload="auto"></audio>
<div id="app" class="app"></div>
<script>
const IMAGES = %%IMAGES%%;
const COURSES = %%COURSES%%;
const SHOP_ITEMS = %%SHOP%%;
const NEWS_DATA = %%NEWS%%;

const DEFAULT = { xp: 0, completed: {}, lang: null, theme: 'light', streak: 0, lastPlayed: null, owned: [], equipped: 'none' };
let progress;
try { progress = Object.assign({}, DEFAULT, JSON.parse(localStorage.getItem('polsking') || '{}')); } catch(e) { progress = Object.assign({}, DEFAULT); }

function getMascot() {
    const overlay = (progress.equipped && progress.equipped !== 'none') ? SHOP_ITEMS.find(i => i.id === progress.equipped).svg : '';
    const base = `<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 200 200'><circle cx='100' cy='115' r='72' fill='#fff' stroke='#c8102e' stroke-width='5'/><path d='M 55 62 L 68 28 L 84 50 L 100 20 L 116 50 L 132 28 L 145 62 Z' fill='#f5c842' stroke='#c8102e' stroke-width='3.5' stroke-linejoin='round'/><ellipse cx='78' cy='105' rx='10' ry='12' fill='#1a1a1a'/><ellipse cx='122' cy='105' rx='10' ry='12' fill='#1a1a1a'/><circle cx='81' cy='101' r='3.5' fill='#fff'/><circle cx='125' cy='101' r='3.5' fill='#fff'/><path d='M 86 128 L 100 158 L 114 128 Z' fill='#f5c842' stroke='#c8102e' stroke-width='3' stroke-linejoin='round'/><circle cx='58' cy='125' r='9' fill='#ffb3b3' opacity='0.55'/><circle cx='142' cy='125' r='9' fill='#ffb3b3' opacity='0.55'/>${overlay}</svg>`;
    return "data:image/svg+xml;base64," + btoa(unescape(encodeURIComponent(base)));
}

const state = {
  lang: progress.lang || null,
  view: progress.lang ? 'map' : 'lang',
  unitIdx: 0, lessonIdx: 0, sectionIdx: 0,
  exercises: [], exIdx: 0, hearts: 5, lessonXp: 0, xpGained: 0, failed: false,
  selected: null, answer: [], result: null,
  matchSelected: null, matchMatched: [],
  currentOptions: [], matchRightOrder: []
};

// Возврат к встроенному синтезатору (Ирина и т.д.)
function speak(text) {
    if ('speechSynthesis' in window) {
        window.speechSynthesis.cancel();
        const msg = new SpeechSynthesisUtterance(text);
        msg.lang = 'pl-PL';
        msg.rate = 0.9;
        
        const voices = window.speechSynthesis.getVoices();
        const plVoice = voices.find(v => v.lang === 'pl-PL' || v.lang.startsWith('pl'));
        if (plVoice) {
            msg.voice = plVoice;
        }
        
        window.speechSynthesis.speak(msg);
    }
}

function t(k) {
  const texts = {
    ru: { check: 'Проверить', cont: 'Продолжить', retry: 'Повторить', correct: 'Отлично!', wrong: 'Ошибка', unitDone: 'Урок пройден!', xp: 'Опыт', failTitle: 'Не сдавайся!', failSub: 'Попробуй ещё раз' },
    en: { check: 'Check', cont: 'Continue', retry: 'Retry', correct: 'Great!', wrong: 'Wrong', unitDone: 'Lesson complete!', xp: 'XP', failTitle: 'Keep trying!', failSub: 'Try again' }
  };
  return texts[state.lang || 'ru'][k] || k;
}

function saveProgress() { localStorage.setItem('polsking', JSON.stringify(progress)); }
function norm(s) { return s.toLowerCase().replace(/[.,!?;:'"„”«»()]/g, '').replace(/\s+/g, ' ').trim(); }
function shuffleArray(arr) { return [...arr].sort(() => Math.random() - 0.5); }
function playSound(ok) { const a = document.getElementById(ok ? 'sfx-apply' : 'sfx-deny'); if(a) { a.currentTime=0; a.play().catch(()=>{}); } }
function applyTheme() { document.documentElement.setAttribute('data-theme', progress.theme || 'light'); }

function checkStreak() {
    const today = new Date().toISOString().split('T')[0];
    if (progress.lastPlayed === today) return;
    if (progress.lastPlayed) {
        const d1 = new Date(today); const d2 = new Date(progress.lastPlayed);
        const diff = (d1 - d2) / (1000 * 60 * 60 * 24);
        if (diff === 1) progress.streak++;
        else if (diff > 1) progress.streak = 1;
    } else {
        progress.streak = 1;
    }
    progress.lastPlayed = today;
    saveProgress();
}

/* ══════════════════ РЕНДЕР ══════════════════ */
function render() {
  applyTheme();
  const el = document.getElementById('app');
  if (state.view === 'lang') { el.innerHTML = renderLang(); bindLang(); }
  else if (state.view === 'map') { el.innerHTML = renderMap(); bindMap(); }
  else if (state.view === 'lesson') { el.innerHTML = renderLesson(); bindLesson(); }
  else if (state.view === 'result') { el.innerHTML = renderResult(); bindResult(); }
  else if (state.view === 'news') { el.innerHTML = renderNews(); bindGlobal(); }
  else if (state.view === 'shop') { el.innerHTML = renderShop(); bindShop(); }
}

function renderTopBar() {
  const backBtn = state.view !== 'map' ? `<button class="icon-btn" onclick="goView('map')"><img src="${IMAGES.back_icon}"></button>` : '';
  return `
    <div class="top-bar">
      <div class="top-left">
        ${backBtn}
        <div class="brand-small" onclick="goView('map')">
            <img src="${getMascot()}" style="width:24px;height:24px;margin-right:2px;">
            Polsking
        </div>
      </div>
      <div class="top-center">
        <button class="icon-btn" onclick="goView('news')"><img src="${IMAGES.news_icon}"></button>
        <button class="icon-btn" onclick="goView('shop')"><img src="${IMAGES.shop_icon}"></button>
        <button class="icon-btn" onclick="toggleTheme()">${progress.theme === 'dark' ? '☀️' : '🌙'}</button>
      </div>
      <div class="top-right">
        <div class="stat"><img src="${IMAGES.flame}">${progress.streak}</div>
        <div class="stat"><img src="${IMAGES.star}">${progress.xp}</div>
      </div>
    </div>`;
}

function renderLang() {
  return `
    <div class="lang-screen">
      <img class="mascot" src="${getMascot()}" alt="Polsking">
      <h1 class="brand">Polsking</h1>
      <div class="lang-options">
        <button class="lang-btn" data-lang="ru"><img src="${IMAGES.flag_ru}">Я говорю по-русски</button>
        <button class="lang-btn" data-lang="en"><img src="${IMAGES.flag_gb}">I speak English</button>
      </div>
    </div>`;
}
function bindLang() {
  document.querySelectorAll('.lang-btn').forEach(b => b.onclick = () => {
    state.lang = b.dataset.lang; progress.lang = state.lang; saveProgress(); goView('map');
  });
}

function renderMap() {
  const course = COURSES[state.lang];
  let html = renderTopBar() + `<div class="map-screen">`;
  
  course.sections.forEach((section, si) => {
    html += `<div class="section-header">${section.title}</div>`;
    section.units.forEach((unit, ui) => {
      const color = [{bg:'#c8102e',s:'#8b0a1f'},{bg:'#1cb0f6',s:'#1899d6'},{bg:'#58cc02',s:'#46a302'},{bg:'#ce82ff',s:'#a568cc'},{bg:'#ff9600',s:'#cc7800'}][ui % 5];
      html += `<div class="unit-header" style="background:linear-gradient(135deg,${color.bg},${color.s});box-shadow:0 4px 0 ${color.s}"><small>Блок ${si+1}.${ui+1}</small>${unit.title}</div>`;
      html += `<div class="lessons-path">`;
      
      unit.lessons.forEach((lesson, li) => {
        const key = `${state.lang}_${si}_${ui}_${li}`;
        const count = progress.completed[key] || 0;
        const unlocked = isUnlocked(si, ui, li);
        
        let cls = 'lesson-btn', inner = '', btnStyle = '';
        if (count > 0) {
          cls += ' completed';
          inner = `<span style="font-size:32px;color:#fff;font-weight:900">✓</span>`;
        } else if (unlocked) {
          cls += ' available';
          btnStyle = `background:${color.bg}; box-shadow:0 6px 0 ${color.s}`;
          inner = `<span style="font-size:30px;color:#fff;font-weight:900">▶</span>`;
        } else {
          cls += ' locked'; inner = `🔒`;
        }
        const stars = count > 0 ? `<div style="font-size:10px;color:var(--gold-dark);margin-top:2px">${'★'.repeat(Math.min(count, 3))}</div>` : '';
        
        html += `<div class="lesson-item">
          <button class="${cls}" style="${btnStyle}" data-si="${si}" data-u="${ui}" data-l="${li}" ${unlocked ? '' : 'disabled'}>${inner}</button>
          <div class="lesson-label">${lesson.title}</div>${stars}
        </div>`;
      });
      html += `</div>`;
    });
  });
  return html + `</div>`;
}

function isUnlocked(si, ui, li) {
  if (si === 0 && ui === 0 && li === 0) return true;
  const key = (s, u, l) => `${state.lang}_${s}_${u}_${l}`;
  if (li > 0) return !!progress.completed[key(si, ui, li - 1)];
  if (ui > 0) return !!progress.completed[key(si, ui - 1, COURSES[state.lang].sections[si].units[ui - 1].lessons.length - 1)];
  if (si > 0) {
    const prevSec = COURSES[state.lang].sections[si - 1];
    const lastUnit = prevSec.units[prevSec.units.length - 1];
    return !!progress.completed[key(si - 1, prevSec.units.length - 1, lastUnit.lessons.length - 1)];
  }
  return false;
}
function bindMap() {
  document.querySelectorAll('.lesson-btn[data-si]').forEach(b => {
    if (!b.disabled) b.onclick = () => startLesson(+b.dataset.si, +b.dataset.u, +b.dataset.l);
  });
}

function startLesson(si, ui, li) {
  state.sectionIdx = si; state.unitIdx = ui; state.lessonIdx = li;
  state.exercises = COURSES[state.lang].sections[si].units[ui].lessons[li].exercises;
  state.exIdx = 0; state.hearts = 5; state.lessonXp = 0; state.xpGained = 0; state.failed = false;
  prepareExercise(); goView('lesson');
}

function prepareExercise() {
  const ex = state.exercises[state.exIdx];
  state.selected = null; state.answer = []; state.result = null;
  state.matchSelected = null; state.matchMatched = [];
  if (ex.type === 'choice') state.currentOptions = shuffleArray(ex.options.map(o => ({ text: o, isCorrect: o === ex.answer })));
  else if (ex.type === 'match') state.matchRightOrder = shuffleArray(ex.pairs.map((_, i) => i));
}

function renderLesson() {
  const ex = state.exercises[state.exIdx];
  const pct = (state.exIdx / state.exercises.length) * 100;
  let body = '';
  if (ex.type === 'choice') body = renderChoice(ex);
  else if (ex.type === 'translate') body = renderTranslate(ex);
  else if (ex.type === 'match') body = renderMatch(ex);
  
  return `
    <div class="lesson-screen">
      <img class="mascot-lesson" src="${getMascot()}">
      <div class="lesson-top">
        <button class="close-btn" onclick="goView('map')">✕</button>
        <div class="progress-bar"><div class="progress-fill" style="width:${pct}%"></div></div>
        <div class="stat"><img src="${IMAGES.heart}">${state.hearts}</div>
      </div>
      <div class="lesson-content">${body}</div>
      ${renderFooter(ex)}
    </div>`;
}

function renderChoice(ex) {
  const r = state.result, sel = state.selected;
  const opts = state.currentOptions.map((o, i) => {
    let cls = 'option-btn';
    if (r) { if (o.isCorrect) cls += ' correct'; else if (i === sel) cls += ' wrong'; }
    else if (i === sel) cls += ' selected';
    return `<button class="${cls}" data-opt="${i}" ${r?'disabled':''}>${o.text}</button>`;
  }).join('');
  return `<div class="prompt-label">Выбери перевод</div>
    <div class="prompt-row"><div class="prompt">${ex.prompt}</div>
    <button class="tts-btn" onclick="speak('${ex.prompt}')"><img src="${IMAGES.speaker}"></button></div>
    <div class="options">${opts}</div>`;
}

function renderTranslate(ex) {
  const r = state.result, ans = state.answer || [];
  const bank = ex.bank || ex.answer.split(' ');
  const used = new Set(ans.map(a => a.i));
  const ansHtml = ans.map((a, ai) => `<button class="word-btn in-answer" data-ans="${ai}" ${r?'disabled':''}>${a.w}</button>`).join('');
  const bankHtml = bank.map((w, i) => `<button class="word-btn ${used.has(i)?'used':''}" data-bank="${i}" ${r?'disabled':''}>${w}</button>`).join('');
  
  return `<div class="prompt-label">Переведи на польский</div>
    <div class="prompt-row"><div class="prompt">${ex.prompt}</div></div>
    <div class="translate-area">${ansHtml}</div><div class="bank">${bankHtml}</div>`;
}

function renderMatch(ex) {
  const r = state.result;
  const left = ex.pairs.map((p, i) => {
    let cls = state.matchMatched.includes(i) ? 'match-btn matched' : (state.matchSelected === i ? 'match-btn selected' : 'match-btn');
    return `<button class="${cls}" data-match="${i}" data-side="left" ${r?'disabled':''}>${p[0]}</button>`;
  }).join('');
  const right = state.matchRightOrder.map(i => {
    const cls = state.matchMatched.includes(i) ? 'match-btn matched' : 'match-btn';
    return `<button class="${cls}" data-match="${i}" data-side="right" ${r?'disabled':''}>${ex.pairs[i][1]}</button>`;
  }).join('');
  return `<div class="prompt-label">Соедини пары</div><div class="match-grid"><div class="match-col">${left}</div><div class="match-col">${right}</div></div>`;
}

function renderFooter(ex) {
  const r = state.result;
  if (r) {
    const ok = r === 'correct';
    return `<div class="feedback ${ok?'correct-bg':'wrong-bg'}">
      <div class="feedback-msg ${ok?'correct':'wrong'}">${ok?t('correct'):t('wrong')}</div>
      <button class="btn btn-primary btn-check" onclick="nextOrFail()">${t('cont')}</button></div>`;
  }
  let canCheck = false;
  if (ex.type === 'choice') canCheck = state.selected !== null;
  else if (ex.type === 'translate') canCheck = (state.answer || []).length > 0;
  else if (ex.type === 'match') canCheck = state.matchMatched.length === ex.pairs.length;
  return `<div class="feedback"><button class="btn btn-primary btn-check" onclick="checkAnswer()" ${canCheck?'':'disabled'}>${t('check')}</button></div>`;
}

function bindLesson() {
  document.querySelectorAll('[data-opt]').forEach(b => b.onclick = () => { if(!state.result) { state.selected = +b.dataset.opt; render(); } });
  document.querySelectorAll('[data-bank]').forEach(b => b.onclick = () => {
    if (state.result) return;
    const i = +b.dataset.bank, ex = state.exercises[state.exIdx], bank = ex.bank || ex.answer.split(' ');
    if ((state.answer||[]).some(a => a.i === i)) return;
    state.answer.push({ w: bank[i], i }); render();
  });
  document.querySelectorAll('[data-ans]').forEach(b => b.onclick = () => { if(!state.result) { state.answer.splice(+b.dataset.ans, 1); render(); } });
  
  document.querySelectorAll('[data-match]').forEach(b => b.onclick = () => {
    if (state.result) return;
    const i = +b.dataset.match, side = b.dataset.side;
    if (side === 'left') { state.matchSelected = state.matchSelected === i ? null : i; render(); }
    else if (state.matchSelected !== null) {
      if (state.matchSelected === i) { state.matchMatched.push(i); state.matchSelected = null; render(); }
      else { playSound(false); state.matchSelected = null; render(); }
    }
  });
}

function checkAnswer() {
  const ex = state.exercises[state.exIdx];
  let ok = false;
  if (ex.type === 'choice') ok = state.currentOptions[state.selected].isCorrect;
  else if (ex.type === 'translate') ok = norm((state.answer||[]).map(a=>a.w).join(' ')) === norm(ex.answer);
  else if (ex.type === 'match') ok = state.matchMatched.length === ex.pairs.length;
  
  state.result = ok ? 'correct' : 'wrong';
  playSound(ok);
  if (ok) state.lessonXp += 10; else state.hearts--;
  render();
}

function nextOrFail() {
  if (state.hearts <= 0) { state.failed = true; goView('result'); return; }
  state.exIdx++;
  if (state.exIdx >= state.exercises.length) completeLesson();
  else { prepareExercise(); render(); }
}

function completeLesson() {
  const key = `${state.lang}_${state.sectionIdx}_${state.unitIdx}_${state.lessonIdx}`;
  const count = progress.completed[key] || 0;
  
  if (count < 3) {
    state.xpGained = state.lessonXp + 10;
    progress.xp += state.xpGained;
    progress.completed[key] = count + 1;
  } else {
    state.xpGained = 0;
  }
  
  saveProgress();
  goView('result');
}

function renderResult() {
  if (state.failed) {
    return `<div class="result-screen"><img class="mascot" src="${getMascot()}">
      <h1 style="color:var(--primary)">${t('failTitle')}</h1><p class="result-sub">${t('failSub')}</p>
      <button class="btn btn-primary" onclick="startLesson(${state.sectionIdx},${state.unitIdx},${state.lessonIdx})" style="margin-top:32px">${t('retry')}</button></div>`;
  }
  const msg = state.xpGained > 0 ? `+${state.xpGained} XP` : "Практика пройдена!";
  return `<div class="result-screen"><img class="mascot" src="${getMascot()}">
    <h1>${t('unitDone')}</h1>
    <div class="result-stats"><div class="result-stat"><div class="result-stat-label">Опыт</div><div class="result-stat-value">${msg}</div></div></div>
    <button class="btn btn-primary" onclick="goView('map')" style="width:100%">${t('cont')}</button></div>`;
}

function bindResult() {}

function renderNews() {
  let html = renderTopBar() + `<div class="page-screen">
    <div class="page-header">
      <div class="page-title">Новости</div>
      <button class="btn btn-secondary" style="padding:8px 12px;font-size:12px" onclick="refreshNews()">🔄 Обновить</button>
    </div>`;
  
  const news = NEWS_DATA[state.lang] || NEWS_DATA['ru'];
  news.forEach(n => {
    html += `<div class="news-card">
      <div class="news-topic">${n.topic}</div>
      <div class="news-title">${n.title} <button class="tts-btn" onclick="speak('${n.title}')"><img src="${IMAGES.speaker}"></button></div>
      <div class="news-text">${n.text} <button class="tts-btn" onclick="speak('${n.text}')"><img src="${IMAGES.speaker}"></button></div>
      <div class="news-trans">${n.trans}</div>
    </div>`;
  });
  return html + `</div>`;
}
function refreshNews() {
  NEWS_DATA[state.lang] = shuffleArray(NEWS_DATA[state.lang]);
  render();
}

function renderShop() {
  let html = renderTopBar() + `<div class="page-screen"><div class="page-title">Магазин</div>`;
  html += `<div style="text-align:center;margin-bottom:20px"><img src="${getMascot()}" style="width:100px"></div>`;
  html += `<div class="shop-grid">`;
  SHOP_ITEMS.forEach(item => {
    const owned = progress.owned.includes(item.id);
    const equipped = progress.equipped === item.id;
    html += `<div class="shop-item ${equipped?'equipped':''}">
      <div class="shop-title">${item.name}</div>
      <div class="shop-price"><img src="${IMAGES.star}">${item.price}</div>
      <button class="btn ${owned?'btn-secondary':'btn-primary'} shop-btn" onclick="${owned ? `equip('${item.id}')` : `buy('${item.id}')`}">
        ${owned ? (equipped ? 'Снять' : 'Надеть') : 'Купить'}
      </button>
    </div>`;
  });
  return html + `</div></div>`;
}

function bindShop() {}

function buy(id) {
  const item = SHOP_ITEMS.find(i => i.id === id);
  if (progress.xp >= item.price && !progress.owned.includes(id)) {
    progress.xp -= item.price; progress.owned.push(id); progress.equipped = id;
    saveProgress(); goView('shop');
  }
}
function equip(id) {
  progress.equipped = progress.equipped === id ? 'none' : id;
  saveProgress(); goView('shop');
}

function goView(view) { state.view = view; render(); }
function toggleTheme() { progress.theme = progress.theme === 'dark' ? 'light' : 'dark'; saveProgress(); render(); }

checkStreak();
render();
</script>
</body>
</html>
"""

# ─────────────────────────── Сборка ────────────────────────────

def safe_json(obj):
    return json.dumps(obj, ensure_ascii=False).replace("</", "<\\/")

shop_with_svg = [dict(item, svg=OVERLAYS[item["id"]]) for item in SHOP_ITEMS]
favicon_svg = EAGLE_BASE_SVG.replace('%%OVERLAY%%', '')

html = (
    HTML
    .replace("%%FAVICON%%", base64.b64encode(favicon_svg.encode("utf-8")).decode("ascii"))
    .replace("%%IMAGES%%", safe_json(IMAGES))
    .replace("%%COURSES%%", safe_json(COURSES))
    .replace("%%SHOP%%", safe_json(shop_with_svg))
    .replace("%%NEWS%%", safe_json(NEWS_DATA))
)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

print("✅ index.html готов (v11)!")
print("   TTS теперь использует встроенный браузерный синтезатор (Ирина и др.).")
print("   Размер:", len(html.encode("utf-8")), "байт")