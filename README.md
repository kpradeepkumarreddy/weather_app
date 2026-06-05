# Weather App

## Build Docker Image

docker build -t weather-app .

## Run Container

docker run -it -e API_KEY=<your_api_key> weather-app
