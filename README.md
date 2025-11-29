# install python 3.10 or higher(installed Python 3.13.9 )
#install virtual environment using the command - python -m venv venv
# activate venv using - venv\Scripts\activate (do it for every new terminal session for the project)
#install fastapi - pip install fastapi
#install Uvicorn (server to run FastAPI) - pip install uvicorn[standard]
#Create a file main.py
#run the file using uvicorn main:app --reload
#integrate sql - https://fastapi.tiangolo.com/tutorial/sql-databases/
pip install sqlalchemy pymysql alembic python-dotenv
create folder /app
create .env file

run docker container -
docker pull mysql:8.0
docker run -d --name mysql-container -e MYSQL_ROOT_PASSWORD=testdb -e MYSQL_DATABASE=testdb -p 3307:3306 mysql:8.0
---above one time only---
ocker start mysql-container
docker exec -it mysql-container mysql -u root -ptestdb

if u want to stop docker - docker stop mysql-container
