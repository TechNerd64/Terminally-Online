# Terminally Online
*Terminally Online* is a basic recreaction of a browser in the terminal.  Every pixel is rendered using ascii characters!  I came up with this idea when originally seeing "RetroVerse" a (now-canceled) YSWS all about that "retro-aesthetic".

## Running Codebase on your own system!
In order to run this codebase on your own system, first, clone the codebase:
```bash
git clone https://github.com/TechNerd64/Terminally-Online.git
```

Install the neccassary requirements:
```bash
pip install -r "requirements.txt"
```

Install Chromium for use with Playwright:
```bash
playwright install chromium
```
Finally type:
```bash
python main.py
```
or
If you are facing errors due to ole python installations:
```bash
python3 main.py
```