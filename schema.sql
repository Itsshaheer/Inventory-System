CREATE TABLE IF NOT EXISTS items (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  name TEXT NOT NULL,
  category TEXT NOT NULL,
  qty INTEGER NOT NULL,
  min_qty INTEGER NOT NULL,
  expires_on TEXT NOT NULL -- YYYY-MM-DD
);

INSERT INTO items (name, category, qty, min_qty, expires_on) VALUES
  ('Canned Beans', 'Dry Goods', 8, 15, '2027-06-01'),
  ('Whole Milk',   'Dairy',     3, 10, '2026-12-19'),
  ('Rice (5lb)',   'Dry Goods', 22, 10, '2028-01-15'),
  ('Baby Formula', 'Essentials', 2, 6, '2027-02-10');
