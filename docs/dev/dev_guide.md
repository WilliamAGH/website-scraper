# Development Guide

## Environment Setup

Copy `.env.example` to `.env` at the repository root. The example uses `http://localhost:5005` for `API_URL` and `http://localhost:3005` for `APP_URL`. The backend uses `API_PORT` when set and otherwise reads the port from `API_URL`. Vite reads the frontend port from `APP_URL`.

## Installation

```bash
# Install backend dependencies from the repository root
uv sync --locked

# Install frontend dependencies
pnpm --dir app install
```

### Prerequisites
- Node.js 18+ (for frontend)
- Python 3.12+ (for backend)
- pnpm (for frontend package management)
- uv (for Python package management)

### IDE Configuration
For optimal development experience, configure your IDE with:

#### VSCode
1. Install recommended extensions:
   - ESLint with TypeScript support & Formatting
   - Python
   - Tailwind CSS IntelliSense

2. Workspace settings (`.vscode/settings.json`):
```json
{
  "editor.defaultFormatter": "esbenp.prettier-vscode",
  "editor.formatOnSave": true,
  "editor.codeActionsOnSave": {
    "source.fixAll.eslint": true
  },
  "typescript.tsdk": "app/node_modules/typescript",
  "python.analysis.typeCheckingMode": "strict"
}
```

### TypeScript Configuration
The project uses a dual TypeScript configuration:

1. `app/tsconfig.json` (Main configuration):
```json
{
  "compilerOptions": {
    "target": "ES2020",
    "lib": ["ES2020", "DOM", "DOM.Iterable"],
    "module": "ESNext",
    "moduleResolution": "bundler",
    "baseUrl": ".",
    "paths": {
      "@/*": ["./src/*"]
    }
  }
}
```

2. `app/tsconfig.node.json` (Vite/Node configuration):
```json
{
  "compilerOptions": {
    "composite": true,
    "module": "ESNext",
    "moduleResolution": "bundler"
  }
}
```

### ESLint Setup
Run `pnpm --dir app run lint` from the repository root. The [ESLint configuration](../../app/.eslintrc.cjs) resolves both TypeScript projects relative to its own directory.

### Environment Variables
1. Copy `.env.example` to `.env`
2. Configure required variables:
   - `API_URL` and `APP_URL` for server locations
   - `SESSION_SECRET` for security
   - Optional: `DATABASE_URL` for custom database

### Development Workflow
1. Start the backend from the repository root:
   ```bash
   uv run --locked python api/main.py
   ```

2. Start frontend development server:
   ```bash
   pnpm --dir app run dev
   ```

3. With the example configuration, open:
   - Frontend: http://localhost:3005
   - Backend API: http://localhost:5005

### Code Organization
- Use absolute imports with `@/` prefix
- Follow component-based architecture
- Keep business logic in dedicated hooks
- Use TypeScript for all new code
- Follow ESLint and Prettier rules

### Testing
1. Run frontend tests:
   ```bash
   cd app && pnpm test
   ```

2. Check backend types from the repository root:
   ```bash
   uv run --locked pyright --project . api
   ```
   The tracked Python import test requires `types_def`, which is missing from the repository. The type check does not replace that test.

### Building for Production
1. Build frontend:
   ```bash
   cd app && pnpm build
   ```

2. Install the backend’s locked dependencies from the repository root:
   ```bash
   uv sync --locked --no-dev
   ```