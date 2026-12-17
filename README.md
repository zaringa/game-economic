# game-economic
# курсовой проект на тему экономика внутри игровых миров
архитектура классическая
bot-service - это логика ботов, как они закупаются
events-service - логика ивентов, крах подъём цен и события
web-service - сайт с WebSocket то что видет и с чем взаимодействует игрок
market-service - каталог товаров типа бд, только в ней можно с другими повзаимодействовать



cd "/home/zarina/Данные/game-economic"
source .venv/bin/activate
python -m pip install -r market-service/requirements.txt
cd market-service
python -m uvicorn app.main:app --reload --port 8001

Оставь сервер работать. Во втором терминале проверь ответ:

curl -i http://127.0.0.1:8001/health
