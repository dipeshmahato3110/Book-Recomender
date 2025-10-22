# Personalized Book Recommendation System

## Run with Docker Compose
```bash
docker compose up --build
```
- Frontend: http://localhost:3000  
- Backend API: http://localhost:8000  
- MySQL: port 3306 (root/root) - DB name: bookrec  

frontend/package.json
{
  "name": "bookrec-frontend",
  "version": "0.1.0",
  "private": true,
  "dependencies": {
    "react": "18.2.0",
    "react-dom": "18.2.0",
    "react-scripts": "5.0.1",
    "axios": "1.4.0"
  },
  "scripts": {
    "start": "react-scripts start",
    "build": "react-scripts build",
    "test": "react-scripts test --env=jest-environment-jsdom",
    "eject": "react-scripts eject"
  }
}
