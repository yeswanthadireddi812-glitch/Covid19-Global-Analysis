
USE covid19_analysis;

-- 1. Total records
SELECT COUNT(*) AS total_records
FROM covid_statistics;


-- 2. Latest global COVID-19 statistics
WITH latest_data AS (
    SELECT *,
           ROW_NUMBER() OVER (
               PARTITION BY code
               ORDER BY date DESC
           ) AS rn
    FROM covid_statistics
    WHERE code IS NOT NULL
      AND TRIM(code) <> ''
      AND code NOT LIKE 'OWID_%'
)
SELECT
    COUNT(*) AS total_countries,
    SUM(total_cases) AS total_cases,
    SUM(total_deaths) AS total_deaths,
    ROUND(
        SUM(total_deaths) / NULLIF(SUM(total_cases), 0) * 100,
        2
    ) AS case_fatality_rate
FROM latest_data
WHERE rn = 1;


-- 3. COVID-19 cases and deaths by continent
WITH latest_data AS (
    SELECT *,
           ROW_NUMBER() OVER (
               PARTITION BY code
               ORDER BY date DESC
           ) AS rn
    FROM covid_statistics
    WHERE code IS NOT NULL
      AND TRIM(code) <> ''
      AND code NOT LIKE 'OWID_%'
)
SELECT
    continent,
    SUM(total_cases) AS total_cases,
    SUM(total_deaths) AS total_deaths,
    ROUND(
        SUM(total_deaths) / NULLIF(SUM(total_cases), 0) * 100,
        2
    ) AS death_rate_percentage
FROM latest_data
WHERE rn = 1
GROUP BY continent
ORDER BY total_cases DESC;


-- 4. Top 10 countries by total cases
WITH latest_data AS (
    SELECT *,
           ROW_NUMBER() OVER (
               PARTITION BY code
               ORDER BY date DESC
           ) AS rn
    FROM covid_statistics
    WHERE code IS NOT NULL
      AND TRIM(code) <> ''
      AND code NOT LIKE 'OWID_%'
)
SELECT country, continent, total_cases
FROM latest_data
WHERE rn = 1
ORDER BY total_cases DESC
LIMIT 10;


-- 5. Top 10 countries by total deaths
WITH latest_data AS (
    SELECT *,
           ROW_NUMBER() OVER (
               PARTITION BY code
               ORDER BY date DESC
           ) AS rn
    FROM covid_statistics
    WHERE code IS NOT NULL
      AND TRIM(code) <> ''
      AND code NOT LIKE 'OWID_%'
)
SELECT country, continent, total_deaths
FROM latest_data
WHERE rn = 1
ORDER BY total_deaths DESC
LIMIT 10;


-- 6. Country-wise case fatality rate
WITH latest_data AS (
    SELECT *,
           ROW_NUMBER() OVER (
               PARTITION BY code
               ORDER BY date DESC
           ) AS rn
    FROM covid_statistics
    WHERE code IS NOT NULL
      AND TRIM(code) <> ''
      AND code NOT LIKE 'OWID_%'
)
SELECT
    country,
    total_cases,
    total_deaths,
    ROUND(
        total_deaths / NULLIF(total_cases, 0) * 100,
        2
    ) AS case_fatality_rate
FROM latest_data
WHERE rn = 1
ORDER BY case_fatality_rate DESC
LIMIT 10;


-- 7. Vaccination statistics by continent
WITH latest_data AS (
    SELECT *,
           ROW_NUMBER() OVER (
               PARTITION BY code
               ORDER BY date DESC
           ) AS rn
    FROM covid_statistics
    WHERE code IS NOT NULL
      AND TRIM(code) <> ''
      AND code NOT LIKE 'OWID_%'
)
SELECT
    continent,
    SUM(total_vaccinations) AS total_vaccinations,
    SUM(people_vaccinated) AS people_vaccinated,
    SUM(people_fully_vaccinated) AS fully_vaccinated
FROM latest_data
WHERE rn = 1
GROUP BY continent
ORDER BY fully_vaccinated DESC;


-- 8. Monthly new cases and deaths
SELECT
    year,
    month,
    SUM(new_cases) AS monthly_cases,
    SUM(new_deaths) AS monthly_deaths
FROM covid_statistics
GROUP BY year, month
ORDER BY year, month;
