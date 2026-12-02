-- 1. Har role ki kitni jobs?
SELECT role, COUNT(*) AS total
FROM analyst_jobs
GROUP BY role
ORDER BY total DESC;

-- 2. Top 10 companies
SELECT companyName, COUNT(*) AS total
FROM analyst_jobs
GROUP BY companyName
ORDER BY total DESC, companyName
LIMIT 10;


-- 3. Data Analyst ke top 10 location values
SELECT location, COUNT(*) AS total
FROM analyst_jobs
WHERE role = 'Data Analyst'
GROUP BY location
ORDER BY total DESC, location
LIMIT 10;