# JobBoard Portal -- Django Internship Project

## Project Overview

JobBoard Portal is a full‑stack web application developed using **Django
(Python)** that connects **job seekers and employers** on a single
platform.

The system allows employers to post job opportunities and manage
applications, while job seekers can search, save, and apply for jobs.

This project demonstrates the implementation of a **role‑based job
portal system with analytics, application tracking, and email
notifications**.

------------------------------------------------------------------------

## Key Features

### Authentication System

-   User Registration
-   Secure Login / Logout
-   Role‑based access (Employer / Job Seeker)

### Job Seeker Features

-   Browse available jobs
-   View job details
-   Apply for jobs
-   Save / Unsave jobs
-   Upload resume
-   Update personal profile
-   Track applied jobs

### Employer Features

-   Create job postings
-   Edit or delete jobs
-   View job applications
-   Dashboard with statistics
-   Application analytics chart

### System Features

-   Job filtering
-   Pagination
-   Email notification on application
-   Role‑based dashboards
-   Secure form handling

------------------------------------------------------------------------

## Tech Stack

### Backend

-   Python
-   Django

### Frontend

-   HTML
-   CSS
-   Bootstrap

### Database

-   SQLite (Development)

### Additional Tools

-   Django ORM
-   Chart.js (Analytics Visualization)

------------------------------------------------------------------------

## Project Structure

JobBoard_Project/ │ ├── accounts/ ├── jobs/ ├── templates/ ├── static/
├── media/ ├── JobBoard/ ├── db.sqlite3 ├── manage.py └──
requirements.txt

------------------------------------------------------------------------

## Installation Guide

### 1. Clone the Repository

git clone `<repository_url>`{=html} cd JobBoard_Project

### 2. Create Virtual Environment

python -m venv .venv

Activate Environment (Windows)

.venv`\Scripts`{=tex}`\activate`{=tex}

### 3. Install Dependencies

pip install -r requirements.txt

### 4. Run Migrations

python manage.py migrate

### 5. Create Superuser (Optional)

python manage.py createsuperuser

### 6. Run Development Server

python manage.py runserver

Open in browser:

http://127.0.0.1:8000

------------------------------------------------------------------------

## User Roles

### Job Seeker

Job seekers can: - Register and login - Browse job listings - Apply for
jobs - Save jobs - Upload resume - Manage personal profile

### Employer

Employers can: - Post new jobs - Edit job listings - Delete job
listings - View applicants - Access dashboard statistics - Monitor job
analytics

------------------------------------------------------------------------

## Database Models

### Profile

Stores additional user information including profile image, resume, and
user role.

### Job

Stores job postings created by employers including title, company,
location, salary, description, and status.

### Category

Used to organize job postings by type.

### JobApplication

Stores job applications submitted by job seekers.

### SavedJob

Allows job seekers to bookmark jobs for later viewing.

------------------------------------------------------------------------

## Email Notification System

When a job seeker applies for a job: - The employer receives an **email
notification** - The email contains the applicant name and job title

This ensures employers are immediately informed about new applicants.

------------------------------------------------------------------------

## Screenshots

Project screenshots are available in:

03_Screenshots/

Examples include: - Home page - Job listing page - Login &
registration - Employer dashboard - Job creation page - Job application
confirmation - Analytics chart

------------------------------------------------------------------------

## Future Enhancements

Potential improvements include:

-   Resume parsing using AI
-   Job recommendation system
-   Email job alerts
-   REST API integration
-   Cloud deployment (AWS / Render / Heroku)
-   Advanced admin analytics

------------------------------------------------------------------------

## Conclusion

The JobBoard Portal demonstrates a **complete job portal system using
Django** with role‑based access, job management, application tracking,
analytics, and email notifications.

This project reflects practical full‑stack development skills suitable
for internship‑level software engineering projects.

------------------------------------------------------------------------

## Author

**Name:** Anmol\
**Technology:** Python, Django, Web Development\
**Project Type:** Internship Project
