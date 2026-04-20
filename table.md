# Freelance Marketplace Project - Database Table Structure (SQL)

This document outlines the SQL table structures used in the Freelance Marketplace project. The system is designed to handle user roles, job bidding, secure payments, and messaging.

## 1. Custom Users Table (Logins)
Stores core authentication and profile information for all users (Admin, Client, Freelancer).

| Column Name | Data Type | Description |
| :--- | :--- | :--- |
| id | INTEGER (PK) | Unique ID for the user |
| username | VARCHAR (Unique) | User's unique login handle |
| email | VARCHAR (Unique) | User's email address |
| password | VARCHAR | Hashed password |
| role | VARCHAR | 'Client' or 'Freelancer' |
| is_staff | BOOLEAN | Admin privileges |
| date_joined | DATETIME | Account creation timestamp |

---

## 2. Clients Table
Stores detailed information specific to users with the 'Client' role.

| Column Name | Data Type | Description |
| :--- | :--- | :--- |
| id | INTEGER (PK) | Unique ID for the client profile |
| user_id | INTEGER (FK → User.id) | Reference to the main user account |
| company_name | VARCHAR | Optional business name |
| phone | VARCHAR | Contact number |
| address | TEXT | Physical location |

---

## 3. Freelancers Table
Stores detailed profiles for service providers, including their professional details.

| Column Name | Data Type | Description |
| :--- | :--- | :--- |
| id | INTEGER (PK) | Unique ID for the freelancer |
| user_id | INTEGER (FK → User.id) | Reference to the main user account |
| bio | TEXT | Professional summary |
| skills | VARCHAR | List of skills/tags |
| hourly_rate | DECIMAL | Expected pay per hour |
| total_earned | DECIMAL | Cumulative earnings |

---

## 4. Jobs Table
Stores project listings posted by clients.

| Column Name | Data Type | Description |
| :--- | :--- | :--- |
| id | INTEGER (PK) | Unique ID for the job |
| client_id | INTEGER (FK → User.id) | The client who posted the job |
| title | VARCHAR | Job title |
| description | TEXT | Detailed job requirements |
| budget | DECIMAL | Fixed project budget |
| category_id | INTEGER (FK) | Reference to Job Categories |
| status | VARCHAR | 'Open', 'Hired', 'Completed' |
| created_at | DATETIME | Date of posting |

---

## 5. Bids (Proposals) Table
Stores bids submitted by freelancers for specific jobs.

| Column Name | Data Type | Description |
| :--- | :--- | :--- |
| id | INTEGER (PK) | Unique ID for the bid |
| job_id | INTEGER (FK → Job.id) | The job being bid on |
| freelancer_id | INTEGER (FK → User.id) | The freelancer bidding |
| bid_amount | DECIMAL | Proposed price |
| proposal_text | TEXT | Pitch to the client |
| status | VARCHAR | 'Pending', 'Accepted', 'Rejected' |
| created_at | DATETIME | Submission date |

---

## 6. Transactions (Billing) Table
Tracks all payments made for project budgets, including Razorpay metadata.

| Column Name | Data Type | Description |
| :--- | :--- | :--- |
| id | INTEGER (PK) | Unique ID for the transaction |
| job_id | INTEGER (FK → Job.id) | The job being paid for |
| client_id | INTEGER (FK → User.id) | The payer |
| amount | DECIMAL | Amount transferred |
| razorpay_order_id | VARCHAR | Unique ID from Razorpay API |
| razorpay_payment_id | VARCHAR | ID received after successful payment |
| status | VARCHAR | 'Pending', 'Completed', 'Failed' |
| created_at | DATETIME | Payment initiation date |

---

## 7. Messages Table
Stores real-time chat history between clients and freelancers.

| Column Name | Data Type | Description |
| :--- | :--- | :--- |
| id | INTEGER (PK) | Unique ID for the message |
| job_id | INTEGER (FK → Job.id) | Context of the conversation |
| sender_id | INTEGER (FK → User.id) | ID of the sender |
| receiver_id | INTEGER (FK → User.id) | ID of the recipient |
| content | TEXT | Message body |
| is_seen | BOOLEAN | Read status |
| timestamp | DATETIME | Time sent |

---

## 8. Reviews (Ratings) Table
Stores feedback provided after job completion.

| Column Name | Data Type | Description |
| :--- | :--- | :--- |
| id | INTEGER (PK) | Unique ID for the review |
| job_id | INTEGER (FK → Job.id) | The related project |
| reviewer_id | INTEGER (FK → User.id) | Payer or Worker providing feedback |
| target_id | INTEGER (FK → User.id) | User receiving the review |
| rating | INTEGER (1-5) | Numerical score |
| comment | TEXT | Review details |

---

## 9. Categories Table
Stores the different fields of expertise (e.g., Web Design, Content Writing).

| Column Name | Data Type | Description |
| :--- | :--- | :--- |
| id | INTEGER (PK) | Unique ID for the category |
| name | VARCHAR | Category name |
| slug | VARCHAR | URL-friendly name |

---

## 10. Notifications Table
Stores alerts for users (e.g., New Bid, Payment Received).

| Column Name | Data Type | Description |
| :--- | :--- | :--- |
| id | INTEGER (PK) | Unique ID for the notification |
| user_id | INTEGER (FK → User.id) | Recipient |
| message | VARCHAR | Alert text |
| is_read | BOOLEAN | View status |
| created_at | DATETIME | Timestamp |
