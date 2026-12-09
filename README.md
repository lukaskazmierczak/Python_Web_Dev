# Python & Web Development | CodeWizardsHQ Level I

![Python](https://img.shields.io/badge/python-%233670A0.svg?style=for-the-badge&logo=python&logoColor=ffdd54) ![HTML5](https://img.shields.io/badge/html5-%23E34F26.svg?style=for-the-badge&logo=html5&logoColor=white) ![CSS](https://img.shields.io/badge/css-%23663399.svg?style=for-the-badge&logo=css&logoColor=white)

**Project Overview**
These are Python projects from the CodeWizardsHQ Level I Programming & Web Development courses, which I finished in February 2023.
The four courses covered Python, HTML and CSS, starting with the basics and building up to apps, games and websites. I grouped the projects by the skills they build for my quantum key distribution research.

▶ Every project runs right in your browser. Look for the **Run demo** links below, or check out my [portfolio site](https://lukaskazmierczak.github.io).

## Probability & Simulation
*Quantum measurements are random, so I need to be able to simulate randomness and check if the results match what probability predicts.*

>[**Python Probability Games**](https://lukaskazmierczak.github.io/run/probability-games.html)<br>
>*CodeWizardsHQ · Beyond Basics with Python · Jul 2022*<br>
>Three short games I made with random numbers, each with a probability idea behind it. In Odds and Evens, the computer holds up 1 to 5 fingers, and three of those are odd, so the right call wins 3 times out of 5. In Coin Toss, each guess is 50/50, so getting 3 in a row for the grand prize is a 1-in-8 chance. In Fifty To Win, you only score when your dice total's parity (even or odd) matches the round number. I later fixed the rolls to add two separate dice, so 7 comes up most often, like with real dice. Every game asks again if you type something that isn't a valid answer.<br>
>[Run demo](https://lukaskazmierczak.github.io/run/probability-games.html) · View code for [Odds and Evens](https://github.com/lukaskazmierczak/Python_Web_Dev/blob/main/OddsAndEvens_Project/OddsAndEvens.py) · [Coin Toss](https://github.com/lukaskazmierczak/Python_Web_Dev/blob/main/CoinToss_Project/CoinToss.py) · [Fifty To Win](https://github.com/lukaskazmierczak/Python_Web_Dev/blob/main/FiftyToWin_Project/FiftyToWin.py)<br>
>
><img src="images/python-odds-and-evens.png" width="400" alt="Sample output of Odds and Evens"><br>

## General Programming Foundations
*Research code has to actually work, and it's the basics like planning a program, using classes and testing that make that happen.*

>[**Geometry Assistant**](https://github.com/lukaskazmierczak/Python_Web_Dev/tree/main/GeometryAssistant_Project)<br>
>*CodeWizardsHQ · Beyond Basics with Python · Jul 2022*<br>
>Finds a circle's perimeter and area, a right triangle's area and hypotenuse (with the Pythagorean theorem), and a rectangle's area and perimeter from the measurements you type in. It uses Python's exact value of pi and rounds answers to two decimal places.<br>
>[Run demo](https://lukaskazmierczak.github.io/run/geometry-assistant.html) · [View code](https://github.com/lukaskazmierczak/Python_Web_Dev/blob/main/GeometryAssistant_Project/GeometryAssistant.py) · Type a radius, two triangle legs, and two rectangle sides<br>
>
><img src="images/python-geometry-assistant.png" width="400" alt="Sample output of Geometry Assistant"><br>

>[**Movie Ratings**](https://github.com/lukaskazmierczak/Python_Web_Dev/tree/main/MovieRatings_Project)<br>
>*CodeWizardsHQ · Beyond Basics with Python · Jul 2022*<br>
>A menu program that keeps track of movies you've watched and their ratings in a dictionary. You can view them all, look one up, add, update or remove. It doesn't crash if a movie isn't on the list or if you type a word instead of a number.<br>
>[Run demo](https://lukaskazmierczak.github.io/run/movie-ratings.html) · [View code](https://github.com/lukaskazmierczak/Python_Web_Dev/blob/main/MovieRatings_Project/MovieRatings.py) · Type a menu number, such as 1 to see all movies<br>
>
><img src="images/python-movie-ratings.png" width="400" alt="Sample output of Movie Ratings"><br>

>[**Santa Search**](https://github.com/lukaskazmierczak/Python_Web_Dev/tree/main/SantaSearch_Project)<br>
>*Personal project · Dec 2022*<br>
>I made this game for my Grandma for Christmas when I was 12. I had just made it to my first capstone after four coding classes, and I wanted to show her and the rest of my family what I had learned. Santa lost his present, and you have to grab it without getting hit by the goblins. It runs Python in the browser using the CodeWizardsHQ wizardlib library.<br>
>[Play it](https://lukaskazmierczak.github.io/run/santa-search/) · [View code](https://github.com/lukaskazmierczak/Python_Web_Dev/blob/main/SantaSearch_Project/program.py) · Click Start, then move Santa with W A S D<br>
>
><img src="images/santa-search.gif" width="400" alt="Lukas showing his Grandma and family Santa Search on Christmas Day 2022, then the game being played, Santa dodges the goblins and grabs the present"><br>
>
><img src="images/santa-search-christmas.jpg" width="400" alt="Lukas and his family watching his Grandma play Santa Search on Christmas Day 2022"><br>
>*Showing my Grandma and my family the game on Christmas Day 2022.*<br>
>
><img src="images/santa-search-christmas.gif" width="400" alt="Lukas and his family watching his Grandma play Santa Search on Christmas Day 2022, short clip with no sound"><br>

>[**Rock Paper Scissors Simulator**](https://github.com/lukaskazmierczak/Python_Web_Dev/tree/main/RockPaperScissors_Project)<br>
>*CodeWizardsHQ · Level I · Feb 2023*<br>
>Play Rock Paper Scissors against the computer as many times as you want. It keeps score and tells you who won when you stop playing.<br>
>[Run demo](https://lukaskazmierczak.github.io/run/rock-paper-scissors-python.html) · [View code](https://github.com/lukaskazmierczak/Python_Web_Dev/tree/main/RockPaperScissors_Project) · Type a username, then rock, paper or scissors each round<br>
>
><img src="images/python-rock-paper-scissors.png" width="400" alt="Sample output of Rock Paper Scissors"><br>

>[**Wizard Game**](https://github.com/lukaskazmierczak/Python_Web_Dev/tree/main/WizardGame_Project)<br>
>*CodeWizardsHQ · Level I Capstone · Feb 2023*<br>
>A role-playing game with health, gold and random locations. At each place you choose what to do, and each choice has different effects. The goal is to collect as much gold as you can before your health runs out.<br>
>[Run demo](https://lukaskazmierczak.github.io/run/wizard-game.html) · [View code](https://github.com/lukaskazmierczak/Python_Web_Dev/tree/main/WizardGame_Project) · Type your name, then move on, search, heal or quit each turn<br>
>
><img src="images/python-wizard-game.png" width="400" alt="Sample output of the Wizard Game"><br>

**Technical Skills**

**Python** · Programming logic, functions, dictionaries, randomness, input validation, and interactive functionality <br>
**HTML & CSS** · Webpage structure, styling, and user interface design <br>
**Problem-Solving** · Applying programming concepts to complete projects <br>
**Project Development** · Building and completing applications and websites <br>

**Program Details**

Program · CodeWizardsHQ Level I <br>
100 hours of coding courses · Intro to Programming with Python → Beyond Basics with Python → Webpages with HTML & CSS → Level I Capstone <br>
Technologies · Python, HTML, CSS <br>


**Fall 2026 update** <br>
In Fall 2026 I went back through my old coursework, imported the code from my coursework repos into GitHub and cleaned it up. I used an AI assistant to help fix bugs, write these descriptions and set up the run links. The original programs are my own work from the classes listed above.
