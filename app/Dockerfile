FROM python:alpine

WORKDIR /usr/src/app

ENV FLASK\_APP=app.py 
ENV FLASK\_RUN\_HOST=0.0.0.0

COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["flask", "run"]
