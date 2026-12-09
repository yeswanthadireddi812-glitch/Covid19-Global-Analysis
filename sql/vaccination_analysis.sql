USE covid19_analysis;

-- COVID-19 Vaccination Analysis by Continent

WITH country_vaccination AS (
    SELECT
        country,
        code,
        continent,
        MAX(total_vaccinations) AS total_vaccinations,
        MAX(people_vaccinated) AS people_vaccinated,
        MAX(people_fully_vaccinated) AS fully_vaccinated
    FROM covid_statistics
    WHERE code IS NOT NULL
      AND TRIM(code) <> ''
      AND code NOT LIKE 'OWID_%'
    GROUP BY country, code, continent
)
SELECT
    continent,
    SUM(total_vaccinations) AS total_vaccinations,
    SUM(people_vaccinated) AS people_vaccinated,
    SUM(fully_vaccinated) AS fully_vaccinated
FROM country_vaccination
GROUP BY continent
ORDER BY fully_vaccinated DESC;