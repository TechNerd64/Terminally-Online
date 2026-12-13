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
I must admit this project was one of my most dificult to complete.  From full rewrites to google security measures, heck, to vscode error detection, just straight up being wrong, there were many issues during development.

- Interference between Rich and Prompt_Toolkit - This one really pissed me off *sob *  So because both Rich and Prompt_Toolkit were trying to "control" the screen, they were messing with each other.  So, I simply added a buffer: Rich renders first then Promp_Toolkit, but then you got weird flashing since their was now even more delay than before.  So I had to rewrite a large chunk of the codebase to be FULLY prompt_toolkit, with no Rich.  

- Capture efficency - So due to the way the terminal screen is rendered, I found it rather hard to optimize to allow for maximum refreshes a second.  This isn't solved, but I'm getting closer with Numpy and tricks like overwriting frames instead of clearing then drawing.

- Google Secrity Measures - Ok, so in order to actual gain the terminal output, Terminally Online launches a headless chromium process in the background and essentially streams a feed from that headless window.  But, because the account isn't logged in to a google account, YouTube will fail to play videos past 1-2 mins (I checked ad-blocker, it's not it).  This was really annoying because it made testing video streaming rather dificult.Additionally, when I was adding more geneeral search integration like how chrome has, Google search ept forcing captchas, but due to terminal limits there is no mouse input, so I had to swtich that integration to duckduckgo.

- Headless vs. Headed - So this was a long debate for me, I either, 1) keep headless functionality but deal with constant captchas and some broken pages, or 2) make it headed, but just tell the user to minimize headed browser process when not needing it.  I chose Option #2 after much debate cause it just solved so many issues without possibly breaking some sites Terms of Service.

## Credits:
- [GiMaker](https://github.com/GiMakerGit) for helping making mouse controls work.