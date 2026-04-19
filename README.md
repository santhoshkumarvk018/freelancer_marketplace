# Freelance Marketplace - FreelanceHub

A premium, full-stack Freelance Marketplace built with Django. FreelanceHub connects ambitious clients with top-tier freelancers through a seamless job-bidding system.

![Hero Background](static/images/hero_bg.png)

## 🚀 Features

### For Clients

- **Registration & Login**: Role-based authentication.
- **Job Posting**: Create detailed job listings with budget and requirements.
- **Bid Management**: View and evaluate proposals from freelancers.
- **Freelancer Selection**: One-click acceptance to start a contract.
- **Messaging**: Real-time communication with assigned freelancers.
- **Project Completion**: Mark jobs as finished and provide feedback.
- **Rating System**: Rate freelancers on a scale of 1-5.

### For Freelancers

- **Profile Creation**: Showcase skills and bio.
- **Job Browsing**: Explore available projects with filtering.
- **Bidding System**: Submit professional proposals and bid amounts.
- **Dashboard**: Track active bids and assigned projects.
- **Collaboration**: Secure chat with clients once selected.

### For Admins

- **Moderation Dashboard**: Overview of system statistics.
- **User Management**: Block/unblock users to maintain platform safety.
- **Job Moderation**: Monitor and delete inappropriate job postings.
- **Full Visibility**: Access to all system modules for oversight.

## 🛠️ Technology Stack

- **Backend**: Django (Python)
- **Frontend**: HTML5, Vanilla CSS (Glassmorphism design), JavaScript
- **Database**: SQLite (Default)
- **Styling**: Custom CSS with vibrant green theme and dark mode aesthetics.

## 📦 Installation & Setup

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd FreelanceHub
   ```

2. **Install dependencies**:
   ```bash
   pip install django pillow
   ```

3. **Run Migrations**:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

4. **Create a Superuser (Admin)**:
   ```bash
   python manage.py createsuperuser
   ```

5. **Start the Development Server**:
   ```bash
   python manage.py run_server
   ```

## 🎨 Design Philosophy
FreelanceHub utilizes a **Modern Glassmorphism** design language. The UI features:
- Deep dark backgrounds with glowing green accents.
- Translucent card elements with blur effects.
- High-quality abstract imagery for a premium feel.
- Responsive layouts for all devices.

## 📄 License
This project is licensed under the MIT License.
