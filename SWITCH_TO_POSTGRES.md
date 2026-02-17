# How to Switch from SQLite to PostgreSQL

When you're ready to switch to PostgreSQL, follow these steps:

## Step 1: Install PostgreSQL

See `INSTALL_POSTGRES.md` for detailed installation instructions.

Quick version:
```bash
brew install postgresql@14
brew services start postgresql@14
```

## Step 2: Create PostgreSQL Database

```bash
createdb brightsteps
```

## Step 3: Update Configuration

Edit `backend/.env` file and change:

```env
# From SQLite:
DATABASE_URL=sqlite:///brightsteps.db

# To PostgreSQL:
DATABASE_URL=postgresql://your_username@localhost:5432/brightsteps
```

**Note:** Replace `your_username` with your actual PostgreSQL username (usually your macOS username).

## Step 4: Migrate Data (Optional)

If you have data in SQLite that you want to keep:

1. **Export data from SQLite:**
   ```bash
   sqlite3 brightsteps.db .dump > backup.sql
   ```

2. **Import to PostgreSQL:**
   ```bash
   psql brightsteps < backup.sql
   ```

**Note:** You may need to adjust the SQL syntax for PostgreSQL compatibility.

## Step 5: Restart Backend

```bash
# Stop the current backend (Ctrl+C)
# Then restart:
cd backend
source venv/bin/activate
python app.py
```

## Step 6: Verify Connection

Check that the backend connects successfully:
- Backend should start without errors
- Check http://localhost:5000 - should show API status

## Troubleshooting

**If connection fails:**
- Verify PostgreSQL is running: `pg_isready`
- Check username in DATABASE_URL matches your PostgreSQL user
- Verify database exists: `psql -l | grep brightsteps`

**If authentication fails:**
- Try: `postgresql://postgres@localhost:5432/brightsteps`
- Or check your PostgreSQL user: `psql postgres -c "\du"`

**To keep SQLite as backup:**
- Don't delete `brightsteps.db` file
- Just change the DATABASE_URL in `.env`


