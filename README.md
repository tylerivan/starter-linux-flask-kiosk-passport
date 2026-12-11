# Passport Kiosk Self-Service Check using FaceOnLive SDK Linux Python Flask

> Confirm a traveller at a self-service passport kiosk.

**Engine:** Recognition service, port 8092  
**Deployment:** On-premise Linux or Docker  
**Language:** Python  
**SDK repo:** [Face-Recognition-SDK-Linux](https://github.com/FaceOnLive/Face-Recognition-SDK-Linux)

## Run it

1. Run `pip install -r requirements.txt`.
2. Start the recognition service on port 8092 and activate it.
3. Run `REFERENCE_IMAGE=/path/to/reference.jpg uvicorn main:app --port 8000`.

## Troubleshooting

- **`REFERENCE_IMAGE` error.** Point it at a readable reference photo before the backend starts.
- **License rejected in Docker.** The machine code changes between environments. Request the key for the code of the environment you deploy in.

## How it works

```
Browser  ->  Backend (Python, :8000)  ->  FaceOnLive service (:8092)  ->  decision
```

The SDK does the biometric work on-premise. This project only moves data between the screen and the SDK and turns the result into a decision.

## Files

- `main.py`
- `sdk_client.py`
- `requirements.txt`

## Configuration

| Setting | Default | Purpose |
|---|---|---|
| `FACE_SDK_URL` | `http://127.0.0.1:8092` | Address of the on-premise service |
| `REFERENCE_IMAGE` | none | Reference photo for 1:1 compare |

## About the use case

Kiosks need a live face match and a document read. Show the result on screen and hand off to staff on failure.

Reference: [Face-Recognition-SDK-Linux on GitHub](https://github.com/FaceOnLive/Face-Recognition-SDK-Linux) for the engine, and the [FaceOnLive organization](https://github.com/FaceOnLive) for other SDKs.
