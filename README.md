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
If you are facing errors due to an older python installations:
```bash
python3 main.py
```

## How was this made?
*Terminally Online* - as mentioned before - was born out of an idea for making a retro-themed project.  I had heard of programs like [Lynx](https://lynx.invisible-island.net/) before, but had never personally tried it.  So instead of acting like a sane person and simply trying Lynx, I made my own terminal "browser"  Honestly, the hardest part about this was just the sheer amount of learning I had to do to create this program.  For one, I had to learn numpy and playwright to figure out how to properly and efficently process browser feed streams.  Additionally, this was a great moment to expand upon my knowledge of image processing from CS50, as this time, I had to process entire frames of a headless browser process into ascii characters.

## Challenges
*Write this when you get home from work!*