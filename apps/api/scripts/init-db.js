const fs = require('node:fs');
const path = require('node:path');
const { Client } = require('pg');

async function initializeDatabase() {
  const client = new Client({ connectionString: process.env.DATABASE_URL });
  await client.connect();

  try {
    const schema = fs.readFileSync(path.join(__dirname, '../db/init.sql'), 'utf8');
    await client.query(schema);

    const result = await client.query('SELECT COUNT(*) FROM properties');
    if (Number(result.rows[0].count) === 0) {
      const seed = fs.readFileSync(path.join(__dirname, '../db/02-seed.sql'), 'utf8');
      await client.query(seed);
    }
  } finally {
    await client.end();
  }
}

initializeDatabase().catch((error) => {
  console.error('Database initialization failed:', error);
  process.exitCode = 1;
});
