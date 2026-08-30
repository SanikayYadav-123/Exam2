# Multi-Tier Flask + MariaDB Web Application

Practice deployment project based on the same architecture as the original practical: Flask + PyMySQL + MariaDB + Gunicorn + Git on AWS EC2.

## Features
- User registration
- User login with Werkzeug password hashing
- User dashboard
- Admin login
- Admin dashboard showing registered users
- Logout
- Environment variables with `.env`

## Local / EC2 setup

```bash
sudo yum update -y
sudo yum install -y python3 python3-pip git mariadb105-server
sudo systemctl start mariadb
sudo systemctl enable mariadb

sudo mysql < database.sql

python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

cp .env.example .env
python3 create_admin.py

gunicorn --bind 0.0.0.0:5000 app:app
```

Open port 5000 in the EC2 Security Group for practice and visit:

`http://EC2_PUBLIC_IP:5000`

Default admin:
- Username: `admin`
- Password: `admin123`

Do not commit `.env` to GitHub.
