![Terminally Online](thumbnailgif.gif)
# Terminally Online
*Terminally Online* is a basic recreaction of a browser in the terminal.  Every pixel is rendered using ascii characters!  I came up with this idea when originally seeing "RetroVerse" a (now-canceled) YSWS all about that "retro-aesthetic".

## Features
- Open nearly any website on the internet!
- Automatic Hi-Res Rendering mode for images file links
- Custom "UI" (if you can call it that)

## Running Codebase on your own system!
### Developing/Testing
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
<sub>*Upon project start, you will notice a new CMD or Konsole (pretty much whatever you have as your pre-installed console app) window launch along with a seemingly random chromium window with the text TERMINALLY ONLINE on it.  DON'T CLOSE EITHER WINDOW!!!  Just minimize the chromium window and use the terminal window.  Now, if a CAPTCHA or other prompt pops-up on screen, you can always reopen the chromium window to complete it manually, then return to the terminal window.  I have attempted to minimize such pop-ups, but they are inevitable due to the use of Playwright in the project.  Just don't close the chromium window or else the program literally crashes :skull:*</sub>

### Compiling
The easiest options for compiling *Terminally Online* is ~~pyinstaller~~ [Nuitka](https://nuitka.net/).

Before we can compile the project, we must first install Nuitka into our venv:
```bash
pip install nuitka
```
Next, we can use the following command to actually have Nuitka *work it's magic*

Building on Linux:
```bash
python -m nuitka --mode=onefile --assume-yes-for-downloads --output-dir=dist --output-filename=Terminally-Online --include-package=playwright --playwright-include-browser=all --include-data-files=homepage.html=homepage.html --include-data-files=errorpage.html=errorpage.html main.py
```

Building on Windows:
```bash
python -m nuitka --mode=onefile --assume-yes-for-downloads --output-dir=dist --output-filename=Terminally-Online.exe --include-package=playwright --playwright-include-browser=all --include-data-files=homepage.html=homepage.html --include-data-files=errorpage.html=errorpage.html main.py
```
*Disclaimer for MacOS users: MacOS is not supported due to me (TechNerd64) being unable to test *Terminally Online's* functionality on the OS.

## Running the Compiled Executables

### Pre-requisites
All you need to do is "cd" to the appropriate directory (example below):
```bash
cd Desktop/{folder-with-program}
```
### Running the Program
On Linux-based systems, this is as easy as:
```bash
./Terminally-Online
```

On Windows:
```bash
./Terminally-Online.exe
```
### OR, Just double click the executable to run!

<sub>*Upon project start, you will notice a new CMD or Konsole (pretty much you whatever you have as your pre-installed console app) window launch along with a seemingly random chromium window with the text TERMINALLY ONLINE on it.  DON'T CLOSE EITHER WINDOW!!!  Just minimize the chromium window and use the terminal window.  Now, if a CAPTCHA or other prompt pops-up on screen, you can always reopen the chromium window to complete it manually, then return to the terminal window.  I have attempted to minimize such pop-ups, but they are inevitable due to the use of Playwright in the project.  Just don't close the chromium window or else the program literally crashes :skull:*</sub>

## How was this made?
*Terminally Online* - as mentioned before - was born out of an idea for making a retro-themed project.  I had heard of programs like [Lynx](https://lynx.invisible-island.net/) before, but had never personally tried it.  So instead of acting like a sane person and simply trying Lynx, I made my own terminal "browser"  Honestly, the hardest part about this was just the sheer amount of learning I had to do to create this program.  For one, I had to learn numpy and playwright to figure out how to properly and efficently process browser feed streams.  Additionally, this was a great moment to expand upon my knowledge of image processing from CS50, as this time, I had to process entire frames of a headless browser process into ascii characters.

## Challenges
I must admit this project was one of my most dificult to complete.  From full rewrites to google security measures, heck, to vscode error detection, just straight up being wrong, there were many issues during development.

- Interference between Rich and Prompt_Toolkit - This one really pissed me off *sob *  So because both Rich and Prompt_Toolkit were trying to "control" the screen, they were messing with each other.  So, I simply added a buffer: Rich renders first then Promp_Toolkit, but then you got weird flashing since their was now even more delay than before.  So I had to rewrite a large chunk of the codebase to be FULLY prompt_toolkit, with no Rich.  

- Capture efficency - So due to the way the terminal screen is rendered, I found it rather hard to optimize to allow for maximum refreshes a second.  This isn't solved, but I'm getting closer with Numpy and tricks like overwriting frames instead of clearing then drawing.

- Google Secrity Measures - Ok, so in order to actual gain the terminal output, Terminally Online launches a headless chromium process in the background and essentially streams a feed from that headless window.  But, because the account isn't logged in to a google account, YouTube will fail to play videos past 1-2 mins (I checked ad-blocker, it's not it).  This was really annoying because it made testing video streaming rather dificult.Additionally, when I was adding more geneeral search integration like how chrome has, Google search kept forcing captchas, but due to terminal limits there is no mouse input, so I had to swtich that integration to duckduckgo.

- Headless vs. Headed - So this was a long debate for me, I either, 1) keep headless functionality but deal with constant captchas and some broken pages, or 2) make it headed, but just tell the user to minimize headed browser process when not needing it.  I chose Option #2 after much debate cause it just solved so many issues without possibly breaking some sites Terms of Service.

## Credits:
- [GiMaker](https://github.com/GiMakerGit) for helping making mouse controls work and with helping use Nuitka.