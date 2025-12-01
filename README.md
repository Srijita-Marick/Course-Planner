# Course Planner
Plan your degree with ease using a single, organized dashboard. <br>

## Description
Course Planner Project allows students to plan their degrees easily with a single, organized dashboard. 
Available functions include enrolling, withdrawing, dropping, and so on.
The project is designed in a way that students can navigate the necessary functions easily and plan the schedule in the shortest time possible.

## Installation & Set up
### 1. Clone the repo on your local device.
Open your terminal (Mac/Linux) or Command Prompt / PowerShell (Windows): <br>
#### HTTPS
Run ```git clone https://csgit.ucalgary.ca/srijita.marick/cpsc471-project.git``` <br>
#### SSH
Run ```git clone git@csgit.ucalgary.ca:srijita.marick/cpsc471-project.git``` <br>

### 2. Go to the directory of the repository on the device and activate a virtual environment. 
#### Mac/Linux 
Run ```python3 -m venv venv``` <br>
Run ```source venv/bin/activate``` <br>

#### Windows
Run ``python -m venv venv`` <br>
Run ```venv\Scripts\activate``` <br>

### 3. Install the necessary packages and libraries to the virtual environment.
#### Terminal
Run ```pip install requirements.txt``` <br>

### 4. Create .env file
In the root of your project directory, create a file named .env <br>
#### Mac/ Linux
Run ```touch .env``` <br>

#### Windows
Run ```type nul > .env``` <br>

Open the .env file in a text editor and add the following:
```
DB_USER=<your local mysql username>
DB_PASSWORD=<your local mysql password>
DB_HOST=<your local mysql host server>
DB_NAME=courseplannerdatabase
```
Replace the placeholders (<_>) with your actual MySQL credentials <br>
#### For Example:
```
DB_USER=root
DB_PASSWORD=MySecretPass123
DB_HOST=localhost
DB_NAME=courseplannerdatabase
```
#### Make sure to save the file. The program will read from this file when it runs.

### 5. Initialize pre-defined database and run the app.
#### Terminal
Run ```python course_planner/init_db.py``` <br>
Run ```python run.py``` <br>

## Features
```
1. Sign up/ Log in with Multi-factor Authentication
2. Enhanced Security with password hashing
3. Course enroll, swap, drop, withdraw, and creating timetables
4. Course searchbar
5. Previous Courses and Grades
6. Roadmap to certain concentration
```

## Contact
Created by Srijita Marick, Saw Daniel Aung Khant Moe, Hasanveer Kaur & Sharon Wong
