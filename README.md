# EmployeeCSV Server

Flask + CSV database + login gate. Runs in Termux on Android — phone as server, browser or Android wrapper as interface. Same database, different interface.

**Developed by Bain Amigo**

## What it proves

- Add employee, list employees, delete with trash icon, download CSV
- Login gate with password you choose
- Same Wi-Fi access from another phone or tablet
- No cloud needed. Local Wi-Fi works without internet provider.

## Browser interface

![Employee App in browser](docs/browser-employees.jpg)

## Android packaging interface

Android is extra packaging — visible in phone as app, direct contact to users. If students have problems creating Android version, browser is other choice.

![Employee App in EmployeeWeb](docs/employeeweb.jpg)

## Install in Termux

```bash
git clone https://github.com/genesacenas/employeecsv-server.git
cd employeecsv-server
pkg update && pkg upgrade -y
pkg install python -y
pip install flask
```

## Run

Start server with password **you** choose:

```bash
EMPLOYEE_APP_PASSWORD='your-password' python3 app.py
```

Replace `your-password` with your own. Do not send password to anyone.

Open browser same phone:

```text
http://127.0.0.1:5000
```

Login first, then Add employee form and Employees table. Duplicate ID refused. Trash icon deletes after confirmation. Download CSV saves `employee.csv`.

## Other phone or tablet, same Wi-Fi

In new Termux session:

```bash
ip addr show wlan0 | grep "inet "
```

Other device browser: `http://PHONE-IP:5000` using real address shown.

## Wall: just `python3 app.py`

No password set = login gate refuses everyone. Every password is wrong. This is fail-closed protection, not mistake.

![Wrong password gate](docs/login-wrong-password.jpg)

Stop server with `CTRL+C`. Change password by restarting with new `EMPLOYEE_APP_PASSWORD` value.

## Structure

```text
app.py                Flask brain: login, add, delete, list, download
templates/index.html  browser face
employee.csv          database vault
README.txt            plain-text student instruction
docs/                 proof photos
```

`app.py` = brain. `templates/index.html` = face. `employee.csv` = database vault. The database holds the data.

## Common walls

- `No module named flask`: `pip install flask`
- `ERR_CONNECTION_REFUSED`: server not running, or wrong port. 500 is not 5000.
- `Address already in use`: another app owns port 5000. Stop it, or edit app.py port.
- Other phone cannot reach: same Wi-Fi, VPN off, server running, correct LAN address.
- Testing different combinations leads to greater learning.

Backup `employee.csv`. A server without backup is a vault without a twin.

Faith • Strength • Purpose
