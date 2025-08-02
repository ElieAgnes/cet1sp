FROM python:3.10

COPY ./ ./bot_discord

COPY requirements.txt .

USER root

RUN apt-get -y update && apt-get -y upgrade && apt-get install -y ffmpeg

RUN pip install --upgrade pip

RUN pip install --no-cache-dir -r requirements.txt

CMD ["python", "bot_discord/bot.py"]