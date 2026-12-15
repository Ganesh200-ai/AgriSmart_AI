
# AgriSmart AI – AI-Based Agriculture Intelligence Platform

AgriSmart AI is a web-based agriculture intelligence platform developed using Python, Django, MySQL, and Machine Learning.

The platform helps farmers access agriculture-related information through features such as crop recommendation, soil management, weather monitoring, fertilizer guidance, crop planning, yield prediction, and plant disease detection.

It also provides a government dashboard for monitoring farmer activities, disease detection submissions, weather alerts, and agriculture-related statistics.

## Live Demo

The production app is hosted on Railway: [AgriSmart AI](https://agrismartai-production.up.railway.app/).

The `/health/` endpoint is used by Railway to check app health.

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

```bash
git clone https://github.com/Ganesh200-ai/AgriSmart_AI.git
```

### 2. Open the Project Folder

cd AgriSmart_AI

### 3. Create a Virtual Environment

python -m venv .venv

### 4. Activate the Environment (Windows PowerShell)

.venv\Scripts\Activate.ps1

### 5. Install Dependencies

pip install -r requirements.txt

### 6. Configure MySQL

Create a local MySQL database named `agrismart_db`, then create a `.env` file in the project root for local settings:

```dotenv
DJANGO_SECRET_KEY=<your-local-secret-key>
DJANGO_DEBUG=True
DJANGO_ALLOWED_HOSTS=127.0.0.1,localhost
DB_NAME=agrismart_db
DB_USER=root
DB_PASSWORD=<your-mysql-password>
DB_HOST=localhost
DB_PORT=3306
```

Generate a secret key with:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

`.env` is excluded from Git. Keep credentials and production secrets out of the repository.

### 7. Apply Migrations

python manage.py migrate

### 8. Create a Superuser

python manage.py createsuperuser

### 9. Start the Development Server

python manage.py runserver

Open the following address in your browser:

http://127.0.0.1:8000/

## Railway Deployment

The production app is available at [https://agrismartai-production.up.railway.app/](https://agrismartai-production.up.railway.app/). The repository includes `railway.json` and `Procfile` for Railway deployment.

1. Create a Railway project and deploy this GitHub repository.
2. Add a Railway MySQL database and link it to the web service.
3. Set these variables in the Railway web service:

```text
DJANGO_SECRET_KEY=<a-long-random-secret>
DJANGO_DEBUG=False
DJANGO_ALLOWED_HOSTS=agrismartai-production.up.railway.app
CSRF_TRUSTED_ORIGINS=https://agrismartai-production.up.railway.app
```

If you use a custom Railway domain, set the host and trusted origin to that domain instead. Railway's `MYSQLDATABASE`, `MYSQLUSER`, `MYSQLPASSWORD`, `MYSQLHOST`, and `MYSQLPORT` variables are detected automatically when the MySQL service is linked.

The deployment command applies database migrations and collects static files before starting Gunicorn. Railway uses `/health/` for its health check. Set production secrets through Railway's service variables; never commit them to GitHub.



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
