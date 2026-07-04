# Cloud Posture Scanner

The application discovers EC2 instances and S3 buckets, performs a set of CIS-inspired security checks, stores scan results in DynamoDB, and allows users to trigger a fresh scan from the frontend.

## Technologies Used

### Frontend

- React
- Vite
- Axios
- Tailwind CSS

### Backend

- FastAPI
- Python
- boto3

### AWS Services

- EC2
- S3
- IAM
- CloudTrail
- DynamoDB

## How It Works

1. The React frontend sends requests to the FastAPI backend using Axios.
2. FastAPI uses boto3 to communicate with AWS.
3. AWS resources are scanned and security checks are executed.
4. Scan results are stored in DynamoDB.
5. The frontend displays the latest scan results.

## Running the Project

### Clone the repository

```bash
git clone https://github.com/rootxkirti/cloud-posture-scanner.git
```

### Backend

```bash
cd backend

python -m venv venv
```

Activate the virtual environment.

Windows:

```bash
venv\Scripts\activate
```

Install dependencies.

```bash
pip install -r requirements.txt
```

Configure AWS credentials.

```bash
aws configure
```

Start the backend.

```bash
uvicorn app.main:app --reload
```

The backend will be available at:

```
http://127.0.0.1:8000
```

Swagger documentation:

```
http://127.0.0.1:8000/docs
```

### Frontend

```bash
cd frontend

npm install

npm run dev
```

The frontend will be available at:

```
http://localhost:5173
```


## Author

Kirti Jaiswal

GitHub: https://github.com/rootxkirti