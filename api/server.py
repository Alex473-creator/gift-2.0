from http.server import BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
import json
import os


class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed_path = urlparse(self.path)

        # API endpoints
        if parsed_path.path == '/api/random-compliment':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()

            compliments = [
                "Ты самая красивая девушка на свете",
                "Твоя улыбка освещает мою жизнь",
                "Ты невероятно умная",
                "Твое чувство юмора делает меня счастливым",
                "Ты самая добрая душа, которую я знаю"
            ]

            import random
            response = {
                'compliment': random.choice(compliments),
                'from': 'Твой парень',
                'year': 2025
            }

            self.wfile.write(json.dumps(response, ensure_ascii=False).encode())
            return

        elif parsed_path.path == '/secret-message':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()

            response = {
                'message': 'Я безумно сильно тебя люблю! 💖',
                'from': 'Твой парень',
                'year': 2025,
                'wishes': [
                    'Будь счастлива каждый день',
                    'Пусть все мечты сбудутся',
                    'Здоровья и улыбок',
                    'Любви и тепла'
                ]
            }

            self.wfile.write(json.dumps(response, ensure_ascii=False).encode())
            return

        # Главная страница
        self.send_response(200)
        self.send_header('Content-type', 'text/html; charset=utf-8')
        self.end_headers()

        # Читаем HTML файл
        html_content = """
<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>С Новым Годом, Любимая! ❄️💖</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { 
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, sans-serif;
            background: linear-gradient(135deg, #0c0032 0%, #190061 30%, #240090 70%, #3500d3 100%);
            color: #fff; min-height: 100vh; overflow-x: hidden; position: relative;
        }
        #snow { position: fixed; top: 0; left: 0; width: 100%; height: 100%; pointer-events: none; z-index: 1; }

        .container { max-width: 1200px; margin: 0 auto; padding: 20px; position: relative; z-index: 2; }

        .header { text-align: center; padding: 40px 20px; background: rgba(255, 255, 255, 0.1); 
                 backdrop-filter: blur(10px); border-radius: 20px; margin-bottom: 40px; 
                 border: 1px solid rgba(255, 255, 255, 0.2); box-shadow: 0 10px 30px rgba(0, 0, 0, 0.3); }

        .title { font-family: 'Dancing Script', cursive; font-size: 3.5rem; color: #ff6b9d; 
                margin-bottom: 20px; text-shadow: 0 0 20px rgba(255, 107, 157, 0.7); }

        .her-name { color: #00ffea; text-shadow: 0 0 15px rgba(0, 255, 234, 0.7); }

        .heart-pulse { font-size: 5rem; color: #ff6b9d; animation: pulse 2s infinite; }
        @keyframes pulse { 0% { transform: scale(1); } 50% { transform: scale(1.2); } 100% { transform: scale(1); } }

        .btn { background: linear-gradient(45deg, #ff6b9d, #ff8fab); color: white; border: none; 
              padding: 15px 30px; font-size: 1.1rem; border-radius: 50px; cursor: pointer; 
              transition: all 0.3s ease; margin: 10px; display: inline-block; }
        .btn:hover { transform: translateY(-3px); box-shadow: 0 8px 20px rgba(255, 107, 157, 0.6); }

        .server-info { margin-top: 20px; padding: 10px; background: rgba(0, 255, 234, 0.1); 
                      border-radius: 10px; display: inline-block; }

        @media (max-width: 768px) {
            .title { font-size: 2.5rem; }
            .heart-pulse { font-size: 4rem; }
        }
    </style>
    <link href="https://fonts.googleapis.com/css2?family=Dancing+Script:wght@700&family=Montserrat:wght@300;400;600;700&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
</head>
<body>
    <div id="snow"></div>

    <div class="container">
        <header class="header">
            <h1 class="title">С Новым 2025 Годом, <span class="her-name" id="her-name">Моя Любимая</span>! 🎄✨</h1>
            <p class="subtitle">Этот сайт создан специально для тебя и работает на Vercel!</p>
            <div class="server-info">
                <i class="fas fa-server"></i> Специальный сервер в облаке
            </div>
        </header>

        <section class="main-message" style="display: flex; align-items: center; gap: 40px; margin: 60px 0; padding: 40px; background: rgba(255, 255, 255, 0.08); border-radius: 20px;">
            <div class="heart-pulse">
                <i class="fas fa-heart"></i>
            </div>
            <div class="message-box">
                <h2 style="color: #00ffea; margin-bottom: 20px;"><i class="fas fa-star"></i> Ты - мое самое большое чудо!</h2>
                <p style="margin-bottom: 15px; line-height: 1.6; font-size: 1.1rem;">
                    Дорогая, этот сайт я создал специально для тебя. Здесь ты можешь получить комплименты, 
                    которые идут прямо с сервера в облаке!
                </p>

                <button onclick="getCompliment()" class="btn">
                    <i class="fas fa-gift"></i> Получить комплимент с сервера
                </button>

                <button onclick="getSecretMessage()" class="btn" style="background: linear-gradient(45deg, #00ffea, #00ccff);">
                    <i class="fas fa-lock"></i> Секретное сообщение
                </button>

                <div id="response" style="margin-top: 20px; padding: 20px; background: rgba(255,255,255,0.1); border-radius: 15px; display: none;"></div>
            </div>
        </section>

        <section style="margin: 60px 0; padding: 40px; background: rgba(255, 255, 255, 0.05); border-radius: 20px; text-align: center;">
            <h2 style="color: #ff8fab; margin-bottom: 30px;"><i class="fas fa-heart"></i> 100 причин почему ты прекрасна</h2>
            <div id="compliments" style="display: grid; grid-template-columns: repeat(auto-fill, minmax(300px, 1fr)); gap: 20px; margin-bottom: 30px;"></div>
            <button onclick="loadMoreCompliments()" class="btn" style="background: linear-gradient(45deg, #9d4edd, #c77dff);">
                <i class="fas fa-plus"></i> Показать больше комплиментов
            </button>
        </section>

        <section style="margin: 60px 0; text-align: center;">
            <div style="background: linear-gradient(45deg, rgba(255, 107, 157, 0.2), rgba(0, 255, 234, 0.2)); padding: 50px; border-radius: 20px;">
                <h2 style="color: #ff6b9d; margin-bottom: 30px;"><i class="fas fa-heart"></i> Ты - мое всё</h2>
                <p style="margin-bottom: 20px; font-size: 1.2rem; line-height: 1.8;">
                    Спасибо, что ты есть в моей жизни. Я создал этот сервер специально для тебя, 
                    чтобы показать, насколько ты для меня важна!
                </p>
                <div style="margin-top: 40px; font-style: italic; color: #00ffea;">
                    <p>Твой любящий парень ❤️</p>
                    <p style="opacity: 0.8;">2025 год</p>
                </div>
            </div>
        </section>
    </div>

    <script>
        const allCompliments = [
            "Ты самая красивая девушка на свете", "Твоя улыбка освещает мою жизнь", 
            "Ты невероятно умная", "Твое чувство юмора делает меня счастливым",
            "Ты самая добрая душа, которую я знаю", "Твои глаза как две звезды",
            "Ты вдохновляешь меня становиться лучше", "Рядом с тобой я чувствую себя собой",
            "Ты мой лучший друг", "Твоя поддержка значит для меня всё",
            "Ты создаешь уют одним своим присутствием", "Твоя забота согревает мое сердце",
            "Ты понимаешь меня без слов", "Твой смех — моя любимая мелодия",
            "Ты невероятно талантливая", "Твоя мудрость поражает меня",
            "Ты самая сексуальная женщина", "Твоя нежность исцеляет мою душу",
            "Ты мое самое большое счастье", "Твоя любовь делает меня сильнее"
            // Добавь еще 80 комплиментов сюда
        ];

        let shownCompliments = 0;

        function showCompliments(count = 5) {
            const container = document.getElementById('compliments');
            for(let i = shownCompliments; i < shownCompliments + count && i < allCompliments.length; i++) {
                const card = document.createElement('div');
                card.style.cssText = 'background: rgba(255,255,255,0.1); padding: 20px; border-radius: 15px; backdrop-filter: blur(5px); border-left: 4px solid #ff6b9d;';
                card.innerHTML = '<i class="fas fa-heart" style="color: #ff6b9d; margin-right: 10px;"></i>' + allCompliments[i];
                container.appendChild(card);
            }
            shownCompliments += count;
        }

        async function getCompliment() {
            try {
                const response = await fetch('/api/random-compliment');
                const data = await response.json();
                showResponse(data.compliment + ' 💖');
            } catch (error) {
                showResponse('Ты самая прекрасная! (оффлайн) 💕');
            }
        }

        async function getSecretMessage() {
            try {
                const response = await fetch('/secret-message');
                const data = await response.json();
                showResponse('<strong>Секретное сообщение:</strong><br>' + data.message + '<br><br><strong>Пожелания:</strong><br>' + data.wishes.join('<br>'));
            } catch (error) {
                showResponse('Я люблю тебя больше всего на свете! ❤️');
            }
        }

        function showResponse(text) {
            const div = document.getElementById('response');
            div.innerHTML = text;
            div.style.display = 'block';
            div.scrollIntoView({ behavior: 'smooth' });
        }

        function loadMoreCompliments() {
            showCompliments(5);
        }

        // Снег
        function createSnow() {
            const snowContainer = document.getElementById('snow');
            for(let i = 0; i < 100; i++) {
                const flake = document.createElement('div');
                flake.innerHTML = '❄';
                flake.style.cssText = 'position:absolute;left:' + Math.random()*100 + 'vw;top:-20px;font-size:' + (Math.random()*15+10) + 'px;opacity:' + (Math.random()*0.5+0.3) + ';color:white;z-index:1;pointer-events:none;';
                flake.style.animation = 'fall ' + (Math.random()*5+3) + 's linear infinite';
                flake.style.animationDelay = Math.random()*5 + 's';
                snowContainer.appendChild(flake);
            }

            const style = document.createElement('style');
            style.textContent = '@keyframes fall {0%{transform:translateY(-20px) rotate(0deg);opacity:0;}10%{opacity:1;}90%{opacity:1;}100%{transform:translateY(100vh) rotate(360deg);opacity:0;}}';
            document.head.appendChild(style);
        }

        // Инициализация
        document.addEventListener('DOMContentLoaded', function() {
            createSnow();
            showCompliments(5);

            // Меняем имя если нужно
            const name = prompt("Введи имя девушки (или нажми Отмена):", "Моя Любимая");
            if(name && name.trim() !== "") {
                document.getElementById('her-name').textContent = name.trim();
            }
        });
    </script>
</body>
</html>
        """

        self.wfile.write(html_content.encode('utf-8'))

    def do_POST(self):
        if self.path == '/api/send-love':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()

            response = {
                'status': 'success',
                'message': 'Любовь отправлена! ❤️',
                'delivered_to': 'Самая прекрасная девушка'
            }

            self.wfile.write(json.dumps(response, ensure_ascii=False).encode())
            return

        self.send_response(404)
        self.end_headers()