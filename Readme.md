# Setup & Installation

## 1. Prerequisites

- Docker and Docker Compose installed.
- (Optional) NVIDIA Container Toolkit for GPU acceleration if using deep learning models.

---

## 2. Add Your Models

Place your trained `.pkl` or `.joblib` files into the local `./models` directory.

The API automatically scans this folder at startup and creates endpoints based on the filenames.

---

## 3. Deploy

Run the following command from the root directory to build and start the server:

```bash
docker-compose up -d --build
```

---

# API Usage

The server automatically maps files in the `/models` folder to a `/predict/{model_name}` endpoint.

## Example Request

If you have a file named `maternal_health.pkl`, call it via:

- **URL:**  
  `POST http://<your-server-ip>:8060/predict/maternal_health`

- **Header:**  
  `Content-Type: application/json`

- **Body:**

```json
{
  "features": [25.0, 120.5, 1.0, 0.0]
}
```

---

## Example Response

```json
{
  "model": "maternal_health",
  "prediction": 1,
  "status": "success"
}
```

---

# Key Features

- **Dynamic Routing**  
  Add new models to the `/models` folder without changing a single line of code.

- **Memory Management**  
  Models are loaded into RAM once at startup for sub-millisecond inference.

- **Interactive Docs**  
  Visit `http://<your-server-ip>:8060/docs` to test all models via Swagger UI.

- **Scalability**  
  Uses Uvicorn workers to handle concurrent requests efficiently.

---

# Configuration

## Port

The default port is `8060`.

You can change this in `docker-compose.yml`.

---

## Worker Count

Adjust workers in the Dockerfile or Compose file to match your server's CPU cores.

---

## Security

Ensure this server is behind a VPN or Reverse Proxy (Nginx) if exposing it to the public internet.

---

## Deployment Note

Developed for robust AI deployment in local server environments.