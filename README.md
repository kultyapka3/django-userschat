# UsersChat – Real-Time Chat Application

**UsersChat** is a lightweight real-time chat web application built with **Django** and powered by 
**Agora's Real-Time Messaging (RTM) SDK**. It allows users to log in with a username and instantly start chatting in a 
public feed with live message updates — no page refresh required.

### Main Page
![Main](screenshots/main_page.png)

### Chat Page
![Chat](screenshots/chat_page.png)

---

## Features

- **Real-time messaging**: Powered by Agora RTM SDK for instant message delivery.
- **Token-based authentication**: Securely generates Agora RTM tokens via backend.
- **Persistent chat history**: Messages are stored in a database and displayed on page load.
- **No registration/login system required**: Users enter a username and join immediately.
- **Easy to deploy**: Built with Django, SQLite, and pure JavaScript (no additional frontend framework).

---

## Technologies Used

- **Backend**: Django (Python)
- **Frontend**: HTML, CSS, JavaScript
- **Real-Time Communication**: [Agora RTM SDK](https://docs.agora.io/en/real-time-messaging/rtm_overview)
- **Authentication**: JWT (via `djangorestframework-simplejwt`)
- **APIs**: RESTful endpoints using Django REST Framework
- **Database**: SQLite (default, can be upgraded to PostgreSQL/MySQL)

---

## Project Structure

```
userschat/
    ├───userschat/    # Project settings
    │   ├───__init__.py
    │   ├───asgi.py
    │   ├───settings.py
    │   ├───urls.py
    │   └───wsgi.py
    ├───base/    # Main app
    │   ├───migrations/
    │   │   └───__init__.py
    │   ├───__init__.py
    │   ├───admin.py
    │   ├───apps.py
    │   ├───models.py
    │   ├───serializers.py
    │   ├───tests.py
    │   ├───urls.py
    │   └───views.py
    ├───static/    # Static files
    │   ├───assets/    # Agora SDK
    │   │   └───agora-rtm-sdk-1.5.1.js
    │   ├───styles/
    │   │   └───main.css
    │   └───config.json    # Agora config file
    ├───templates/    # HTML templates
    │   ├───feed.html
    │   ├───login.html
    │   └───main.html
    ├───db.sqlite3    # SQLite database
    └───manage.py    # Django management script
```

---

## Agora Setup

To run this app, you need an **Agora developer account**:

1. Go to [Agora Console](https://console.agora.io/)
2. Create a project and get your:
   - `App ID`
   - `App Certificate`
3. Replace them in `static/config.json`:

```json
{
  "APP_ID": "your_app_id_here",
  "APP_CERTIFICATE": "your_app_certificate_here"
}
```

---

## How to Run Locally

1. Clone the repository:

   ```bash
   git clone https://github.com/your-username/your-repo-name.git 
   cd your-repo-name
   
2. Create and activate a virtual environment:

    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   
3. Install dependencies:

    ```bash
    pip install -r requirements.txt
   
4. Apply migrations:

    ```bash
    python manage.py makemigrations
    python manage.py migrate
   
5. Run the development server:

    ```bash
    python manage.py runserver
   
6. Open your browser and go to: http://127.0.0.1:8000/

---

## Admin Panel

To access the admin panel:

1. Create a superuser:

    ```bash
    python manage.py createsuperuser
   
2. Go to: http://127.0.0.1:8000/admin

---

## Endpoints

- `/` — Public chat feed (requires login)
- `/login` — Login page to enter username
- `/add/` — API: Create a new post (POST)
- `/get_token/` — API: Get Agora RTM token
- `/admin` — Django admin panel

---

## How It Works

1. User visits /login, enters a username (saved in localStorage).
2. Redirected to / — chat feed.
3. Backend generates a secure Agora RTM token.
4. Frontend connects to Agora RTM channel and listens for messages.
5. Messages are broadcasted in real time and stored in the database.
