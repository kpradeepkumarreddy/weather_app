# Weather App

A simple Python weather application using the OpenWeatherMap API.

## Requirements

- Docker
- OpenWeatherMap API Key

## Build

docker build -t weather-app .

## Run

docker run -it -e API_KEY=<your_api_key> weather-app
