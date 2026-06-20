\# Task Manager API (FastAPI)



A backend task management system built using FastAPI that allows users to manage tasks with full CRUD operations and basic authentication.



\---



\##  Features



\* User Registration \& Login (secure password hashing)

\* Create Tasks

\* View All Tasks

\* Update Task Status (mark as done)

\* Delete Tasks

\* Persistent storage using SQLite

\* Input validation and error handling



\---



\##  Key Concepts Implemented



\* \*\*REST API Design\*\* → Clean and structured endpoints

\* \*\*CRUD Operations\*\* → Create, Read, Update, Delete tasks

\* \*\*Database Integration\*\* → Using SQLAlchemy ORM

\* \*\*User Authentication (basic)\*\* → Secure password handling

\* \*\*Separation of Concerns\*\* → API, models, and DB layers



\---



\##  Tech Stack



\* \*\*Backend:\*\* FastAPI

\* \*\*Database:\*\* SQLite

\* \*\*ORM:\*\* SQLAlchemy

\* \*\*Security:\*\* Passlib (bcrypt)



\---



\##  Project Structure



```

TaskManagerAPI/

│

├── main.py          # API routes \& logic

├── models.py        # Database models

├── database.py      # DB connection

├── init\_db.py       # DB setup

├── requirements.txt

└── README.md

```



\---



\##  Run Locally



```bash

pip install -r requirements.txt

python init\_db.py

python -m uvicorn main:app --reload

```



\---



\##  API Endpoints



\### Auth



\* `POST /register`

\* `POST /login`



\### Tasks



\* `GET /tasks`

\* `POST /add-task`

\* `PUT /mark-done`

\* `DELETE /delete-task`



\---



\##  API Docs



Swagger UI available at:



```

http://127.0.0.1:8000/docs

```



\---



\##  Future Improvements



\* Add JWT authentication

\* Add user-specific tasks (multi-user isolation)

\* Add pagination for large datasets

\* Migrate to PostgreSQL for scalability



\---



\##  Author



Built as part of backend engineering practice focusing on API design, database integration, and scalable system thinking.



