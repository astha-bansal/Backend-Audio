# Audio Transport API

A secure backend API built using FastAPI for uploading, transporting, and streaming audio files using chunk-based transfer.

---

# Objective

The goal of this project is to implement a stable and secure audio transport system that supports:

- Chunk-based audio upload
- Audio streaming
- Upload recovery after interruption
- Secure API access
- Audio metadata management

---

# Features

- Secure API-key authentication
- Chunk-based audio upload
- Chunk tracking and upload status
- Resume upload support after interruption
- Audio streaming using StreamingResponse
- Audio metadata endpoint
- Audio delete endpoint
- Client-side chunk uploader
- Swagger API testing support

---

# Tech Stack

- Python
- FastAPI
- Uvicorn
- Requests Library
- Swagger UI

---

# Project Structure

```text
audio_transport_api/
│
├── app/
│   ├── main.py
│   │
│   ├── routes/
│   │   └── audio.py
│   │
│   ├── services/
│   │   └── audio_service.py
│   │
│   └── auth/
│       └── security.py
│
├── uploads/
│
├── client.py
│
├── requirements.txt
│
└── README.md
```

---

# Installation

## Clone Repository

```bash
git clone <your-repo-link>
cd audio_transport_api
```

---

## Create Virtual Environment

### Windows

```bash
python -m venv .venv
```

Activate environment:

```bash
source .venv/Scripts/activate
```

---

### Linux/Mac

```bash
python -m venv .venv
source .venv/bin/activate
```

---

# Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Run FastAPI Server

```bash
uvicorn app.main:app --reload
```

Server runs at:

```text
http://127.0.0.1:8000
```

---

# Swagger Documentation

FastAPI automatically provides Swagger UI for API testing and documentation.

Open Swagger UI:

```text
http://127.0.0.1:8000/docs
```

Swagger was used to:

- Test API endpoints
- Verify API-key authentication
- Test streaming endpoints
- Validate upload-status responses
- Test metadata APIs
- Test delete functionality

The Swagger interface provides an interactive way to execute and validate backend APIs directly from the browser.

---

# API Authentication

The API uses API-key based authentication.

Header:

```text
x-api-key: internship_secret
```

---

# API Endpoints

---

## 1. Home Endpoint

### Endpoint

```http
GET /
```

### Response

```json
{
  "message": "Audio Transport API Running"
}
```

---

## 2. Upload Audio Chunks

### Endpoint

```http
POST /upload-chunk
```

### Form Data

| Field | Type |
|---|---|
| filename | string |
| chunk_number | integer |
| total_chunks | integer |
| file | audio file |

### Headers

```text
x-api-key: internship_secret
```

### Response

```json
{
  "message": "Chunk received",
  "chunk_number": 1
}
```

Final chunk response:

```json
{
  "message": "Upload complete",
  "filename": "audio1.mp3"
}
```

---

## 3. Upload Status

### Endpoint

```http
GET /upload-status/{filename}
```

### Response

```json
{
  "received_chunks": [1,2,3]
}
```

This endpoint helps resume uploads after interruption.

---

## 4. Secure Audio Streaming

### Endpoint

```http
GET /stream/{filename}
```

### Headers

```text
x-api-key: internship_secret
```

Streams audio in chunks using StreamingResponse.

---

## 5. Demo Stream

### Endpoint

```http
GET /demo-stream/{filename}
```

Streams audio directly in browser without authentication.

Example:

```text
http://127.0.0.1:8000/demo-stream/audio1.mp3
```

---

## 6. Audio Metadata

### Endpoint

```http
GET /audio/{filename}
```

### Response

```json
{
  "filename": "audio1.mp3",
  "size_bytes": 205470
}
```

---

## 7. Delete Audio

### Endpoint

```http
DELETE /audio/{filename}
```

### Response

```json
{
  "message": "deleted"
}
```

---

# Chunk Transport Working

The client splits audio files into fixed-size chunks before upload.

Example:

```text
audio1.mp3
    ↓
Chunk 1
Chunk 2
Chunk 3
...
```

Each chunk is uploaded separately to the backend.

The backend stores uploaded chunks in a temporary `.part` file.

---

# Dropped Packet Handling

If network interruption occurs during upload:

```text
Chunk 1 ✓
Chunk 2 ✓
Connection Lost ❌
```

The server keeps track of successfully received chunks.

Using:

```http
GET /upload-status/{filename}
```

the client can resume upload from the next missing chunk instead of restarting from the beginning.

---

# Client-Side Chunk Upload

Run:

```bash
python client.py
```

Enter audio filename:

```text
audio3.mp3
```

The client:

1. Splits audio into chunks
2. Uploads chunks sequentially
3. Sends chunk metadata
4. Handles transport automatically

Example:

```text
Chunk 1 uploaded
Chunk 2 uploaded
Chunk 3 uploaded
...
```

---

# Demonstrating Interrupted Upload

Temporarily add:

```python
if chunk_number == 2:
    break
```

inside `client.py`.

This simulates network interruption after chunk 2.

Run:

```bash
python client.py
```

Check upload status:

```text
http://127.0.0.1:8000/upload-status/audio3.mp3
```

Expected response:

```json
{
  "received_chunks":[1,2]
}
```

This demonstrates dropped-packet recovery support.

Remove the temporary break condition and rerun the client to complete upload.

---

# Streaming Mechanism

Audio streaming is implemented using FastAPI's `StreamingResponse`.

Audio data is streamed in chunks instead of loading the complete file into memory.

Benefits:

- Lower memory usage
- Better scalability
- Faster playback start

---

# Testing Performed

The following testing procedures were performed:

- API endpoint testing
- Authentication testing
- Chunk upload testing
- Upload interruption testing
- Streaming validation
- Metadata validation
- Delete functionality testing

Testing tools used:

- Swagger UI
- Browser testing
- client.py
- curl commands

---

# Limitations

- Chunks are expected to arrive sequentially
- Upload status is stored in memory
- No database integration
- No JWT authentication
- No HTTP Range request support

---

# Future Improvements

- Database support
- JWT authentication
- HTTP Range request support
- Parallel chunk uploads
- Cloud storage integration
- Retry mechanism for failed chunks
- WebSocket-based streaming

---

# Author

Astha Bansal

Backend Audio Module — Audio Transport API