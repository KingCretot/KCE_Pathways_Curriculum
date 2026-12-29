from figs import *
TITLE = "Academic Diagnostic · Grades 5–6"
SUBJECT = "KCE Diagnostic (Grades 5–6)"
FORM = "https://formspree.io/f/mjyknjjl"
WELCOME = ("<p class=\"lead\">This diagnostic helps KingCretot Experience see where you are in math, reading, grammar and writing, so your lessons start at the right level. "
           "It is not graded.</p>"
           "<p class=\"lead\">Every question has a <b>🔊 Read it to me</b> button. Tap it to hear the question; after a short pause, each answer choice is read while it lights up. "
           "Stories and articles have their own button if you want to hear them.</p>"
           "<p class=\"lead\">It takes about 40 to 50 minutes. There is no timer. Use scratch paper for the math. If you don't know an answer, tap <b>Next</b> and keep going. "
           "The last question asks you to write a short paragraph.</p>")
WELCOME_SAY = ("This diagnostic helps us see where you are in math, reading, grammar and writing, so your lessons start at the right level. "
               "It is not graded. Every question has a read it to me button. Tap it to hear the question. After a short pause, each answer choice is read while it lights up. "
               "It takes about 40 to 50 minutes, and there is no timer. Use scratch paper for the math. If you don't know an answer, tap next and keep going. "
               "Type your first and last name, then tap start.")
PASSAGES = {
 "fair": {"title": "The Volcano That Wouldn't Erupt", "fig": scene_science_fair(),
  "text": "Nia had worked on her science fair volcano for two weeks. She had shaped the clay, painted the sides brown and gray, and practiced her speech in front of the mirror until she knew every word.<br><br>"
          "When the judges reached her table, she poured vinegar into the top and waited for the bubbling “lava.” Nothing happened. A few kids at the next table giggled. Nia's face felt hot.<br><br>"
          "Instead of hiding behind her poster, Nia took a deep breath. “I think I know what went wrong,” she told the judges. “I used too little baking soda, so there wasn't enough to react with the vinegar.” "
          "She added another spoonful, poured again, and this time the foam spilled over the edges.<br><br>"
          "Nia did not win first place. But one judge wrote on her score sheet: “Excellent thinking under pressure.” Nia kept that sheet on her bedroom wall for the rest of the year."},
 "hurricane": {"title": "How a Hurricane Forms", "fig": scene_hurricane(),
  "text": "A hurricane is a huge, spinning storm that forms over warm ocean water. It begins when the sun heats the ocean and water evaporates, rising into the air as warm, moist vapor.<br><br>"
          "As the warm air rises, it cools and forms tall clouds. More air rushes in to take its place, and because the Earth is turning, the moving air begins to spin. "
          "If the water stays warm, the storm keeps pulling in energy and grows stronger. In the center is a calm, clear area called the eye.<br><br>"
          "When a hurricane moves over land, it loses its supply of warm water, so it slowly weakens. Before that happens, though, its strong winds and heavy rain can cause serious damage. "
          "That is why people in Florida pay close attention to weather reports from June through November, the Atlantic hurricane season."},
}
ITEMS = [
 # Math
 dict(sec="Math", q="248 × 36 = ?", say="248 times 36 equals what?", opts=["2,232", "8,828", "8,928", "9,028"], a=2, plain="248 x 36"),
 dict(sec="Math", q="1,584 ÷ 12 = ?", say="1,584 divided by 12 equals what?", opts=["132", "122", "142", "13.2"], a=0, plain="1584 / 12"),
 dict(sec="Math", q="2/3 + 1/4 = ?", say="two thirds plus one fourth equals what?", opts=["3/7", "3/12", "11/12", "1"], a=2, osay=["three sevenths", "three twelfths", "eleven twelfths", "one"], plain="2/3 + 1/4"),
 dict(sec="Math", q="3 1/2 − 1 3/4 = ?", say="three and one half, minus one and three fourths, equals what?", opts=["2 1/4", "1 3/4", "2 3/4", "1 1/4"], a=1, osay=["two and one fourth", "one and three fourths", "two and three fourths", "one and one fourth"], plain="3 1/2 - 1 3/4"),
 dict(sec="Math", q="3/4 × 8 = ?", say="three fourths times 8 equals what?", opts=["3/32", "8 3/4", "24", "6"], a=3, osay=["three thirty-seconds", "eight and three fourths", "twenty-four", "six"], plain="3/4 x 8"),
 dict(sec="Math", q="2/5 × 3/4 = ?", say="two fifths times three fourths equals what?", opts=["3/10", "5/9", "6/9", "8/15"], a=0, osay=["three tenths", "five ninths", "six ninths", "eight fifteenths"], plain="2/5 x 3/4"),
 dict(sec="Math", q="How many thirds are in 6 wholes?<br><b>6 ÷ 1/3 = ?</b>", fig=number_line_thirds("number line from 0 to 6, each whole split into thirds"),
      say="How many thirds are in 6 wholes? 6 divided by one third equals what?", opts=["2", "18", "1/18", "6 1/3"], a=1, osay=["two", "eighteen", "one eighteenth", "six and one third"], plain="6 / (1/3)"),
 dict(sec="Math", q="4.75 + 2.6 = ?", say="4.75 plus 2.6 equals what?", opts=["5.01", "7.35", "6.81", "7.81"], a=1, plain="4.75 + 2.6"),
 dict(sec="Math", q="3.2 × 0.5 = ?", say="3.2 times 0.5 equals what?", opts=["16", "0.16", "1.6", "3.7"], a=2, plain="3.2 x 0.5"),
 dict(sec="Math", q="7.2 ÷ 0.8 = ?", say="7.2 divided by 0.8 equals what?", opts=["0.9", "9", "90", "5.76"], a=1, plain="7.2 / 0.8"),
 dict(sec="Math", q="Which number is the <b>greatest</b>?", say="Which number is the greatest?", opts=["0.605", "0.6", "0.65", "0.56"], a=2, plain="Greatest decimal"),
 dict(sec="Math", q="18 − 3 × (2 + 4) = ?", say="18 minus 3 times, open parenthesis, 2 plus 4, close parenthesis, equals what?", opts=["90", "0", "12", "36"], a=1, plain="18 - 3 x (2 + 4)"),
 dict(sec="Math", q="What is the <b>volume</b> of this box?", fig=box3d(5, 3, 4, "cm", "box 5 cm long, 3 cm wide, 4 cm tall"),
      say="What is the volume of this box? It is 5 centimeters long, 3 centimeters wide, and 4 centimeters tall.", opts=["12 cubic cm", "47 cubic cm", "60 cubic cm", "94 cubic cm"], a=2,
      osay=["12 cubic centimeters", "47 cubic centimeters", "60 cubic centimeters", "94 cubic centimeters"], plain="Volume 5x3x4"),
 dict(sec="Math", q="What are the coordinates of point <b>A</b>?", fig=coord_plane((4, 2), "A", "coordinate grid with point A at x 4, y 2"),
      say="What are the coordinates of point A?", opts=["(2, 4)", "(4, 2)", "(4, 0)", "(0, 2)"], a=1, osay=["two, four", "four, two", "four, zero", "zero, two"], plain="Point A (4,2)"),
 dict(sec="Math", q="A recipe uses 2 cups of flour for every 3 cups of milk. How many cups of milk go with <b>6</b> cups of flour?", opts=["7", "4", "12", "9"], a=3, plain="Ratio 2:3, flour 6"),
 dict(sec="Math", q="28 students are going on a field trip. Each van holds 8 students. How many vans are needed so that everyone can go?", opts=["3", "3.5", "4", "36"], a=2, osay=["3", "3 and a half", "4", "36"], plain="28 students, vans of 8"),
 dict(sec="Math", q="What is the <b>area</b> of this rectangle?", fig=rect_dims("12.5 m", "4 m", "rectangle 12.5 m long and 4 m wide"),
      say="What is the area of this rectangle? It is 12.5 meters long and 4 meters wide.", opts=["16.5 square meters", "33 square meters", "48 square meters", "50 square meters"], a=3, plain="Area 12.5 x 4"),
 dict(sec="Math", q="3.5 kilograms = ___ grams", say="3.5 kilograms equals how many grams?", opts=["35", "350", "3,500", "35,000"], a=2, plain="3.5 kg in g"),
 dict(sec="Math", q="What is 25% of 80?", say="What is 25 percent of 80?", opts=["20", "25", "40", "55"], a=0, plain="25% of 80"),
 # Reading
 dict(sec="Reading", passage="fair", q="How does Nia feel when the volcano does not erupt at first?", opts=["bored", "embarrassed", "proud", "angry at the judges"], a=1, plain="Nia's feeling at first"),
 dict(sec="Reading", passage="fair", q="Which word best describes Nia?", opts=["careless", "shy", "determined", "lucky"], a=2, plain="Character trait"),
 dict(sec="Reading", passage="fair", q="Why did the volcano finally work?", opts=["The judges helped her.", "She added more baking soda.", "She used a new volcano.", "She poured in water instead."], a=1, plain="Why it worked"),
 dict(sec="Reading", passage="fair", q="Why did Nia keep the score sheet on her wall?", opts=["She was proud of how she handled the problem.", "She won first place.", "Her teacher told her to.", "She wanted to remember the giggling kids."], a=0, plain="Why keep score sheet"),
 dict(sec="Reading", passage="fair", q="Which sentence best states the theme of the story?", opts=["Science fairs are too hard.", "Staying calm and solving a problem matters more than winning.", "Always practice your speech in a mirror.", "Volcanoes are dangerous."], a=1, plain="Theme"),
 dict(sec="Reading", passage="hurricane", q="What is the passage <b>mostly</b> about?", say="What is the passage mostly about?", opts=["why Florida is a good place to live", "how hurricanes form and grow", "how to stay safe at the beach", "what clouds are made of"], a=1, plain="Main idea"),
 dict(sec="Reading", passage="hurricane", q="What does <b>evaporates</b> mean as it is used in the passage?", say="What does the word evaporates mean as it is used in the passage?", opts=["freezes into ice", "falls as rain", "turns into a gas and rises", "spins in a circle"], a=2, plain="Meaning of evaporates"),
 dict(sec="Reading", passage="hurricane", q="Why does a hurricane weaken over land?", opts=["The eye closes.", "It loses its supply of warm water.", "The clouds turn into snow.", "The wind stops spinning."], a=1, plain="Why weaken over land"),
 dict(sec="Reading", passage="hurricane", q="How is most of the passage organized?", opts=["cause and effect", "compare and contrast", "problem and solution", "a list of opinions"], a=0, plain="Text structure"),
 dict(sec="Reading", passage="hurricane", q="Why does the author mention Florida's hurricane season in the last paragraph?", say="Why does the author mention Florida's hurricane season in the last paragraph?",
      opts=["to explain why people there watch the weather closely", "to prove hurricanes only happen in Florida", "to describe the eye of the storm", "to tell a story about a family"], a=0, plain="Author's purpose, last paragraph"),
 # Grammar & usage
 dict(sec="Grammar", q="Which sentence is correct?", opts=["The dogs barks at the mail carrier.", "The dog bark at the mail carrier.", "The dogs bark at the mail carrier.", "The dogs is barking at the mail carrier."], a=2, plain="Subject-verb agreement"),
 dict(sec="Grammar", q="Which sentence uses commas correctly?", opts=["We bought apples, bread, and milk.", "We bought, apples bread and milk.", "We bought apples bread, and, milk.", "We, bought apples, bread and milk."], a=0, readOpts=False,
      say="Which sentence uses commas correctly? Read each choice and look at where the commas are.", plain="Commas in a series"),
 dict(sec="Grammar", q="The team lost ___ first game, but ___ ready for the next one.", say="The team lost, blank, first game, but, blank, ready for the next one. Which words fill the blanks?",
      opts=["it's / its", "its / it's", "its / its", "it's / it's"], a=1, readOpts=False, plain="its / it's"),
 dict(sec="Grammar", q="Which word best completes the sentence?<br>We stayed inside ___ it was raining.", say="Which word best completes the sentence? We stayed inside, blank, it was raining.", opts=["because", "but", "or", "unless"], a=0, plain="Conjunction because"),
 dict(sec="Grammar", q="Which sentence keeps the verb tense the same?", opts=["Yesterday I walk to the park and played soccer.", "Yesterday I walked to the park and played soccer.", "Yesterday I walked to the park and play soccer.", "Yesterday I will walk to the park and played soccer."], a=1, plain="Verb tense"),
 dict(sec="Grammar", q="Which is a <b>complete sentence</b>?", say="Which is a complete sentence?", opts=["After the game ended.", "Running down the hall.", "Because she was tired.", "The crowd cheered loudly."], a=3, plain="Complete sentence"),
 # Vocabulary & spelling
 dict(sec="Vocabulary", q="The prefix <b>re-</b> means \"again.\" What does <b>rebuild</b> mean?", say="The prefix r, e, means again. What does rebuild mean?", opts=["build again", "build badly", "not build", "build before"], a=0, plain="rebuild"),
 dict(sec="Vocabulary", q="What does <b>fearless</b> mean?", say="What does fearless mean?", opts=["full of fear", "without fear", "a little afraid", "afraid again"], a=1, plain="fearless"),
 dict(sec="Vocabulary", q="<i>The path was so <b>narrow</b> that we had to walk in a single line.</i><br>What does <b>narrow</b> mean?", say="The path was so narrow that we had to walk in a single line. What does narrow mean?",
      opts=["muddy", "long", "not wide", "steep"], a=2, plain="Context clue narrow"),
 dict(sec="Spelling", q="Which word is spelled correctly?", say="Which word is spelled correctly? Look carefully at each spelling.", opts=["seperate", "separate", "separete", "seprate"], a=1, readOpts=False, plain="separate"),
 dict(sec="Spelling", q="Which word is spelled correctly?", say="Which word is spelled correctly? Look carefully at each spelling.", opts=["neccessary", "necesary", "necessary", "nessesary"], a=2, readOpts=False, plain="necessary"),
 dict(sec="Spelling", q="Which word is spelled correctly?", say="Which word is spelled correctly? Look carefully at each spelling.", opts=["definitely", "definately", "definitly", "defanitely"], a=0, readOpts=False, plain="definitely"),
 # Writing
 dict(sec="Writing", type="write", key="writing_paragraph", q="Write a paragraph of <b>4 to 6 sentences</b>. Tell about an activity you enjoy and explain <b>why</b> you enjoy it. Give at least two reasons and end with a closing sentence.",
      say="Write a paragraph of 4 to 6 sentences. Tell about an activity you enjoy, and explain why you enjoy it. Give at least two reasons, and end with a closing sentence.", plain="Writing: opinion paragraph"),
]
