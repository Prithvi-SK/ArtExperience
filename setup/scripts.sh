# Set Git user name and email
git config user.name "prithvi-personal"
git config user.email "prithvi.sk.0509@gmail.com"


# Create react app
npm create vite@latest frontend -- --template react-ts
# linting is ESLint and No dev tools were added.
cd frontend
npm install


# Create services dir using uv
uv init --app --name identity-service
uv add "fastapi[standard]" pydantic-settings httpx
uv add --dev pytest ruff
cd services/identity
uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# Run docker compose
docker compose -f infrastructure/docker-compose.yml up
docker compose -f infrastructure/docker-compose.yml down