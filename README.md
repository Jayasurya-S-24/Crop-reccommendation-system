# Automatic Crop Recommendation System

A full-stack ML application that recommends suitable crops using only four environmental/soil parameters:

- Temperature
- Rainfall
- Humidity
- Soil pH

## Architecture

React + Vite frontend -> Flask REST API -> PostgreSQL + trained ML model

The ML training compares:

- Support Vector Machine (SVM)
- XGBoost

The best model is selected using weighted F1 score with accuracy as a tie-breaker and saved as `crop_model.pkl`.

## Important dataset note

The Kaggle dataset contains N, P, K, temperature, humidity, pH, rainfall and label. This project deliberately trains on only:

```text
temperature
humidity
ph
rainfall
```

N, P and K are ignored.

Dataset:
https://www.kaggle.com/datasets/atharvaingle/crop-recommendation-dataset

Download `Crop_recommendation.csv` and place it at:

```text
backend/app/ml/dataset/Crop_recommendation.csv
```

## PostgreSQL setup

Create the database:

```sql
CREATE DATABASE crop_recommendation;
```

Update `backend/.env`:

```env
DATABASE_URL=postgresql://postgres:YOUR_PASSWORD@localhost:5432/crop_recommendation
JWT_SECRET_KEY=YOUR_LONG_RANDOM_SECRET
FRONTEND_ORIGIN=http://localhost:5173
```

## Backend setup

Open a terminal:

```bash
cd backend
python -m venv venv
```

Windows:

```bash
venv\Scripts\activate
```

Install:

```bash
pip install -r requirements.txt
```

Train the models:

```bash
python -m app.ml.train_model
```

This creates:

```text
backend/app/ml/models/crop_model.pkl
backend/app/ml/models/model_metrics.json
```

Evaluate:

```bash
python -m app.ml.evaluate_model
```

Initialize the database migration:

```bash
flask --app run.py db init
flask --app run.py db migrate -m "Initial schema"
flask --app run.py db upgrade
```

Run Flask:

```bash
python run.py
```

Backend:
http://localhost:5000

Health check:
http://localhost:5000/api/health

## Frontend setup

Open another terminal:

```bash
cd frontend
npm install
npm run dev
```

Frontend:
http://localhost:5173

## Chatbot

The backend keeps the chatbot API key secret. Set:

```env
CHATBOT_API_URL=YOUR_OPENAI_COMPATIBLE_CHAT_COMPLETIONS_ENDPOINT
CHATBOT_API_KEY=YOUR_API_KEY
CHATBOT_MODEL=YOUR_MODEL_NAME
```

The service sends:

```json
{
  "messages": [
    {"role": "system", "content": "..."},
    {"role": "user", "content": "..."}
  ]
}
```

If your provider uses a different request/response format, modify only:

```text
backend/app/services/chatbot_service.py
```

Do not put the chatbot API key in the React `.env`.

## Main API endpoints

### Authentication

```text
POST /api/auth/signup
POST /api/auth/login
GET  /api/auth/me
POST /api/auth/logout
```

### Recommendation

```text
POST /api/recommend
GET  /api/recommendations/history
```

Request:

```json
{
  "temperature": 25.5,
  "humidity": 80,
  "ph": 6.5,
  "rainfall": 200
}
```

### Analytics

```text
GET /api/analytics/summary
GET /api/analytics/crop-distribution
GET /api/analytics/trends
GET /api/analytics/confidence
GET /api/analytics/recent
```

### Chatbot

```text
POST /api/chat
```

## Database

PostgreSQL stores application data, not the ML training CSV.

Tables:

```text
users
predictions
```

`users` stores account information and password hashes.

`predictions` stores:

```text
user_id
temperature
humidity
ph
rainfall
recommended_crop
confidence
model_name
created_at
```

## ML workflow

```text
Kaggle CSV
   |
   v
Data validation
   |
   v
Select 4 features
   |
   v
Train/Test split
   |
   +------ SVM ------+
   |                 |
   +---- XGBoost ----+
           |
           v
Compare metrics
           |
           v
Select best model
           |
           v
Save crop_model.pkl
           |
           v
Flask prediction API
```

## Security

- Passwords are hashed.
- JWT protects user-specific APIs.
- Database credentials stay in `.env`.
- Chatbot API keys stay in the Flask backend.
- React never directly calls the private chatbot API.
- User prediction history is filtered by authenticated user ID.
