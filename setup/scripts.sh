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