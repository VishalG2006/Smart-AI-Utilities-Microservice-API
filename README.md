# Smart AI Utilities Microservice API

A FastAPI-based microservice project that provides AI-powered utility APIs for text and image processing.

## 🚀 Features

- Text Analysis
- Sentiment Analysis
- Text Processing
- Image Processing
- Health Check API
- REST API architecture using FastAPI
- Automatic API documentation with Swagger UI

## 🛠️ Technologies Used

- Python
- FastAPI
- Uvicorn
- Pydantic
- Pillow
- Python Multipart

## 📁 Project Structure

```text
Smart-AI-Utilities-Microservice-API/
│
├── app/
│   ├── routes/
│   │   ├── health.py
│   │   ├── image.py
│   │   └── text.py
│   │
│   ├── schemas/
│   │   └── text_schema.py
│   │
│   ├── services/
│   │   ├── image_service.py
│   │   └── text_service.py
│   │
│   ├── __init__.py
│   └── main.py
│
├── .gitignore
├── requirements.txt
└── README.md