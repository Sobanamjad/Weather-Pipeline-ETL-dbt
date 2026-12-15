# Weather ETL Pipeline with dbt

A complete weather data ETL pipeline that fetches weather data from Open-Meteo API, transforms it, loads it into PostgreSQL database, and uses dbt for data transformation and analytics.

![Python](https://img.shields.io/badge/Python-3.12-blue?style=flat&logo=python)
![dbt](https://img.shields.io/badge/dbt-1.13-orange?style=flat&logo=dbt)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-blue?style=flat&logo=postgresql)
![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-Automated-green?style=flat&logo=github-actions)

## 🚀 Features

- **Automated ETL Pipeline**: Daily weather data extraction, transformation, and loading
- **Open-Meteo API Integration**: Fetches real-time weather data
- **PostgreSQL Database**: Stores weather data using Neon cloud database
- **dbt Transformation**: Advanced data models for analytics
- **GitHub Actions**: Scheduled daily execution (12:00 UTC)
- **Data Quality Tests**: dbt tests for data validation
- **Multiple Analytics Models**: Daily summary, hourly patterns, rainfall analysis, temperature alerts, weekly trends

## 📊 dbt Models

| Model | Description |
|-------|-------------|
| `weather_summary` | Daily weather aggregations (avg temp, max/min, humidity, rainfall) |
| `hourly_patterns` | Hourly weather patterns analysis |
| `rainfall_analysis` | Rainfall categories (Heavy/Moderate/Light/No Rain) |
| `temperature_alerts` | High/low temperature alerts (>35°C, <5°C) |
| `weekly_trends` | Weekly weather trends and aggregations |

## 🛠️ Tech Stack

- **ETL**: Python (pandas, requests, sqlalchemy)
- **Database**: PostgreSQL (Neon)
- **Transformation**: dbt (dbt-postgres)
- **Orchestration**: GitHub Actions
- **API**: Open-Meteo Weather API

## 📋 Prerequisites

- Python 3.12+
- PostgreSQL database (Neon recommended)
- dbt installed
- GitHub account (for GitHub Actions)

## 🔧 Installation

1. **Clone the repository**
```bash
git clone https://github.com/Sobanamjad/Weather-Pipeline-ETL-dbt.git
cd weather-ETL-Pipeline-dbt
```

2. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install Python dependencies**
```bash
pip install pandas requests sqlalchemy psycopg python-dotenv
```

4. **Install dbt**
```bash
pip install dbt-postgres
```

5. **Set up environment variables**
Create a `.env` file:
```env
DATABASE_URL=postgresql://user:password@host:port/database?sslmode=require
```

6. **Configure dbt profiles**
Create `~/.dbt/profiles.yml`:
```yaml
weather_dbt:
  outputs:
    dev:
      type: postgres
      host: your-host
      port: 5432
      user: your-user
      pass: your-password
      dbname: your-database
      schema: public
      threads: 1
      sslmode: require
  target: dev
```

## 🚀 Usage

### Manual ETL Execution

Run the complete ETL pipeline:
```bash
python etl_pipeline.py
```

### Run dbt Models

```bash
cd weather_dbt
dbt run
```

### Run dbt Tests

```bash
dbt test
```

### Generate dbt Documentation

```bash
dbt docs generate
dbt docs serve
```

## 📁 Project Structure

```
weather-ETL-Pipeline-dbt/
├── app.py                      # Simple weather API fetcher
├── etl_pipeline.py             # Complete ETL pipeline
├── config/
│   └── database.py             # Database connection configuration
├── data/
│   ├── raw/                    # Raw weather data CSV
│   └── processed/              # Transformed weather data CSV
├── weather_dbt/
│   ├── models/
│   │   ├── weather_summary.sql
│   │   ├── hourly_patterns.sql
│   │   ├── rainfall_analysis.sql
│   │   ├── temperature_alerts.sql
│   │   └── weekly_trends.sql
│   ├── dbt_project.yml         # dbt project configuration
│   └── schema.yml              # Model schema and tests
├── .github/
│   └── workflows/
│       └── weather_pipeline.yml # GitHub Actions workflow
├── .env                        # Environment variables
└── requirements.txt            # Python dependencies
```

## 🔄 GitHub Actions Workflow

The pipeline runs automatically daily at 12:00 UTC via GitHub Actions:

1. **Fetch Weather Data**: Calls Open-Meteo API
2. **Transform Data**: Process and clean weather data
3. **Load to Database**: Store in PostgreSQL
4. **Run dbt Models**: Create analytics views
5. **Run dbt Tests**: Validate data quality

### Manual Trigger

You can also manually trigger the workflow from GitHub Actions tab.

## 📊 Database Schema

### weather_data (Raw Table)
| Column | Type | Description |
|--------|------|-------------|
| time | timestamp | Observation time |
| temperature_2m | float | Temperature (°C) |
| relative_humidity_2m | float | Humidity (%) |
| precipitation | float | Precipitation (mm) |
| wind_speed_10m | float | Wind speed (km/h) |
| date | date | Date |
| hour | integer | Hour of day |
| day_name | text | Day name |
| month | integer | Month number |
| loaded_at | timestamp | Load timestamp |

### dbt Views

All dbt models are created as views for performance and flexibility.

## 🧪 Testing

### dbt Tests

Run all data quality tests:
```bash
dbt test
```

### Test Coverage

- Not null tests on key columns
- Unique tests on date fields
- Custom tests for data validation

## 🎯 Error Handling

The ETL pipeline includes basic error handling:
- API request validation
- Database connection checks
- Data format validation
- Exit codes for failure scenarios

## 🔒 Security

- **Environment Variables**: Database credentials stored in `.env` and GitHub Secrets
- **SSL Connection**: PostgreSQL connections use SSL
- **Secrets Management**: GitHub Actions uses encrypted secrets

## 📈 Monitoring

### Logs

ETL pipeline logs are stored in `logs/etl_pipeline.log`

### dbt Logs

dbt logs are stored in `weather_dbt/logs/dbt.log`

## 🚢 Deployment

### Neon Database Setup

1. Create a Neon account at [neon.tech](https://neon.tech)
2. Create a new database
3. Copy connection string
4. Add to `.env` file

### GitHub Actions Setup

1. Fork/clone this repository
2. Add secrets in GitHub Settings:
   - `DATABASE_URL`
   - `DB_HOST`
   - `DB_USER`
   - `DB_PASSWORD`
   - `DB_NAME`
3. Enable GitHub Actions
4. Workflow will run automatically

## 🔗 Related Projects

- [Weather Dashboard](https://github.com/Sobanamjad/weather-dashboard) - Next.js analytics dashboard

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is licensed under the MIT License.

## 📞 Support

For issues and questions, please open an issue on GitHub.
