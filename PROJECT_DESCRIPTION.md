# FreelanceHub — Freelancer Marketplace Platform

## Project Overview

This project, titled **"Freelancer Marketplace with Real-Time Analytics and CRM Integration"**, focuses on developing a comprehensive web-based application that enables efficient freelance work management and business collaboration. The system is designed to provide a seamless user experience where **freelancers** can browse job listings, submit proposals, communicate with clients, and track their earnings, while **clients** can post projects, evaluate bids, manage contracts, and process payments through a centralized dashboard.

One of the key highlights of the project is the integration of **real-time analytics**, which allows administrators to monitor platform activity, revenue trends, and user engagement. A built-in **CRM module** categorizes users based on their activity, bid history, and transaction behavior, helping administrators maintain platform quality and safety. The platform also includes features such as **job tracking, bid management, secure payment processing (Razorpay), review and rating systems, in-app messaging, and notification management**, making it a complete freelance ecosystem.

Built using modern technologies — **HTML5, Vanilla CSS (Glassmorphism), and JavaScript** for the frontend, **Django (Python)** for the backend, and **SQLite** for the database — the system ensures scalability, efficiency, and reliability. Overall, this project aims to simplify freelance operations, improve client-freelancer collaboration, and provide valuable business insights for better decision-making.

---

## Key Modules

### 1. User Authentication & Profiles
- Role-based registration and login for **Clients**, **Freelancers**, and **Admins**
- Custom profile pages with bio, skills, avatar, portfolio items, and ratings
- Saved jobs feature for freelancers to bookmark interesting projects
- Reusable proposal templates stored on the freelancer's profile

### 2. Job Management
- Clients can post detailed job listings with title, description, budget, deadlines, and required skills
- Jobs are categorized by **experience level** (Entry / Intermediate / Expert) and **type** (Fixed Price / Hourly Rate)
- Job status tracking: **Open → In Progress → Completed**
- Freelancers can report fake or spam job postings

### 3. Bidding System
- Freelancers submit proposals with a custom bid amount and pitch text
- Clients review all incoming bids and accept or reject them
- Bid status: **Pending → Accepted / Rejected**
- Accepting a bid automatically assigns the freelancer and moves the job to "In Progress"

### 4. Messaging (Chat)
- Secure, job-scoped in-app messaging between clients and their assigned freelancers
- Message read/unread status tracking
- Real-time-style conversation threads per job context

### 5. Payments (Razorpay Integration)
- Clients initiate payments for completed jobs via the **Razorpay** payment gateway
- Transaction records store Razorpay Order ID, Payment ID, and Signature for verification
- Payment statuses: **Pending → Completed / Failed**
- Mock Payment Mode available for safe development and testing

### 6. Reviews & Ratings
- After job completion, clients leave a rating (1–5) and written review for the freelancer
- Review data feeds into the freelancer's overall profile rating
- One review per completed job enforced at the database level

### 7. Notifications
- Automated alerts for key events: new bid received, bid accepted/rejected, payment processed, new message
- Unread notification badge count displayed in the navigation bar
- Mark-as-read functionality

### 8. Admin Dashboard
- Centralized moderation panel with platform-wide statistics
- **User Management**: Block or unblock clients and freelancers
- **Job Moderation**: Monitor and delete inappropriate or spam job postings
- **Bid Oversight**: View all bids across the platform
- **Payment Tracking**: Full visibility into all transactions
- **Review Management**: Monitor and remove abusive or fake reviews

---

## Technology Stack

| Layer       | Technology                                      |
|:------------|:------------------------------------------------|
| Frontend    | HTML5, Vanilla CSS (Glassmorphism), JavaScript  |
| Backend     | Django 4.x (Python)                             |
| Database    | SQLite (default), upgradeable to PostgreSQL     |
| Payments    | Razorpay Payment Gateway API                    |
| Auth        | Django's built-in AbstractUser (extended)       |
| Media       | Pillow (image handling for avatars & portfolio) |
| Styling     | Custom CSS — dark mode, vibrant green theme     |

---

## Database Tables Summary

| Table         | Purpose                                                        |
|:--------------|:---------------------------------------------------------------|
| Users         | Core authentication — username, email, role flags, block status |
| Profile       | Extended freelancer info — bio, skills, avatar, rating         |
| PortfolioItem | Project samples linked to a freelancer's profile               |
| Job           | Client job postings — budget, deadline, skills, status         |
| Bid           | Freelancer proposals — amount, proposal text, status           |
| Transaction   | Payment records with Razorpay integration metadata             |
| Message       | Job-scoped chat messages between client and freelancer         |
| Review        | Post-completion ratings and comments                           |
| Notification  | System alerts for platform events                              |
| Report        | User-submitted reports on fake jobs or spam accounts           |

---

## User Roles & Capabilities

### Client
- Post and manage job listings
- Browse and evaluate freelancer proposals
- Accept bids to hire a freelancer
- Chat with assigned freelancer
- Process payments via Razorpay
- Submit reviews after project completion

### Freelancer
- Browse and filter available jobs
- Submit bids with custom proposals and amounts
- Track active bids and assigned projects via dashboard
- Communicate with clients through in-app chat
- Maintain a portfolio and profile for credibility

### Admin
- Full platform visibility and moderation control
- Manage all users, jobs, bids, payments, and reviews
- Block/unblock users to ensure platform safety
- Monitor platform health through analytics dashboard

---

## Design Philosophy

FreelanceHub uses a **Modern Glassmorphism** design language:
- Deep dark backgrounds with glowing **green accents** (`#00B612`)
- Translucent glass-card components with blur and border effects
- Smooth hover animations and micro-interactions
- Fully responsive layouts for desktop and mobile
- Google Fonts integration for premium typography

---

## Installation & Setup

```bash
# 1. Clone the repository
git clone <repository-url>
cd FreelanceHub

# 2. Install dependencies
pip install django pillow python-dotenv razorpay

# 3. Configure environment variables
# Copy .env.example to .env and fill in your Razorpay keys

# 4. Run database migrations
python manage.py makemigrations
python manage.py migrate

# 5. Create an Admin user
python manage.py create_admin

# 6. Start the development server
python manage.py runserver
```

---

## Project Goals

- Simplify freelance project management for both clients and freelancers
- Provide a secure, transparent bidding and payment ecosystem
- Improve platform trust through a review and rating system
- Give administrators full control and visibility via a dedicated dashboard
- Deliver valuable business insights through real-time analytics and CRM-style user categorization

---

*Built with ❤️ using Django & modern web technologies.*
