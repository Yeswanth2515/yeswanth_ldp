USE sakila;

SELECT *
FROM actor
LIMIT 5;

select count(*) from film where rating='PG-13';

USE sakila;

SELECT
    f.title,
    f.rating,
    c.name AS category
FROM film f
JOIN film_category fc
    ON f.film_id = fc.film_id
JOIN category c
    ON fc.category_id = c.category_id
WHERE f.rating = 'PG-13'
  AND c.name = 'Comedy';


SELECT
    f.title,
    COUNT(r.rental_id) AS rental_count
FROM category c
JOIN film_category fc
    ON c.category_id = fc.category_id
JOIN film f
    ON fc.film_id = f.film_id
JOIN inventory i
    ON f.film_id = i.film_id
JOIN rental r
    ON i.inventory_id = r.inventory_id
WHERE c.name = 'Horror'
GROUP BY f.film_id, f.title
ORDER BY rental_count DESC
LIMIT 3;


SELECT DISTINCT
    c.customer_id,
    c.first_name,
    c.last_name
FROM customer c
JOIN address a
    ON c.address_id = a.address_id
JOIN city ci
    ON a.city_id = ci.city_id
JOIN country co
    ON ci.country_id = co.country_id
JOIN rental r
    ON c.customer_id = r.customer_id
JOIN inventory i
    ON r.inventory_id = i.inventory_id
JOIN film f
    ON i.film_id = f.film_id
JOIN film_category fc
    ON f.film_id = fc.film_id
JOIN category cat
    ON fc.category_id = cat.category_id
WHERE co.country = 'India'
  AND cat.name = 'Sports';

SELECT DISTINCT
    c.customer_id,
    c.first_name,
    c.last_name
FROM customer c
JOIN address a
    ON c.address_id = a.address_id
JOIN city ci
    ON a.city_id = ci.city_id
JOIN country co
    ON ci.country_id = co.country_id
JOIN rental r
    ON c.customer_id = r.customer_id
JOIN inventory i
    ON r.inventory_id = i.inventory_id
JOIN film f
    ON i.film_id = f.film_id
JOIN film_actor fa
    ON f.film_id = fa.film_id
JOIN actor act
    ON fa.actor_id = act.actor_id
WHERE co.country = 'Canada'
  AND act.first_name = 'NICK'
  AND act.last_name = 'WAHLBERG';


SELECT COUNT(*) AS number_of_movies
FROM actor a
JOIN film_actor fa
    ON a.actor_id = fa.actor_id
WHERE a.first_name = 'SEAN'
  AND a.last_name = 'WILLIAMS';


SELECT COUNT(*) AS documentary_count
FROM film f
JOIN film_category fc
    ON f.film_id = fc.film_id
JOIN category c
    ON fc.category_id = c.category_id
WHERE c.name = 'Documentary'
  AND 'Deleted Scenes' IN (f.special_features);

SELECT COUNT(DISTINCT f.film_id) AS sci_fi_movie_count
FROM staff s
JOIN store st
    ON s.staff_id = st.manager_staff_id
JOIN inventory i
    ON st.store_id = i.store_id
JOIN rental r
    ON i.inventory_id = r.inventory_id
JOIN film f
    ON i.film_id = f.film_id
JOIN film_category fc
    ON f.film_id = fc.film_id
JOIN category c
    ON fc.category_id = c.category_id
WHERE s.first_name = 'Jon'
  AND s.last_name = 'Stephens'
  AND c.name = 'Sci-Fi';

SELECT SUM(p.amount) AS total_sales
FROM payment p
JOIN rental r
    ON p.rental_id = r.rental_id
JOIN inventory i
    ON r.inventory_id = i.inventory_id
JOIN film f
    ON i.film_id = f.film_id
JOIN film_category fc
    ON f.film_id = fc.film_id
JOIN category c
    ON fc.category_id = c.category_id
WHERE c.name = 'Animation';

SELECT
    c.name AS category,
    COUNT(r.rental_id) AS rental_count
FROM customer cu
JOIN rental r
    ON cu.customer_id = r.customer_id
JOIN inventory i
    ON r.inventory_id = i.inventory_id
JOIN film f
    ON i.film_id = f.film_id
JOIN film_category fc
    ON f.film_id = fc.film_id
JOIN category c
    ON fc.category_id = c.category_id
WHERE cu.first_name = 'PATRICIA'
  AND cu.last_name = 'JOHNSON'
GROUP BY c.category_id, c.name
ORDER BY rental_count DESC
LIMIT 3;

SELECT COUNT(DISTINCT f.film_id) AS r_rated_movies
FROM customer c
JOIN rental r
    ON c.customer_id = r.customer_id
JOIN inventory i
    ON r.inventory_id = i.inventory_id
JOIN film f
    ON i.film_id = f.film_id
WHERE c.first_name = 'SUSAN'
  AND c.last_name = 'WILSON'
  AND f.rating = 'R';
