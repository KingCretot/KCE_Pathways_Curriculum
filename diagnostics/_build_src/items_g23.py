from figs import *
TITLE = "Reading & Math Diagnostic · Grades 2–3"
SUBJECT = "KCE Diagnostic (Grades 2–3)"
FORM = "https://formspree.io/f/mjyknjjl"
WELCOME = ("<p class=\"lead\">Hi! This activity helps KingCretot Experience learn what you already know, so your lessons are just right for you. "
           "It is not a test you pass or fail.</p>"
           "<p class=\"lead\">On every question you will see a big blue <b>🔊 Read it to me</b> button. Tap it and a friendly voice reads the question. "
           "Then she waits a moment and, on most questions, reads each answer while it lights up.</p>"
           "<p class=\"lead\">Some questions have pictures to help you. If a question is too tricky, that is okay. Just tap <b>Next</b>. "
           "There is no timer. Take your time.</p>")
WELCOME_SAY = ("Hi! This activity helps us learn what you already know, so your lessons are just right for you. "
               "It is not a test you pass or fail. On every question you will see a big blue button that says, read it to me. "
               "Tap it, and I will read the question. Then I will wait a moment, and on most questions, I will read each answer while it lights up. "
               "If a question is too tricky, that is okay. Just tap next. There is no timer. Take your time. "
               "First, type your first and last name, then tap start.")
PASSAGES = {
 "seeds": {"title": "Rosa and the Seeds", "fig": scene_seeds(),
  "text": "Rosa planted three seeds in a pot. She put the pot by a sunny window. Every morning, she gave the seeds a little water.<br><br>"
          "After one week, Rosa saw a tiny green sprout! She smiled and called her mom to come and look.<br><br>"
          "“Now we have to wait for the flower,” Mom said. Rosa waited and waited. At last, a bright yellow flower opened."},
 "turtle": {"title": "Sea Turtles", "fig": scene_turtle(),
  "text": "Sea turtles live in the ocean. They have flat flippers that help them swim.<br><br>"
          "A mother sea turtle crawls onto the beach at night. She digs a hole in the sand and lays her eggs there. "
          "When the baby turtles hatch, they crawl out of their eggs and hurry to the water.<br><br>"
          "Many sea turtles lay their eggs on Florida beaches in the summer."},
}
ITEMS = [
 # Phonics & word sounds
 dict(sec="Word Sounds", q="Listen. Which word do you hear?<div class=\"hint\">Tap 🔊 <b>Read it to me</b> to hear the word.</div>", say="Listen. Which word do you hear? chin. ... chin.", opts=["shin", "chin", "thin", "chip"], a=1, readOpts=False, plain="Hear: chin"),
 dict(sec="Word Sounds", q="Listen. Which word do you hear?<div class=\"hint\">Tap 🔊 <b>Read it to me</b> to hear the word.</div>", say="Listen. Which word do you hear? frog. ... frog.", opts=["fog", "fry", "from", "frog"], a=3, readOpts=False, plain="Hear: frog"),
 dict(sec="Word Sounds", q="Which word has the same vowel sound as <b>cake</b>? 🎂", say="Which word has the same vowel sound as cake?", opts=["cat", "rain", "car", "back"], a=1, plain="Same vowel sound as cake"),
 dict(sec="Word Sounds", q="Which word rhymes with <b>boat</b>? ⛵", say="Which word rhymes with boat?", opts=["bat", "boot", "goat", "beet"], a=2, plain="Rhymes with boat"),
 dict(sec="Word Sounds", q="Listen to the word <b>rainbow</b> 🌈. How many syllables (beats) does it have?", say="Listen to the word. rainbow. ... rainbow. How many syllables, or beats, does it have?", opts=["1", "2", "3", "4"], a=1, osay=["one", "two", "three", "four"], plain="Syllables in rainbow"),
 dict(sec="Word Sounds", q="Which word has a long <b>i</b> sound, like <b>kite</b>? 🪁", say="Which word has a long i sound, like kite?", opts=["bike", "sit", "pin", "fish"], a=0, plain="Long i like kite"),
 # Spelling
 dict(sec="Spelling", q="Listen to the word. Which spelling is correct?<div class=\"hint\">Tap 🔊 <b>Read it to me</b> to hear the word.</div>", say="Listen to the word. said. I said hello. ... said. Which spelling is correct?", opts=["sed", "said", "siad", "sayd"], a=1, readOpts=False, plain="Spell: said"),
 dict(sec="Spelling", q="Listen to the word. Which spelling is correct?<div class=\"hint\">Tap 🔊 <b>Read it to me</b> to hear the word.</div>", say="Listen to the word. jump. The frog can jump. ... jump. Which spelling is correct?", opts=["jump", "jumb", "jupm", "gump"], a=0, readOpts=False, plain="Spell: jump"),
 dict(sec="Spelling", q="Listen to the word. Which spelling is correct?<div class=\"hint\">Tap 🔊 <b>Read it to me</b> to hear the word.</div>", say="Listen to the word. friend. My friend sits next to me. ... friend. Which spelling is correct?", opts=["frend", "freind", "frind", "friend"], a=3, readOpts=False, plain="Spell: friend"),
 dict(sec="Spelling", q="Which word means <b>more than one box</b>? 📦📦", say="Which word means more than one box?", opts=["boxs", "boxes", "boxies", "boxxes"], a=1, readOpts=False, plain="More than one box"),
 dict(sec="Spelling", q="Listen to the word. Which spelling is correct?<div class=\"hint\">Tap 🔊 <b>Read it to me</b> to hear the word.</div>", say="Listen to the word. little. A little bug. ... little. Which spelling is correct?", opts=["littel", "litle", "little", "lidle"], a=2, readOpts=False, plain="Spell: little"),
 # Sentences
 dict(sec="Sentences", q="Which one is a <b>complete sentence</b>?", say="Which one is a complete sentence?", opts=["The dog.", "Runs very fast.", "The dog runs fast.", "Fast in the park."], a=2, plain="Complete sentence"),
 dict(sec="Sentences", q="<i>The cat sat on the mat.</i> 🐱<br>Which word is a <b>noun</b> (a naming word)?", say="The cat sat on the mat. Which word is a noun, a naming word?", opts=["The", "cat", "sat", "on"], a=1, plain="Noun in: The cat sat on the mat."),
 dict(sec="Sentences", q="<i>Sam kicks the ball.</i> ⚽<br>Which word is the <b>verb</b> (the action)?", say="Sam kicks the ball. Which word is the verb, the action?", opts=["Sam", "the", "ball", "kicks"], a=3, plain="Verb in: Sam kicks the ball."),
 dict(sec="Sentences", q="Which sentence is written correctly?", say="Which sentence is written correctly? Look at the capital letters and the end marks.", opts=["my dog is big", "My dog is big.", "my Dog is big.", "My dog is big"], a=1, readOpts=False, plain="Capital and period"),
 dict(sec="Sentences", q="Yesterday, I ___ to the store.<br>Which word fits in the blank?", say="Yesterday, I, blank, to the store. Which word fits in the blank?", opts=["go", "goes", "went", "going"], a=2, plain="Yesterday, I ___ to the store."),
 # Reading
 dict(sec="Reading", passage="seeds", q="Where did Rosa put the pot?", opts=["by a sunny window", "under her bed", "outside in the rain", "in the kitchen sink"], a=0, plain="Where did Rosa put the pot?"),
 dict(sec="Reading", passage="seeds", q="What did Rosa do every morning?", opts=["She picked a flower.", "She gave the seeds a little water.", "She called her friend.", "She planted more seeds."], a=1, plain="What did Rosa do every morning?"),
 dict(sec="Reading", passage="seeds", q="How did Rosa feel when she saw the sprout?", opts=["sad", "angry", "sleepy", "happy"], a=3, plain="How did Rosa feel when she saw the sprout?"),
 dict(sec="Reading", passage="seeds", q="What happened at the <b>end</b> of the story?", say="What happened at the end of the story?", opts=["A yellow flower opened.", "The pot fell down.", "Rosa planted three seeds.", "Mom went to the store."], a=0, plain="What happened at the end of the story?"),
 dict(sec="Reading", passage="turtle", q="What is this story <b>mostly</b> about?", say="What is this story mostly about?", opts=["fish in a pond", "sea turtles", "the beach in winter", "how to swim"], a=1, plain="Mostly about"),
 dict(sec="Reading", passage="turtle", q="What helps sea turtles swim?", opts=["their long tails", "their flat flippers", "their big eyes", "their hard shells"], a=1, plain="What helps sea turtles swim?"),
 dict(sec="Reading", passage="turtle", q="Where does a mother sea turtle lay her eggs?", opts=["in a tree", "in the water", "in a hole in the sand", "on a rock"], a=2, plain="Where does a mother sea turtle lay her eggs?"),
 dict(sec="Reading", passage="turtle", q="In the story, what does <b>hatch</b> mean?", say="In the story, what does the word hatch mean?", opts=["go to sleep", "swim far away", "dig in the sand", "come out of an egg"], a=3, plain="Meaning of hatch"),
 # Math
 dict(sec="Math", q="In the number <b>352</b>, what is the value of the <b>5</b>?", say="In the number 352, what is the value of the 5?", opts=["5", "50", "500", "352"], a=1, osay=["five", "fifty", "five hundred", "three hundred fifty-two"], plain="Value of 5 in 352"),
 dict(sec="Math", q="Which number is the <b>greatest</b>?", say="Which number is the greatest?", opts=["289", "298", "892", "829"], a=2, osay=["two hundred eighty-nine", "two hundred ninety-eight", "eight hundred ninety-two", "eight hundred twenty-nine"], plain="Greatest number"),
 dict(sec="Math", q="There are 4 groups. Each group has 3 apples. How many apples are there in all?", fig=emoji_groups(4, 3, "🍎", "4 groups of 3 apples"), opts=["7", "10", "12", "15"], a=2, plain="4 groups of 3 apples"),
 dict(sec="Math", q="47 + 25 = ?", say="47 plus 25 equals what?", opts=["62", "72", "82", "712"], a=1, plain="47 + 25"),
 dict(sec="Math", q="63 − 28 = ?", say="63 minus 28 equals what?", opts=["35", "45", "41", "91"], a=0, plain="63 - 28"),
 dict(sec="Math", q="Count by 5s. What number comes next?<br><b>15, 20, 25, ___</b>", say="Count by fives. What number comes next? 15, 20, 25, blank.", opts=["26", "30", "35", "50"], a=1, plain="15, 20, 25, ___"),
 dict(sec="Math", q="What part of the circle is shaded?", fig=fraction_circle(4, 1, "circle cut into 4 equal parts with 1 part shaded"), opts=["1/2", "1/3", "1/4", "4/1"], a=2, osay=["one half", "one third", "one fourth", "four over one"], plain="Fraction shaded: 1 of 4"),
 dict(sec="Math", q="What time does the clock show?", fig=clock(2, 30, "clock showing 2:30"), opts=["6:10", "2:30", "3:30", "12:30"], a=1, osay=["six ten", "two thirty", "three thirty", "twelve thirty"], plain="Clock 2:30"),
 dict(sec="Math", q="How much money is this?", fig=coins([(10, "dime"), (10, "dime"), (1, "penny"), (1, "penny"), (1, "penny")], "2 dimes and 3 pennies"),
      say="How much money is this? There are 2 dimes and 3 pennies.", opts=["13¢", "23¢", "32¢", "50¢"], a=1, osay=["13 cents", "23 cents", "32 cents", "50 cents"], plain="2 dimes + 3 pennies"),
 dict(sec="Math", q="Liam had 15 stickers. He gave 6 stickers to his sister. How many stickers does Liam have now?", opts=["9", "11", "21", "6"], a=0, plain="15 - 6 stickers"),
 dict(sec="Math", q="Which shape has <b>3</b> sides?", fig=shapes_row("four shapes: A triangle, B square, C circle, D rectangle"), say="Which shape has 3 sides?", opts=["A", "B", "C", "D"], a=0, osay=["shape A", "shape B", "shape C", "shape D"], plain="Shape with 3 sides"),
 dict(sec="Math", q="Look at the graph. Which fruit did the <b>most</b> kids pick?", fig=bar_graph("Our Favorite Fruit", ["apples", "bananas", "grapes"], [5, 3, 7], "bar graph: apples 5, bananas 3, grapes 7"),
      say="Look at the graph. Which fruit did the most kids pick?", opts=["apples", "bananas", "grapes", "They are all the same."], a=2, plain="Graph: most picked"),
 dict(sec="Math", q="How long is the pencil?", fig=ruler_pencil(5, "a pencil above a ruler, reaching the 5 inch mark"), opts=["4 inches", "5 inches", "6 inches", "7 inches"], a=1, plain="Pencil length 5 in"),
 dict(sec="Math", q="There are 2 rows with 6 dots in each row. How many dots are there?<br><b>2 × 6 = ?</b>", fig=dot_array(2, 6, "2 rows of 6 dots"), say="There are 2 rows with 6 dots in each row. How many dots are there? 2 times 6 equals what?", opts=["8", "4", "12", "26"], a=2, plain="2 x 6"),
 # Writing (optional)
 dict(sec="Writing", type="write", key="writing_sentence", q="Write <b>one sentence</b> about something you like to do. Start with a capital letter and end with a period. (If writing is hard today, you may skip this.)",
      say="Write one sentence about something you like to do. Start with a capital letter, and end with a period. If writing is hard today, you may skip this.", plain="Writing: one sentence"),
]
