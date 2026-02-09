# Flask TODO API

Simple REST API for task management built with Flask and tested with pytest.

## Features

- ✅ Create tasks
- ✅ List all tasks
- ✅ Update task status
- ✅ Delete tasks
- ✅ Full test coverage with pytest

## Tech Stack

- **Backend:** Flask 3.0
- **Testing:** pytest 7.4
- **Language:** Python 3.8+

## Quick Start

### Installation
```bash
pip install -r requirements.txt
```

### Run the API
```bash
python app.py
```

API will be available at `http://localhost:5000`

### Run Tests
```bash
pytest tests/ -v
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/health` | Health check |
| GET | `/todos` | List all tasks |
| POST | `/todos` | Create new task |
| PUT | `/todos/<id>` | Update task |
| DELETE | `/todos/<id>` | Delete task |

## Example Usage

### Create a task
```bash
curl -X POST http://localhost:5000/todos \
  -H "Content-Type: application/json" \
  -d '{"title": "Learn Flask"}'
```

### Get all tasks
```bash
curl http://localhost:5000/todos
```

### Mark task as complete
```bash
curl -X PUT http://localhost:5000/todos/1 \
  -H "Content-Type: application/json" \
  -d '{"completed": true}'
```

## Author

**Hermano Vivaldi**
- GitHub: [@hhvivaldi](https://github.com/hhvivaldi)
- LinkedIn: [hhvivaldi](https://linkedin.com/in/hhvivaldi)

## License

MIT
