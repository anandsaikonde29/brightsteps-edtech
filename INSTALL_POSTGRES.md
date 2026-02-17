# PostgreSQL Installation Guide for macOS

## Option 1: Install via Homebrew (Recommended)

```bash
# 1. Install Homebrew (if not installed)
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# 2. Install PostgreSQL
brew install postgresql@14

# 3. Start PostgreSQL service
brew services start postgresql@14

# 4. Add PostgreSQL to your PATH
echo 'export PATH="/opt/homebrew/opt/postgresql@14/bin:$PATH"' >> ~/.zshrc
source ~/.zshrc

# 5. Verify installation
psql --version
createdb --version

# 6. Create the database
createdb brightsteps
```

## Option 2: Install Postgres.app (Easier GUI Option)

1. Download from: https://postgresapp.com/
2. Install the app
3. Launch Postgres.app
4. Click "Initialize" to create a new server
5. The app will add PostgreSQL to your PATH automatically
6. Open Terminal and run:
   ```bash
   createdb brightsteps
   ```

## Option 3: Use SQLite for Quick Testing

If you want to get started immediately without PostgreSQL:

1. Edit `backend/config.py` and change:
   ```python
   SQLALCHEMY_DATABASE_URI = 'sqlite:///brightsteps.db'
   ```

2. Skip the `createdb` step and proceed with setup

**Note**: SQLite works for development but PostgreSQL is recommended for production.

## Verify PostgreSQL Installation

After installation, verify it works:

```bash
# Check if PostgreSQL is running
pg_isready

# Connect to PostgreSQL
psql postgres

# Create database
CREATE DATABASE brightsteps;
\q

# Verify database exists
psql -l | grep brightsteps
```

## Troubleshooting

**If `createdb` still not found after installation:**
- Restart your terminal
- Check PATH: `echo $PATH`
- Try full path: `/opt/homebrew/opt/postgresql@14/bin/createdb brightsteps`

**If connection refused:**
- Start PostgreSQL: `brew services start postgresql@14`
- Check status: `brew services list`

**If authentication fails:**
- Default user is usually your macOS username
- Check in `.env`: `postgresql://YOUR_USERNAME@localhost:5432/brightsteps`


