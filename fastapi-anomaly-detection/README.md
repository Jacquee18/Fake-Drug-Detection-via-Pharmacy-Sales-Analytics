# FastAPI Anomaly Detection

This project implements an API for anomaly detection, specifically designed to flag suspicious pharmacies, suppliers, and brands based on predefined rules.

## Project Structure

```
fastapi-anomaly-detection
├── src
│   ├── main.py                # Entry point of the application
│   ├── api
│   │   └── routes.py          # API routes for handling requests
│   ├── models
│   │   └── anomaly.py         # Data models for representing anomalies
│   ├── services
│   │   └── detection.py       # Logic for anomaly detection
│   ├── rules
│   │   └── predefined_rules.py # Predefined rules for flagging anomalies
│   └── types
│       └── index.py           # Custom types and interfaces
├── requirements.txt            # Project dependencies
└── README.md                   # Project documentation
```

## Setup Instructions

1. Clone the repository:
   ```
   git clone <repository-url>
   cd fastapi-anomaly-detection
   ```

2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Run the application:
   ```
   uvicorn src.main:app --reload
   ```

## Usage

Once the application is running, you can access the API at `http://127.0.0.1:8000`.

### API Endpoints

- **GET /anomalies**: Retrieve a list of detected anomalies.
- **POST /anomalies/flag**: Flag a suspicious pharmacy, supplier, or brand based on predefined rules.

## Contributing

Contributions are welcome! Please open an issue or submit a pull request for any improvements or bug fixes.

## License

This project is licensed under the MIT License. See the LICENSE file for details.