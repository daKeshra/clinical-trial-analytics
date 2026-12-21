-- Keep studies with missing locations in the global denominator.
CREATE TABLE studies(nct TEXT PRIMARY KEY, year INTEGER, kind TEXT, phase TEXT, sponsor TEXT);
CREATE TABLE locations(nct TEXT REFERENCES studies(nct), country TEXT, region TEXT);
CREATE VIEW study_country AS SELECT DISTINCT nct,country,region FROM locations;
CREATE VIEW footprint AS
SELECT s.*, COUNT(c.country) AS countries,
       COUNT(CASE WHEN region='Africa' THEN 1 END) AS africa_n
FROM studies s LEFT JOIN study_country c USING(nct) GROUP BY s.nct;
CREATE VIEW country_counts AS
SELECT country, COUNT(DISTINCT nct) AS studies FROM study_country
WHERE region='Africa' GROUP BY country ORDER BY studies DESC,country;
CREATE VIEW annual AS
SELECT year, COUNT(*) AS global_n, SUM(africa_n>0) AS african,
 SUM(africa_n) AS pairs, SUM(countries=0) AS unknown
FROM footprint GROUP BY year ORDER BY year;
CREATE VIEW region_counts AS
SELECT region,COUNT(DISTINCT nct) AS studies FROM study_country GROUP BY region ORDER BY studies DESC;
CREATE VIEW summary AS
SELECT COUNT(*) AS global_n, SUM(countries=0) AS unknown, SUM(africa_n>0) AS african,
 SUM(africa_n) AS pairs, SUM(africa_n>1) AS multi,
 SUM(MAX(africa_n-1,0)) AS extra, SUM(africa_n>0 AND countries>africa_n) AS cross_region
FROM footprint;

