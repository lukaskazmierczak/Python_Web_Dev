# Python & Web Development | CodeWizardsHQ Level I

![Python](https://img.shields.io/badge/python-%233670A0.svg?style=for-the-badge&logo=python&logoColor=ffdd54) ![HTML5](https://img.shields.io/badge/html5-%23E34F26.svg?style=for-the-badge&logo=html5&logoColor=white) ![CSS](https://img.shields.io/badge/css-%23663399.svg?style=for-the-badge&logo=css&logoColor=white)

These are my first Python projects. I made most of them in the four CodeWizardsHQ Level I classes, which I finished in February 2023 when I was in 7th grade. Santa Search I made on my own. You can run every one of them in your browser with the Run demo links, or see them on my [portfolio site](https://lukaskazmierczak.github.io).

## Probability & Simulation

>[**Python Probability Games**](https://lukaskazmierczak.github.io/run/probability-games.html)<br>
>*CodeWizardsHQ · Beyond Basics with Python · Jul 2022*<br>
>Three short games I made with random numbers, each with a probability idea behind it. In Odds and Evens, the computer holds up 1 to 5 fingers, and three of those are odd, so the right call wins 3 times out of 5. In Coin Toss, each guess is 50/50, so getting 3 in a row for the grand prize is a 1-in-8 chance. In Fifty To Win, you only score when your dice total's parity (even or odd) matches the round number. The rolls were later fixed to add two separate `randint(1, 6)` dice, so 7 comes up most often like with real dice. Every game asks again if you type something that isn't a valid answer.<br>
>[Run demo](https://lukaskazmierczak.github.io/run/probability-games.html) · View code for [Odds and Evens](https://github.com/lukaskazmierczak/Python_Web_Dev/blob/main/OddsAndEvens_Project/OddsAndEvens.py) · [Coin Toss](https://github.com/lukaskazmierczak/Python_Web_Dev/blob/main/CoinToss_Project/CoinToss.py) · [Fifty To Win](https://github.com/lukaskazmierczak/Python_Web_Dev/blob/main/FiftyToWin_Project/FiftyToWin.py)<br>
>
><img src="images/python-odds-and-evens.png" width="400" alt="Sample output of Odds and Evens"><br>

## Coding Foundations

>[**Geometry Assistant**](https://github.com/lukaskazmierczak/Python_Web_Dev/tree/main/GeometryAssistant_Project)<br>
>*CodeWizardsHQ · Beyond Basics with Python · Jul 2022*<br>
>Takes measurements you type in and finds a circle's perimeter and area, a right triangle's area and hypotenuse with the Pythagorean theorem, and a rectangle's area and perimeter. It uses `math.pi` and rounds answers to two decimal places with `round()`.<br>
>[Run demo](https://lukaskazmierczak.github.io/run/geometry-assistant.html) · [View code](https://github.com/lukaskazmierczak/Python_Web_Dev/blob/main/GeometryAssistant_Project/GeometryAssistant.py) · Type a radius, two triangle legs, and two rectangle sides<br>
>
><img src="images/python-geometry-assistant.png" width="400" alt="Sample output of Geometry Assistant"><br>

>[**Movie Ratings**](https://github.com/lukaskazmierczak/Python_Web_Dev/tree/main/MovieRatings_Project)<br>
>*CodeWizardsHQ · Beyond Basics with Python · Jul 2022*<br>
>Movies and their ratings are stored in a dictionary, and each menu option (view all, look one up, add, update, remove) is its own function. It checks whether a movie is in the dictionary before changing it, and it doesn't crash if you type a word instead of a number.<br>
>[Run demo](https://lukaskazmierczak.github.io/run/movie-ratings.html) · [View code](https://github.com/lukaskazmierczak/Python_Web_Dev/blob/main/MovieRatings_Project/MovieRatings.py) · Type a menu number, such as 1 to see all movies<br>
>
><img src="images/python-movie-ratings.png" width="400" alt="Sample output of Movie Ratings"><br>

>[**Santa Search**](https://github.com/lukaskazmierczak/Python_Web_Dev/tree/main/SantaSearch_Project)<br>
>*Personal project · Dec 2022*<br>
>Santa Search was my first project on my own. I'd built a wizard game in my CodeWizardsHQ class, and I took what I learned and turned it into my own game just for fun. I made it for my Grandma for Christmas when I was 12, right as I reached my first capstone after four coding classes, so I could show her and my family what I had learned. You move Santa with W A S D to grab his present without getting hit by goblins. Each goblin moves back and forth with `animate_down` or `animate_left`, `check_collision` calls a function that takes away a heart and sends Santa back to the start, and touching the present calls `win()`. It runs Python in the browser with the CodeWizardsHQ wizardlib library.<br>
>[Play it](https://lukaskazmierczak.github.io/run/santa-search/) · [View code](https://github.com/lukaskazmierczak/Python_Web_Dev/blob/main/SantaSearch_Project/program.py) · Click Start, then move Santa with W A S D<br>
>
><img src="images/santa-search.gif" width="400" alt="Lukas showing his Grandma and family Santa Search on Christmas Day 2022, then the game being played, Santa dodges the goblins and grabs the present"><br>

>[**Rock Paper Scissors Simulator**](https://github.com/lukaskazmierczak/Python_Web_Dev/tree/main/RockPaperScissors_Project)<br>
>*CodeWizardsHQ · Level I · Feb 2023*<br>
>A `while True` loop plays rounds against the computer until you say you're done. The computer picks with `random.choice`, a function decides who won the round, and a scoreboard shows the wins after each round and the final winner at the end.<br>
>[Run demo](https://lukaskazmierczak.github.io/run/rock-paper-scissors-python.html) · [View code](https://github.com/lukaskazmierczak/Python_Web_Dev/tree/main/RockPaperScissors_Project) · Type a username, then rock, paper or scissors each round<br>
>
><img src="images/python-rock-paper-scissors.png" width="400" alt="Sample output of Rock Paper Scissors"><br>

>[**Wizard Game**](https://github.com/lukaskazmierczak/Python_Web_Dev/tree/main/WizardGame_Project)<br>
>*CodeWizardsHQ · Level I Capstone · Feb 2023*<br>
>Your health, potions and gold are stored in a dictionary. `Rooms.py` makes up each room by picking random words from lists, like a creepy crypt with a golden statue. Searching can find gold or cost you 10 health, and healing uses up a potion. The goal is to get as much gold as you can before your health runs out.<br>
>[Run demo](https://lukaskazmierczak.github.io/run/wizard-game.html) · [View code](https://github.com/lukaskazmierczak/Python_Web_Dev/tree/main/WizardGame_Project) · Type your name, then move on, search, heal or quit each turn<br>
>
><img src="images/python-wizard-game.png" width="400" alt="Sample output of the Wizard Game"><br>

**Courses** <br>
CodeWizardsHQ Level I, four classes and about 100 hours. Intro to Programming with Python, Beyond Basics with Python, Webpages with HTML & CSS, and the Level I Capstone. This is where I learned functions, loops, dictionaries, random numbers, checking what the user types, and my first HTML and CSS. <br>


**Fall 2026 update** <br>
In Fall 2026 I archived this coursework onto GitHub, using an AI assistant for formatting, writing help and code cleanup. All underlying projects and code are my own work.
