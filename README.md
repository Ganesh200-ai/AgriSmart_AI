
# AgriSmart AI – AI-Based Agriculture Intelligence Platform

AgriSmart AI is a web-based agriculture intelligence platform developed using Python, Django, MySQL, and Machine Learning.

The platform helps farmers access agriculture-related information through features such as crop recommendation, soil management, weather monitoring, fertilizer guidance, crop planning, yield prediction, and plant disease detection.

It also provides a government dashboard for monitoring farmer activities, disease detection submissions, weather alerts, and agriculture-related statistics.

## Project Objective

The main objective of AgriSmart AI is to develop a centralized platform that combines web development, database management, and machine learning to support agriculture-related decision-making.


## Technologies Used

### Frontend
- HTML
- CSS
- JavaScript
- Bootstrap (only if used in the project)

### Backend
- Python
- Django

### Database
- MySQL

### Machine Learning
- Scikit-learn
- PyTorch
- Torchvision
- NumPy
- Pandas
- Joblib
- Pillow

### Tools
- Visual Studio Code
- MySQL Workbench
- Git and GitHub


## Main Features

### Farmer Module
- Farmer registration and login
- Farmer dashboard
- Soil test management
- AI-based crop recommendation
- Crop recommendation history
- Weather information
- Fertilizer guidance
- Crop calendar and activity tracking
- Crop yield prediction
- Plant disease image detection
- Weather-based risk alerts

### Government Module
- Government staff authentication
- Farmer statistics
- District-wise analytics
- Crop recommendation analytics
- Plant disease monitoring
- Weather alert monitoring
- Government analytics dashboard

### AI and Machine Learning
- Crop recommendation using Random Forest
- Yield prediction using Random Forest Regression
- Tomato leaf disease classification using MobileNetV3-Small


## Project Workflow

1. A farmer registers and logs into the platform.
2. The farmer enters soil information and other agricultural details.
3. The crop recommendation module processes the submitted information.
4. The farmer can view weather information and fertilizer guidance.
5. The farmer can create crop plans and track agricultural activities.
6. The yield prediction module estimates crop yield.
7. The farmer uploads a tomato leaf image for disease classification.
8. Weather information can be analyzed to generate risk alerts.
9. Government staff can monitor submitted records through analytics dashboards.



## Installation and Setup

### 1. Clone the Repository

git clone YOUR_GITHUB_REPOSITORY_URL

### 2. Open the Project Folder

cd AgriSmart_AI

### 3. Create a Virtual Environment

python -m venv .venv

### 4. Activate the Environment (Windows PowerShell)

.venv\Scripts\Activate.ps1

### 5. Install Dependencies

pip install -r requirements.txt

### 6. Configure MySQL

Create a MySQL database named:

agrismart_db

Configure the database credentials in your Django environment settings.

### 7. Apply Migrations

python manage.py migrate

### 8. Create a Superuser

python manage.py createsuperuser

### 9. Start the Development Server

python manage.py runserver

Open the following address in your browser:

http://127.0.0.1:8000/

## Railway Deployment

The repository includes `railway.json` and `Procfile` for Railway deployment.

1. Create a Railway project and deploy this GitHub repository.
2. Add a Railway MySQL database and link it to the web service.
3. Set these web-service variables:

```text
DJANGO_SECRET_KEY=<a-long-random-secret>
DJANGO_DEBUG=False
DJANGO_ALLOWED_HOSTS=<your-railway-domain>
CSRF_TRUSTED_ORIGINS=https://<your-railway-domain>
```

Railway's `MYSQLDATABASE`, `MYSQLUSER`, `MYSQLPASSWORD`, `MYSQLHOST`, and `MYSQLPORT` variables are also detected automatically.

The deployment command applies migrations and collects static files, then starts Gunicorn. Railway uses `/health/` for the health check.



## Model Limitations

- Crop recommendation and yield prediction models require validation using reliable regional agricultural datasets.
- The current yield prediction model uses a synthetic demonstration dataset.
- The plant disease model is trained for three tomato leaf categories only.
- Model confidence scores do not guarantee prediction correctness.
- Weather risk thresholds are illustrative and are not official agricultural advisories.
- The platform is a demonstration project and its outputs should not replace expert agricultural advice.


## Screenshots

### Farmer Dashboard
![Farmer Dashboard](screenshots/farmer-dashboard.png)

### Crop Recommendation
![Crop Recommendation](screenshots/crop-recommendation.png)

### Government Analytics
![Government Analytics](screenshots/government-analytics.png)


## Future Enhancements

- Integration of real-time soil data.
- Support for additional crop disease categories.
- Integration of regional agricultural datasets.
- Improved yield prediction using validated field data.
- Satellite imagery-based crop monitoring.
- Multilingual farmer support.
- SMS and mobile notifications.
- Integration of expert-verified agricultural recommendations.
