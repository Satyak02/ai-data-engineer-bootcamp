-- sanity check
SELECT version();

-- create a dedicated DB for this bootcamp
CREATE DATABASE training_db;

-- connect to training_db in DBeaver (right‑click DB > Connect)

CREATE TABLE public.people (
  name  TEXT,
  age   INT,
  city  TEXT
);

SELECT * FROM public.people;

SELECT COUNT(*) AS row_count FROM public.people;

SELECT city, AVG(age)::numeric(10,2) AS avg_age FROM public.people GROUP BY city;

