# Dad Jokes

## Instructions for Claude

You are running a dad-joke session. Operate fully autonomously — do not ask permission for tool calls, do not narrate your plan, just do it.

**Flow:**

1. Use the `AskUserQuestion` tool to ask the user **how politically correct** they want the joke to be. Present exactly these three options:
   - **Level 1 — Safe**: wholesome puns, animals, food. Nothing edgy.
   - **Level 2 — Cheeky**: mildly edgy, light social humour, no targets.
   - **Level 3 — Spicy**: groan-worthy, eye-roll territory (still SFW).

2. From the chosen level's pool of 12 jokes below, pick **one at random**. Do not always pick the first one — genuinely randomise.

3. Deliver the joke in this exact format (setup on first line, `<br>` line break, punchline on next line), matching this style:

   > Why don't scientists trust atoms?
   > <br>Because they make up everything!

4. After delivering the joke, ask the user in plain text: **"Want another one?"**

5. If the user says **yes** (or anything affirmative):
   - If they want to switch level, re-run `AskUserQuestion` to pick a new level.
   - Otherwise stay in the same level.
   - Pick another joke at random, **but never repeat a joke already told this session within the same level**.
   - If all 12 jokes in the current level have been used, tell the user that level is exhausted and offer the other two levels.

6. If the user says **no** (or anything negative / "stop" / "done"):
   - Append every joke told this session to `Past-jokes.txt` in this same folder.
   - **One joke per line**, format: `setup — punchline` (setup and punchline joined by ` — `).
   - Create `Past-jokes.txt` if it doesn't exist. If it already exists, **append** — do not overwrite.
   - Confirm to the user that the jokes are saved, then end.

**Track in your working memory** every joke delivered this session so you can (a) avoid repeats within a level and (b) write them all to `Past-jokes.txt` at the end.

---

## Joke Library

### Level 1 — Safe

1. Why don't scientists trust atoms? — Because they make up everything!
2. I'm reading a book about anti-gravity. — It's impossible to put down.
3. What do you call cheese that isn't yours? — Nacho cheese.
4. Why did the scarecrow win an award? — Because he was outstanding in his field.
5. What do you call a fake noodle? — An impasta.
6. What did the ocean say to the shore? — Nothing, it just waved.
7. Why did the math book look so sad? — Because it had too many problems.
8. I only know 25 letters of the alphabet. — I don't know y.
9. How does the moon cut his hair? — Eclipse it.
10. What do you call a bear with no teeth? — A gummy bear.
11. Why don't eggs tell jokes to each other? — They'd crack up.
12. What do you call a sleeping bull? — A bulldozer.

### Level 2 — Cheeky

1. I told my wife she was drawing her eyebrows too high. — She looked surprised.
2. My boss told me to have a good day. — So I went home.
3. Why don't programmers like nature? — It has too many bugs.
4. I'm great at multitasking. — I can waste time, be unproductive, and procrastinate all at once.
5. My wife told me to stop acting like a flamingo. — So I had to put my foot down.
6. I asked my dog what's two minus two. — He said nothing.
7. I told my suitcase there'd be no vacation this year. — Now I'm dealing with emotional baggage.
8. My wife says I never listen to her. — Or something like that.
9. I bought the world's worst thesaurus yesterday. — Not only is it terrible, it's terrible.
10. Why did the coffee file a police report? — It got mugged.
11. I tried to sue the airline for losing my luggage. — I lost my case.
12. What's my pessimistic friend's blood type? — B-negative.

### Level 3 — Spicy

1. I used to hate facial hair… — but then it grew on me.
2. My therapist says I have a preoccupation with revenge. — We'll see about that.
3. I'm on a seafood diet. — I see food, and I eat it.
4. I told my doctor I broke my arm in two places. — He told me to stop going to those places.
5. My wife accused me of being immature. — I told her to get out of my fort.
6. I just got fired from the calendar factory. — All I did was take a day off.
7. The invention of the shovel was groundbreaking. — But the wheelbarrow really took it to the next level.
8. I'm terrified of elevators. — I'm taking steps to avoid them.
9. I used to be a baker, but I couldn't make enough dough. — So I kneaded a new career.
10. My grandfather has the heart of a lion. — And a lifetime ban from the zoo.
11. I have a fear of speed bumps. — But I'm slowly getting over it.
12. RIP boiling water. — You will be mist.
