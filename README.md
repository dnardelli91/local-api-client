# Local API Client 🧪⚙️

A lightweight, offline-first Postman alternative built with Flask. Uses ~60MB RAM, requires no login, stores everything locally.

## Features

- ✅ **GET, POST, PUT, DELETE** request support
- ✅ **Environment variables** with `{{variable}}` interpolation
- ✅ **Local JSON storage** - requests saved to `requests.json`
- ✅ **Minimal UI** - list requests, execute, view response
- ✅ **No account/login required**
- ✅ **True offline-first** - works without internet

## Quick Start

```bash
# Clone or navigate to the project
cd local-api-client

# Create virtual environment (optional but recommended)
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate   # Windows

# Install dependencies
pip install -r requirements.txt

# Run the app
python app.py
```

Then open **http://localhost:5000** in your browser.

## Usage

1. **Create a Request**: Fill in method, URL, headers, body, and name
2. **Save**: Click "Save Request" to store locally
3. **Execute**: Click "Send" to run the request
4. **Environment Variables**: Use `{{variable}}` syntax in URLs, headers, or body

### Environment Variables

Click the ⚙️ button to add environments. Example:
```json
{
  "base_url": "https://api.example.com",
  "token": "your-secret-token"
}
```

Then use `{{base_url}}/users` in your requests.

## File Structure

```
local-api-client/
├── app.py           # Flask web application
├── requests.json    # Saved API requests
├── environments.json # Saved environments
├── templates/
│   └── index.html  # Single-page UI
├── requirements.txt
└── README.md
```

## Why This?

| Feature | Postman | Local API Client |
|---------|---------|------------------|
| Size | 600MB+ | ~60MB |
| Login required | Yes | No |
| Offline-first | Partial | Yes |
| Open source | Partial | Yes |

## License

MIT
