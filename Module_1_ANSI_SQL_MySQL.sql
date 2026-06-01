-- ============================================================
--  Module 1 – ANSI SQL Using MySQL
--  Includes: Schema Creation, Sample Data, 25 Exercise Queries
-- ============================================================

-- ─────────────────────────────────────────────────────────────
--  SECTION 1 – DATABASE & TABLE SETUP
-- ─────────────────────────────────────────────────────────────

CREATE DATABASE IF NOT EXISTS module1_sql;
USE module1_sql;

-- 1. Users
CREATE TABLE IF NOT EXISTS Users (
    user_id           INT          PRIMARY KEY AUTO_INCREMENT,
    full_name         VARCHAR(100) NOT NULL,
    email             VARCHAR(100) UNIQUE NOT NULL,
    city              VARCHAR(100) NOT NULL,
    registration_date DATE         NOT NULL
);

-- 2. Events
CREATE TABLE IF NOT EXISTS Events (
    event_id     INT          PRIMARY KEY AUTO_INCREMENT,
    title        VARCHAR(200) NOT NULL,
    description  TEXT,
    city         VARCHAR(100) NOT NULL,
    start_date   DATETIME     NOT NULL,
    end_date     DATETIME     NOT NULL,
    status       ENUM('upcoming','completed','cancelled'),
    organizer_id INT,
    FOREIGN KEY (organizer_id) REFERENCES Users(user_id)
);

-- 3. Sessions
CREATE TABLE IF NOT EXISTS Sessions (
    session_id   INT          PRIMARY KEY AUTO_INCREMENT,
    event_id     INT,
    title        VARCHAR(200) NOT NULL,
    speaker_name VARCHAR(100) NOT NULL,
    start_time   DATETIME     NOT NULL,
    end_time     DATETIME     NOT NULL,
    FOREIGN KEY (event_id) REFERENCES Events(event_id)
);

-- 4. Registrations
CREATE TABLE IF NOT EXISTS Registrations (
    registration_id   INT  PRIMARY KEY AUTO_INCREMENT,
    user_id           INT,
    event_id          INT,
    registration_date DATE NOT NULL,
    FOREIGN KEY (user_id)  REFERENCES Users(user_id),
    FOREIGN KEY (event_id) REFERENCES Events(event_id)
);

-- 5. Feedback
CREATE TABLE IF NOT EXISTS Feedback (
    feedback_id   INT  PRIMARY KEY AUTO_INCREMENT,
    user_id       INT,
    event_id      INT,
    rating        INT  CHECK (rating BETWEEN 1 AND 5),
    comments      TEXT,
    feedback_date DATE NOT NULL,
    FOREIGN KEY (user_id)  REFERENCES Users(user_id),
    FOREIGN KEY (event_id) REFERENCES Events(event_id)
);

-- 6. Resources
CREATE TABLE IF NOT EXISTS Resources (
    resource_id   INT          PRIMARY KEY AUTO_INCREMENT,
    event_id      INT,
    resource_type ENUM('pdf','image','link'),
    resource_url  VARCHAR(255) NOT NULL,
    uploaded_at   DATETIME     NOT NULL,
    FOREIGN KEY (event_id) REFERENCES Events(event_id)
);


-- ─────────────────────────────────────────────────────────────
--  SECTION 2 – SAMPLE DATA
-- ─────────────────────────────────────────────────────────────

-- Users
INSERT INTO Users (user_id, full_name, email, city, registration_date) VALUES
(1, 'Alice Johnson', 'alice@example.com',   'New York',    '2024-12-01'),
(2, 'Bob Smith',     'bob@example.com',     'Los Angeles', '2024-12-05'),
(3, 'Charlie Lee',   'charlie@example.com', 'Chicago',     '2024-12-10'),
(4, 'Diana King',    'diana@example.com',   'New York',    '2025-01-15'),
(5, 'Ethan Hunt',    'ethan@example.com',   'Los Angeles', '2025-02-01');

-- Events
INSERT INTO Events (event_id, title, description, city, start_date, end_date, status, organizer_id) VALUES
(1, 'Tech Innovators Meetup',       'A meetup for tech enthusiasts.',          'New York',    '2025-06-10 10:00:00', '2025-06-10 16:00:00', 'upcoming',  1),
(2, 'AI & ML Conference',           'Conference on AI and ML advancements.',   'Chicago',     '2025-05-15 09:00:00', '2025-05-15 17:00:00', 'completed', 3),
(3, 'Frontend Development Bootcamp','Hands-on training on frontend tech.',     'Los Angeles', '2025-07-01 10:00:00', '2025-07-03 16:00:00', 'upcoming',  2);

-- Sessions
INSERT INTO Sessions (session_id, event_id, title, speaker_name, start_time, end_time) VALUES
(1, 1, 'Opening Keynote',    'Dr. Tech',      '2025-06-10 10:00:00', '2025-06-10 11:00:00'),
(2, 1, 'Future of Web Dev',  'Alice Johnson', '2025-06-10 11:15:00', '2025-06-10 12:30:00'),
(3, 2, 'AI in Healthcare',   'Charlie Lee',   '2025-05-15 09:30:00', '2025-05-15 11:00:00'),
(4, 3, 'Intro to HTML5',     'Bob Smith',     '2025-07-01 10:00:00', '2025-07-01 12:00:00');

-- Registrations
INSERT INTO Registrations (registration_id, user_id, event_id, registration_date) VALUES
(1, 1, 1, '2025-05-01'),
(2, 2, 1, '2025-05-02'),
(3, 3, 2, '2025-04-30'),
(4, 4, 2, '2025-04-28'),
(5, 5, 3, '2025-06-15');

-- Feedback
INSERT INTO Feedback (feedback_id, user_id, event_id, rating, comments, feedback_date) VALUES
(1, 3, 2, 4, 'Great insights!',    '2025-05-16'),
(2, 4, 2, 5, 'Very informative.',  '2025-05-16'),
(3, 2, 1, 3, 'Could be better.',   '2025-06-11');

-- Resources
INSERT INTO Resources (resource_id, event_id, resource_type, resource_url, uploaded_at) VALUES
(1, 1, 'pdf',   'https://portal.com/resources/tech_meetup_agenda.pdf', '2025-05-01 10:00:00'),
(2, 2, 'image', 'https://portal.com/resources/ai_poster.jpg',          '2025-04-20 09:00:00'),
(3, 3, 'link',  'https://portal.com/resources/html5_docs',             '2025-06-25 15:00:00');


-- ─────────────────────────────────────────────────────────────
--  SECTION 3 – EXERCISE QUERIES (1 – 25)
-- ─────────────────────────────────────────────────────────────

-- ─────────────────────────────────────────────────
-- Q1. User Upcoming Events
-- Show all upcoming events a user is registered for
-- in their city, sorted by start date.
-- ─────────────────────────────────────────────────
SELECT
    u.user_id,
    u.full_name,
    e.event_id,
    e.title        AS event_title,
    e.city,
    e.start_date
FROM Users u
JOIN Registrations r ON u.user_id  = r.user_id
JOIN Events e        ON r.event_id = e.event_id
WHERE e.status = 'upcoming'
  AND e.city   = u.city
ORDER BY e.start_date;


-- ─────────────────────────────────────────────────
-- Q2. Top Rated Events
-- Events with the highest average rating having at
-- least 10 feedback submissions.
-- ─────────────────────────────────────────────────
SELECT
    e.event_id,
    e.title,
    ROUND(AVG(f.rating), 2) AS avg_rating,
    COUNT(f.feedback_id)    AS total_feedback
FROM Events e
JOIN Feedback f ON e.event_id = f.event_id
GROUP BY e.event_id, e.title
HAVING COUNT(f.feedback_id) >= 10
ORDER BY avg_rating DESC;


-- ─────────────────────────────────────────────────
-- Q3. Inactive Users
-- Users who have not registered for any event in
-- the last 90 days.
-- ─────────────────────────────────────────────────
SELECT
    u.user_id,
    u.full_name,
    u.email,
    MAX(r.registration_date) AS last_registration_date
FROM Users u
LEFT JOIN Registrations r ON u.user_id = r.user_id
GROUP BY u.user_id, u.full_name, u.email
HAVING MAX(r.registration_date) < CURDATE() - INTERVAL 90 DAY
    OR MAX(r.registration_date) IS NULL;


-- ─────────────────────────────────────────────────
-- Q4. Peak Session Hours
-- Number of sessions scheduled between 10 AM and
-- 12 PM for each event.
-- ─────────────────────────────────────────────────
SELECT
    e.event_id,
    e.title,
    COUNT(s.session_id) AS sessions_10am_to_12pm
FROM Events e
JOIN Sessions s ON e.event_id = s.event_id
WHERE TIME(s.start_time) >= '10:00:00'
  AND TIME(s.start_time) <  '12:00:00'
GROUP BY e.event_id, e.title
ORDER BY sessions_10am_to_12pm DESC;


-- ─────────────────────────────────────────────────
-- Q5. Most Active Cities
-- Top 5 cities with the highest number of distinct
-- user registrations.
-- ─────────────────────────────────────────────────
SELECT
    u.city,
    COUNT(DISTINCT r.user_id) AS distinct_registrations
FROM Users u
JOIN Registrations r ON u.user_id = r.user_id
GROUP BY u.city
ORDER BY distinct_registrations DESC
LIMIT 5;


-- ─────────────────────────────────────────────────
-- Q6. Event Resource Summary
-- Number of PDFs, images, and links per event.
-- ─────────────────────────────────────────────────
SELECT
    e.event_id,
    e.title,
    COUNT(CASE WHEN r.resource_type = 'pdf'   THEN 1 END) AS pdf_count,
    COUNT(CASE WHEN r.resource_type = 'image' THEN 1 END) AS image_count,
    COUNT(CASE WHEN r.resource_type = 'link'  THEN 1 END) AS link_count,
    COUNT(r.resource_id)                                   AS total_resources
FROM Events e
LEFT JOIN Resources r ON e.event_id = r.event_id
GROUP BY e.event_id, e.title
ORDER BY e.event_id;


-- ─────────────────────────────────────────────────
-- Q7. Low Feedback Alerts
-- Users who gave a rating < 3, with comments and
-- the associated event name.
-- ─────────────────────────────────────────────────
SELECT
    u.user_id,
    u.full_name,
    e.title  AS event_title,
    f.rating,
    f.comments,
    f.feedback_date
FROM Feedback f
JOIN Users  u ON f.user_id  = u.user_id
JOIN Events e ON f.event_id = e.event_id
WHERE f.rating < 3
ORDER BY f.feedback_date DESC;


-- ─────────────────────────────────────────────────
-- Q8. Sessions per Upcoming Event
-- All upcoming events with their session count.
-- ─────────────────────────────────────────────────
SELECT
    e.event_id,
    e.title,
    e.start_date,
    COUNT(s.session_id) AS session_count
FROM Events e
LEFT JOIN Sessions s ON e.event_id = s.event_id
WHERE e.status = 'upcoming'
GROUP BY e.event_id, e.title, e.start_date
ORDER BY e.start_date;


-- ─────────────────────────────────────────────────
-- Q9. Organizer Event Summary
-- Per organizer: events created and their statuses.
-- ─────────────────────────────────────────────────
SELECT
    u.user_id                                                        AS organizer_id,
    u.full_name                                                      AS organizer_name,
    COUNT(e.event_id)                                                AS total_events,
    COUNT(CASE WHEN e.status = 'upcoming'   THEN 1 END)             AS upcoming_count,
    COUNT(CASE WHEN e.status = 'completed'  THEN 1 END)             AS completed_count,
    COUNT(CASE WHEN e.status = 'cancelled'  THEN 1 END)             AS cancelled_count
FROM Users u
JOIN Events e ON u.user_id = e.organizer_id
GROUP BY u.user_id, u.full_name
ORDER BY total_events DESC;


-- ─────────────────────────────────────────────────
-- Q10. Feedback Gap
-- Events that had registrations but received no
-- feedback at all.
-- ─────────────────────────────────────────────────
SELECT
    e.event_id,
    e.title,
    COUNT(DISTINCT r.registration_id) AS total_registrations
FROM Events e
JOIN Registrations r ON e.event_id = r.event_id
LEFT JOIN Feedback  f ON e.event_id = f.event_id
WHERE f.feedback_id IS NULL
GROUP BY e.event_id, e.title;


-- ─────────────────────────────────────────────────
-- Q11. Daily New User Count
-- Number of users who registered each day in the
-- last 7 days.
-- ─────────────────────────────────────────────────
SELECT
    registration_date,
    COUNT(user_id) AS new_users
FROM Users
WHERE registration_date >= CURDATE() - INTERVAL 7 DAY
GROUP BY registration_date
ORDER BY registration_date DESC;


-- ─────────────────────────────────────────────────
-- Q12. Event with Maximum Sessions
-- Event(s) that have the highest number of sessions.
-- ─────────────────────────────────────────────────
SELECT
    e.event_id,
    e.title,
    COUNT(s.session_id) AS session_count
FROM Events e
JOIN Sessions s ON e.event_id = s.event_id
GROUP BY e.event_id, e.title
HAVING COUNT(s.session_id) = (
    SELECT MAX(cnt)
    FROM (
        SELECT COUNT(session_id) AS cnt
        FROM Sessions
        GROUP BY event_id
    ) sub
);


-- ─────────────────────────────────────────────────
-- Q13. Average Rating per City
-- Average feedback rating of events per city.
-- ─────────────────────────────────────────────────
SELECT
    e.city,
    ROUND(AVG(f.rating), 2) AS avg_rating,
    COUNT(f.feedback_id)    AS total_feedback
FROM Events e
JOIN Feedback f ON e.event_id = f.event_id
GROUP BY e.city
ORDER BY avg_rating DESC;


-- ─────────────────────────────────────────────────
-- Q14. Most Registered Events
-- Top 3 events by total user registrations.
-- ─────────────────────────────────────────────────
SELECT
    e.event_id,
    e.title,
    COUNT(r.registration_id) AS total_registrations
FROM Events e
JOIN Registrations r ON e.event_id = r.event_id
GROUP BY e.event_id, e.title
ORDER BY total_registrations DESC
LIMIT 3;


-- ─────────────────────────────────────────────────
-- Q15. Event Session Time Conflict
-- Sessions within the same event whose time ranges
-- overlap with another session.
-- ─────────────────────────────────────────────────
SELECT
    s1.event_id,
    s1.session_id   AS session_a_id,
    s1.title        AS session_a_title,
    s1.start_time   AS session_a_start,
    s1.end_time     AS session_a_end,
    s2.session_id   AS session_b_id,
    s2.title        AS session_b_title,
    s2.start_time   AS session_b_start,
    s2.end_time     AS session_b_end
FROM Sessions s1
JOIN Sessions s2
  ON  s1.event_id   = s2.event_id
  AND s1.session_id < s2.session_id          -- avoid duplicates / self-join
  AND s1.start_time < s2.end_time            -- overlap condition
  AND s1.end_time   > s2.start_time;


-- ─────────────────────────────────────────────────
-- Q16. Unregistered Active Users
-- Users who joined in the last 30 days but haven't
-- registered for any event.
-- ─────────────────────────────────────────────────
SELECT
    u.user_id,
    u.full_name,
    u.email,
    u.registration_date
FROM Users u
LEFT JOIN Registrations r ON u.user_id = r.user_id
WHERE u.registration_date >= CURDATE() - INTERVAL 30 DAY
  AND r.registration_id IS NULL;


-- ─────────────────────────────────────────────────
-- Q17. Multi-Session Speakers
-- Speakers handling more than one session across
-- all events.
-- ─────────────────────────────────────────────────
SELECT
    speaker_name,
    COUNT(session_id) AS session_count
FROM Sessions
GROUP BY speaker_name
HAVING COUNT(session_id) > 1
ORDER BY session_count DESC;


-- ─────────────────────────────────────────────────
-- Q18. Resource Availability Check
-- Events that have no resources uploaded.
-- ─────────────────────────────────────────────────
SELECT
    e.event_id,
    e.title,
    e.status
FROM Events e
LEFT JOIN Resources r ON e.event_id = r.event_id
WHERE r.resource_id IS NULL;


-- ─────────────────────────────────────────────────
-- Q19. Completed Events with Feedback Summary
-- Total registrations and average rating for each
-- completed event.
-- ─────────────────────────────────────────────────
SELECT
    e.event_id,
    e.title,
    COUNT(DISTINCT r.registration_id)   AS total_registrations,
    ROUND(AVG(f.rating), 2)             AS avg_feedback_rating,
    COUNT(f.feedback_id)                AS total_feedback
FROM Events e
LEFT JOIN Registrations r ON e.event_id = r.event_id
LEFT JOIN Feedback       f ON e.event_id = f.event_id
WHERE e.status = 'completed'
GROUP BY e.event_id, e.title;


-- ─────────────────────────────────────────────────
-- Q20. User Engagement Index
-- For each user: events attended and feedbacks
-- submitted.
-- ─────────────────────────────────────────────────
SELECT
    u.user_id,
    u.full_name,
    COUNT(DISTINCT r.event_id)    AS events_registered,
    COUNT(DISTINCT f.feedback_id) AS feedbacks_submitted
FROM Users u
LEFT JOIN Registrations r ON u.user_id = r.user_id
LEFT JOIN Feedback       f ON u.user_id = f.user_id
GROUP BY u.user_id, u.full_name
ORDER BY events_registered DESC, feedbacks_submitted DESC;


-- ─────────────────────────────────────────────────
-- Q21. Top Feedback Providers
-- Top 5 users by number of feedback entries.
-- ─────────────────────────────────────────────────
SELECT
    u.user_id,
    u.full_name,
    COUNT(f.feedback_id) AS feedback_count
FROM Users u
JOIN Feedback f ON u.user_id = f.user_id
GROUP BY u.user_id, u.full_name
ORDER BY feedback_count DESC
LIMIT 5;


-- ─────────────────────────────────────────────────
-- Q22. Duplicate Registrations Check
-- Users registered more than once for the same event.
-- ─────────────────────────────────────────────────
SELECT
    user_id,
    event_id,
    COUNT(registration_id) AS registration_count
FROM Registrations
GROUP BY user_id, event_id
HAVING COUNT(registration_id) > 1;


-- ─────────────────────────────────────────────────
-- Q23. Registration Trends
-- Month-wise registration count over the past 12
-- months.
-- ─────────────────────────────────────────────────
SELECT
    DATE_FORMAT(registration_date, '%Y-%m') AS month,
    COUNT(registration_id)                  AS total_registrations
FROM Registrations
WHERE registration_date >= CURDATE() - INTERVAL 12 MONTH
GROUP BY DATE_FORMAT(registration_date, '%Y-%m')
ORDER BY month DESC;


-- ─────────────────────────────────────────────────
-- Q24. Average Session Duration per Event
-- Average session length (in minutes) per event.
-- ─────────────────────────────────────────────────
SELECT
    e.event_id,
    e.title,
    ROUND(AVG(TIMESTAMPDIFF(MINUTE, s.start_time, s.end_time)), 2) AS avg_duration_minutes
FROM Events e
JOIN Sessions s ON e.event_id = s.event_id
GROUP BY e.event_id, e.title
ORDER BY avg_duration_minutes DESC;


-- ─────────────────────────────────────────────────
-- Q25. Events Without Sessions
-- All events that have no sessions scheduled.
-- ─────────────────────────────────────────────────
SELECT
    e.event_id,
    e.title,
    e.status,
    e.start_date
FROM Events e
LEFT JOIN Sessions s ON e.event_id = s.event_id
WHERE s.session_id IS NULL;

-- ============================================================
--  END OF MODULE 1 – ANSI SQL USING MySQL
-- ============================================================
