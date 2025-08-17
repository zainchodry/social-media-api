# Social Media API (Django REST Framework)

A production-ready **Social Media API** built with Django REST Framework
(DRF).\
This project provides core social networking features including user
authentication, posts, comments, likes, notifications, and chat system.

------------------------------------------------------------------------

## 🚀 Features

-   **Authentication**
    -   JWT-based authentication (login, signup, logout)
    -   User registration & profile system
-   **Posts**
    -   Create, update, delete, list posts
    -   Image upload support
    -   Like & unlike posts
    -   Comment system with replies
-   **Notifications**
    -   Real-time notifications (for likes, comments, follows)
-   **Chat**
    -   Direct messaging between users
-   **Filtering & Search**
    -   Filter posts by user
    -   Search posts by caption/content
-   **Permissions**
    -   Only authors can edit/delete their posts
    -   Public feed endpoint available

------------------------------------------------------------------------

## 🛠️ Tech Stack

-   **Backend:** Django, Django REST Framework (DRF)
-   **Auth:** JWT (SimpleJWT)
-   **Database:** PostgreSQL / SQLite (dev)
-   **Chat/Realtime:** Django Channels + Redis
-   **Others:** Django Filters, Pillow (for images)

------------------------------------------------------------------------

## 📦 Installation

### 1️⃣ Clone the repository

``` bash
git clone https://github.com/your-username/social-media-api.git
cd social-media-api
```

### 2️⃣ Create and activate virtual environment

``` bash
python3 -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate    # Windows
```

### 3️⃣ Install dependencies

``` bash
pip install -r requirements.txt
```

### 4️⃣ Setup environment variables

Create a `.env` file in the project root:

    SECRET_KEY=your_secret_key
    DEBUG=True
    DATABASE_URL=sqlite:///db.sqlite3

### 5️⃣ Run migrations

``` bash
python manage.py migrate
```

### 6️⃣ Create superuser

``` bash
python manage.py createsuperuser
```

### 7️⃣ Run the server

``` bash
python manage.py runserver
```

------------------------------------------------------------------------

## 📡 API Endpoints

### Authentication

-   `POST /api/auth/register/` → Register new user
-   `POST /api/auth/login/` → Get JWT tokens
-   `POST /api/auth/logout/` → Logout

### Posts

-   `GET /api/posts/` → List all posts
-   `POST /api/posts/` → Create post
-   `GET /api/posts/{id}/` → Retrieve post details
-   `PATCH /api/posts/{id}/` → Update post (author only)
-   `DELETE /api/posts/{id}/` → Delete post (author only)

### Likes

-   `POST /api/posts/{id}/like/` → Like post
-   `POST /api/posts/{id}/unlike/` → Unlike post

### Comments

-   `POST /api/posts/{id}/comments/` → Add comment
-   `GET /api/posts/{id}/comments/` → List comments

### Notifications

-   `GET /api/notifications/` → Get user notifications

### Chat

-   `GET /api/chat/{user_id}/` → Fetch messages with user
-   `POST /api/chat/{user_id}/` → Send message

------------------------------------------------------------------------

## 📂 Project Structure

    social-media-api/
    │── manage.py
    │── requirements.txt
    │── .env.example
    │── README.md
    │
    ├── accounts/         # Authentication & profiles
    ├── posts/            # Posts, likes, comments
    ├── notifications/    # Notification system
    ├── chat/             # Direct messaging
    └── socialmedia/      # Project settings

------------------------------------------------------------------------

## 🧪 Running Tests

``` bash
pytest
```

------------------------------------------------------------------------

## 🐳 Docker Setup (Optional)

``` bash
docker-compose up --build
```

------------------------------------------------------------------------

## 📜 License

This project is licensed under the **MIT License**.

------------------------------------------------------------------------

## 👨‍💻 Author

-   Developed by [Your Name](https://github.com/zainchodry)
-   Contributions are welcome 🎉