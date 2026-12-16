EMPLOYEE APP — STUDENT PACKAGE
Flask + CSV database + login gate. Runs in Termux on Android.
Developed by Bain Amigo

WHAT IS INSIDE
employee-app/
  app.py              Flask brain: login, add employee, list, download CSV
  templates/index.html  browser face
  employee.csv        database file (plain CSV, no cloud)
  README.txt          this instruction

INSTALL IN TERMUX — COPY, PASTE, RUN

1. Put employee-app-student-v3.zip in Downloads, then verify it landed:
   ls -lt ~/storage/downloads/ | head

2. Install Python, unzip, and Flask FIRST (internet needed once).
   The unzip tool must exist before step 3 can open the zip:
   pkg update && pkg upgrade -y
   pkg install python unzip -y
   pip install flask

3. Unzip in home:
   cd ~
   unzip ~/storage/downloads/employee-app-student-v3.zip
   cd employee-app
   ls -la

4. Start the server with a password YOU choose:
   EMPLOYEE_APP_PASSWORD='your-password' python3 app.py

   Replace your-password with your own. Do not send your password to anyone.
   No password set = login gate refuses everyone.

5. Open in browser on same phone:
   http://127.0.0.1:5000

   Login first, then Add employee form and Employees table.
   Try: ID 2, Name Juan, Age 25, Salary 18000. Tap Add Employee.
   Duplicate ID is refused. Download CSV saves employee.csv.

6. Open from another phone/tablet on same Wi-Fi:
   In a new Termux session, find server address:
   ip addr show wlan0 | grep "inet "
   Example: inet 192.168.1.25/24 means address 192.168.1.25.
   Other device browser: http://192.168.1.25:5000
   Replace with your real address. Local Wi-Fi works without internet provider.

7. Stop server: CTRL+C in the Termux session running app.py.
   Change password: stop, start again with new EMPLOYEE_APP_PASSWORD value.

STRUCTURE LESSON
app.py = brain. templates/index.html = face. employee.csv = database vault.
Create employee, Read list, download CSV. The database holds the data.
Backup employee.csv. A server without backup is a vault without a twin.

COMMON WALLS
- No module named flask: pip install flask
- ERR_CONNECTION_REFUSED: server not running, or wrong port. 500 is not 5000.
- Address already in use: another app owns port 5000. Stop it, or edit app.py port.
- Other phone cannot reach: same Wi-Fi, VPN off, server running, correct LAN address.

PROOF TO SEND BACK
Screenshot of the Employees table after you add one employee.
Never send your password. The frame is the proof.

Faith • Strength • Purpose
