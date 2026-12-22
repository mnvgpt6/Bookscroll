# Man's Search for Meaning: openers, recaps, quizzes and captions, written for this reader (not text from the book).
# A camp memoir: plain words, no jokes, no quiz on what was done to people, no drawing of anyone suffering.
# add(chapter, words found in just one scene, opener, recap, quiz, title=, art=(drawing, sentence it follows, caption))
E = []
def add(c, pat, hook, recap="", q=None, title="", art=None):
    E.append(dict(c=c, pat=pat, hook=hook, recap=recap, q=q, title=title, art=art))

# Quiet colours for this book, one per chapter
COL = ["#3d4657", "#2f4a5e", "#37424f", "#2f5750", "#4a4560"]

# Scanning mistakes put right. The book's wording is untouched.
FIX = [
    (r"^derstood by", "Let us first ask ourselves what should be understood by"), (r"he is now free\.\"\"", "he is now free.\""),   # the first line is printed in small capitals and was missed
    (r"\b1 (heard|found|could|can|cannot|flirted|teased)\b", r"I \1"), (r"symptorn", "symptom"), (r"insignficant", "insignificant"), (r"\"licentiously", "licentiously"),
    (r"aluminumcolored", "aluminum-colored"), (r"twowheeled", "two-wheeled"), (r"wellaimed", "well-aimed"), (r"prisonercook", "prisoner-cook"), (r"everincreasing", "ever-increasing"),
    (r"selfactualization", "self-actualization"), (r"i\.e\.\.", "i.e.,"), (r"seventy third", "seventy-third"), (r"avoided it\. but", "avoided it, but"), (r"macht mich starker", "macht mich stärker"),
    (r"\( and there", "(and there"), (r"dereflected,''", "dereflected,\""), (r" -(?=[a-zA-Z])", " - "), (r"except his God$", "except his God."),
]

# ---- Preface by Gordon W. Allport ----
add(1, r"Why do you not commit suicide", "One hard question, and a doctor who listens closely to the answer",
    "Allport introduces Frankl: a psychiatrist who lost almost his whole family in the camps, and built a therapy around meaning.", title="The man who wrote this")
add(1, r"autobiographical fragment", "Everything can be taken away except one thing",
    "Allport's summary: to live is to suffer, and to survive is to find meaning in the suffering. No one can hand you that meaning.", title="What this book is about")

# ---- Preface to the 1984 edition ----
add(2, r"nineteen other languages", "He wrote it in nine days, and didn't want his name on it",
    "Frankl wrote the book in nine days in 1945, meaning to publish it without his name, for people close to despair.", title="A book in nine days",
    art=("frPages", r"within nine successive days", "Nine days, in 1945."))
add(2, r"Don't aim at success", "Why he told his students not to aim at success", "",
    ("According to Frankl, how does success come?", ["By making it your target", "As a side effect of serving something bigger", "By copying people who have it"], 1, "He says success, like happiness, can't be chased. It follows when you give yourself to a cause or a person."),
    "Don't aim at success", ("frTarget", r"Don't aim at success", "Aim straight at it, and you miss."))

# ---- Experiences in a Concentration Camp ----
add(3, r"inside story of a concentration camp", "Not the great horrors. The ordinary day.",
    "Frankl sets out to describe everyday camp life as it looked from inside the mind of an ordinary prisoner.", title="The small torments")
add(3, r"fictitious name or profession", "On the list, a person was only a number",
    "Prisoners were numbers on a list. Frankl says plainly that those who came back knew the best had not.", title="Names and numbers")
add(3, r"barbed wire sickness", "Can you study a place while you are locked inside it?",
    "Frankl wrote as prisoner 119,104. He laid railway tracks and dug, and worked as a doctor only in the last weeks.", title="Number 119,104",
    art=("frNumber", r"I was Number 119,104", "In camp, this stood in for his name."))
add(3, r"three phases of the inmate's", "What happens to the mind, in three stages",
    "He sees three phases: shock on arrival, then settling into camp routine, then the time after release. His train reaches Auschwitz.",
    ("What marks the first of the three phases?", ["Shock", "Apathy", "Relief"], 0, "Shock comes first, sometimes even before arrival. Apathy belongs to the second phase, once camp life has set in."),
    "Three phases", ("frPhases", r"three phases of the inmate's", "The book follows these three, in order."))
add(3, r"delusion of reprieve", "Even now, everyone thought it might not be so bad",
    "At the station they clung to small signs of hope. Psychiatry calls this the delusion of reprieve.",
    ("What is the \"delusion of reprieve\"?", ["Forgetting where you are", "Believing you have done something wrong", "Believing, at the last moment, that you'll be spared"], 2, "The name comes from condemned people who feel sure, just before the end, that they will be pardoned."),
    "The delusion of reprieve")
add(3, r"pointed very leisurely", "One finger, pointing left or right",
    "An officer pointed each arrival left or right. That evening they learned it had meant death or work.", title="The first selection")
add(3, r"scientific book", "He tried to keep one thing: his life's work",
    "Everything was taken on the first day. Frankl asked an older prisoner to understand why he had to keep his manuscript.", title="The manuscript",
    art=("frPaper", r"this is the manuscript of a scientific book", "His life's work, in a coat pocket."))
add(3, r"struck out my whole former life", "The moment he let go of his whole former life",
    "Within minutes they had lost clothes, hair and belongings. For Frankl, only his glasses and belt were left.", title="Nothing left but ourselves")
add(3, r"Textbooks tell lies", "Two feelings nobody would expect: grim humor and curiosity",
    "With nothing left to lose, they felt a grim humor, then a cold curiosity that kept some distance from it all.", title="Humor and curiosity")
add(3, r"a man can get used to anything", "The body bore more than the textbooks allowed",
    "They found they could endure far more than they had believed. On his first evening, Frankl promised himself he would not take his own life.", title="What people can get used to")
add(3, r"shave daily, if at all possible", "The advice: shave, stand straight, look fit to work",
    "Friends taught the newcomers how to look fit for work. Shock now gave way to the second phase.",
    ("How does Frankl see an extreme reaction to an extreme situation?", ["As normal", "As a sign of weakness", "As an illness"], 0, "\"An abnormal reaction to an abnormal situation is normal behavior.\" The situation is what's wrong, not the person."),
    "An abnormal situation")
add(3, r"boundless longing for his home", "First he looked away. Weeks later he no longer did.",
    "Longing and disgust were slowly deadened. After some weeks, prisoners could watch suffering unmoved.", title="Feeling goes numb")
add(3, r"hut for typhus patients who ran", "He noticed his own lack of feeling, and it surprised him",
    "In the typhus hut, Frankl watched a man's death and went on with his soup. Only his training made him remember it.", title="The second phase")
add(3, r"very necessary protective shell", "What hurt more than the blow itself",
    "Apathy worked like a shell. What still got through was not pain so much as injustice and insult.",
    ("What does Frankl say apathy did for prisoners?", ["It made them reckless", "It protected them", "It made them sleep"], 1, "He calls it a protective shell. Not feeling was a way of getting through."),
    "A protective shell")
add(3, r"specialist\.", "The one time he answered back",
    "An insult about his life as a doctor made Frankl speak up. A Capo he had listened to helped protect him.", title="Indignation")
add(3, r"dip the ladle right to the bottom", "A few peas from the bottom of the pot",
    "Listening to the Capo's troubles earned Frankl a place in the front row, a little more soup, and once his life.", title="A place in the front row")
add(3, r"fellow prisoner, who threw himself about", "A man was having a nightmare. Frankl decided not to wake him.",
    "Life shrank to staying alive. Prisoners dreamed of bread, cake and warm baths, and no nightmare was worse than waking.", title="What they dreamed about")
add(3, r"exchange recipes and plan the menu", "They planned dinners for a day that might never come",
    "Hunger took over their thoughts. Rations could not sustain them, and they watched their own bodies waste.", title="Hunger")
add(3, r"stroking it with frozen gloveless fingers", "A crust in the pocket, saved until afternoon",
    "Frankl describes the daily struggle over one piece of bread, and the comfort of a saved crust at the worst hour, waking.", title="One piece of bread")
add(3, r"my native town", "The train passed the street where he was born",
    "On the way from Auschwitz, the train went through Vienna. He begged for one look at his street and was refused.", title="Through Vienna",
    art=("frWindow", r"my street!", "His own street, and no place at the window."))
add(3, r"cultural hibernation", "He began rewriting his lost book on scraps of paper",
    "Most interests went to sleep in camp, but not politics or faith. Ill with typhus, Frankl began rebuilding his manuscript.", title="Faith, rumors and scraps of paper",
    art=("frScraps", r"scribbled the key words", "Key words in shorthand, so the book could be written again."))
add(3, r"vae victis", "Why some of the frailest seemed to last longest",
    "People with a rich inner life could withdraw into it. Marching in the dark, a man beside Frankl spoke of their wives.", title="Inner riches")
add(3, r"frank and encouraging look", "In the dark, on the ice, he spoke with his wife",
    "Holding his wife's image in mind, Frankl understood that love is the highest thing a person can aim for.", title="The image of his wife",
    art=("frDawn", r"more luminous than the sun", "Her look was brighter than the sunrise."))
add(3, r"mountains of Salzburg", "They ran outside to see a sunset",
    "The inner life grew stronger: small memories, love, and a new hunger for beauty.", title="How beautiful the world could be",
    art=("frSunset", r"How beautiful the world could be", "Seen from the mud, by men who were exhausted."))
add(3, r"distant farmhouse", "He asked whether any of it had a purpose. Then a light came on.",
    "In a grey dawn a farmhouse window lit up, and he felt his wife was near. In the huts, prisoners even put on shows to forget.", title="A light in the grey",
    art=("frFarm", r"a light was lit in a distant farmhouse", "One window, far away."))
add(3, r"sang Italian arias", "A violin in the night, on his wife's birthday",
    "Songs were paid for in soup. One night a violin played, while his wife was somewhere close and out of reach.", title="Songs for soup")
add(3, r"behavior of gas", "A friend, and a promise: one funny story every day",
    "Humor gave a few seconds of distance. And suffering, great or small, fills the whole mind.",
    ("Why does Frankl say the \"size\" of suffering is relative?", ["Strong people don't feel it", "Great or small, it fills the whole mind", "It fades with time"], 1, "He adds that the reverse is true too: a very small thing can bring the greatest joy."),
    "Humor as a weapon")
add(3, r"Auschwitz was a long way off", "They stood all night in the rain, and were glad",
    "The new camp had no chimney, and that was enough for joy. Even luck had its own scale.", title="No chimney")
add(3, r"kind of balance sheet of pleasures", "Two good moments in many weeks",
    "They were thankful for small mercies. One of the two good moments was a cook who served everyone equally.", title="Small mercies")
add(3, r"illustrated weekly with photographs", "Before you judge, he says, ask what you would have done",
    "Frankl refuses to judge men who favored their friends. He then volunteered as a doctor in a typhus camp, so that dying might have some sense.", title="No one should judge")
add(3, r"simple mathematics, not sacrifice", "Stay in the middle. Don't be noticed.",
    "The camp wore away the sense of being a person. Men hid in the crowd to stay safe.", title="Lost in the crowd")
add(3, r"craved to be alone", "Five minutes alone, looking at the hills",
    "In the rest camp, Frankl found a quiet corner by the fence where he could sit and look out. Then he went back to his patients.", title="Five minutes of solitude",
    art=("frHills", r"distant blue hills", "The hills, framed by the wire."))
add(3, r"playing a childish game", "The list had to be correct. The person didn't matter.",
    "He once sat calmly on a lid that hid three men. To the camp, a life was a number that had to add up.", title="The list")
add(3, r"learned to let fate take its course", "He could have crossed his name off the list",
    "Told he could still get off a transport that might mean death, Frankl chose to go with his friends.", title="Let fate take its course")
add(3, r"Listen, Otto", "He made a friend learn his will by heart",
    "The transport turned out to be real, and leaving saved him. He recalls the old story of the servant who fled to meet Death.", title="Death in Teheran")
add(3, r"broke into an empty hut", "The way out was open. He went back to his patients.",
    "Frankl had a chance to escape. He told his friend he would stay with his patients, and felt a peace he had never known.", title="The decision to stay")
add(3, r"laundry tub which served as a coffin", "The last day in camp, and one more plan to escape",
    "With the camp to be burned by night, the two friends made ready to run.", title="The last day")
add(3, r"International Red Cross in Geneva", "The Red Cross came. It wasn't over yet.",
    "A Red Cross car brought joy. That night trucks came, and by a miscount Frankl and his friend were left behind.", title="Left behind")
add(3, r"white flag floated", "In the morning there was a white flag at the gate",
    "The front reached them and the camp was freed. Those taken by truck the night before had been killed.", title="The white flag",
    art=("frFlag", r"white flag floated in the wind", "Morning, at the camp gate."))
add(3, r"some of the most idyllic hours", "What hunger, exhaustion and shame do to temper",
    "Hunger, no sleep and constant humiliation made everyone irritable. Even Frankl had to hold himself back.", title="Irritability")
add(3, r"last of the human freedoms", "Are we only what our surroundings make us?",
    "Some men gave away their last bread. For Frankl that proves one freedom can't be taken: choosing your attitude.",
    ("What does Frankl call the last of the human freedoms?", ["Choosing where you live", "Choosing what you remember", "Choosing your attitude to what happens"], 2, "Everything else can be taken away. How you meet your circumstances stays yours."),
    "The last freedom", ("frChoice", r"last of the human freedoms", "The walls stay put. Which way you face is yours."))
add(3, r"not to be worthy of my sufferings", "If life has meaning, he says, suffering must have one too",
    "Meaning can come from work, from beauty, and also from the way a person bears what can't be changed.", title="Worthy of suffering")
add(3, r"branch of a chestnut tree", "She could see one branch from her window",
    "A young woman who knew she was dying told him the tree was her friend, and that it spoke to her of life.", title="The chestnut tree",
    art=("frBranch", r"two blossoms", "One branch, two blossoms."))
add(3, r"provisional existence of unknown limit", "The worst part was not knowing when it would end",
    "With no end in sight, people could not live for the future. A day felt endless, yet a week seemed short.",
    ("Why was an unknown release date so damaging?", ["People could no longer live toward a goal", "People stopped following orders", "People counted the days too often"], 0, "Without an end in view there was nothing to aim at. Frankl calls it a provisional existence of unknown limit."),
    "No end in sight", ("frFinis", r"The latin word finis has two meanings", "Lose sight of one, and you lose the other."))
add(3, r"marching at his own funeral", "It was easy to live only in the past",
    "Some closed their eyes and lived in memory. Frankl thinks they missed a hard but real chance to grow.", title="Living in the past")
add(3, r"warm and pleasant lecture room", "He imagined giving a lecture about all this, years later",
    "In pain on the march, Frankl pictured himself lecturing on the camp. Seen from there, the pain loosened its hold.", title="The lecture",
    art=("frLecture", r"standing on the platform", "A warm room, some time in the future."))
add(3, r"March thirtieth", "A man dreamed the exact date he would be free",
    "A fellow prisoner put all his hope in one date. When it passed without freedom, he died.", title="A dream with a date")
add(3, r"what life expected from us", "Turn the question around",
    "Lost hope could be deadly. Frankl's answer: stop asking what you expect from life, and ask what life expects from you.",
    ("Which question does Frankl say prisoners needed to ask?", ["What do I still expect from life?", "What does life expect from me?", "Why did this happen to me?"], 1, "Life asks the questions. We answer by what we do, not by talk."),
    "What life expects from us", ("frWhy", r"He who has a why to live for", "A why can hold up almost any how."))
add(3, r"Wie viel ist aufzuleiden", "There is no single meaning of life",
    "Meaning differs from person to person and hour to hour. Sometimes the task is to bear what can't be avoided, and tears are nothing to be ashamed of.", title="A task of your own")
add(3, r"two cases of would-be suicide", "Someone was waiting. Something was unfinished.",
    "Two men had given up. One had a child abroad, the other a set of books only he could finish.", title="What only you can do")
add(3, r"semistarved prisoner had broken into", "The light went out, and they asked him to speak",
    "After a day without food, the hut was in despair. Cold and tired himself, Frankl began to talk.", title="A bad day")
add(3, r"Was Du erlebst", "What he told them in the dark",
    "He spoke of the future no one can know, of a past no one can take away, and of meaning that lasts to the end.", title="Talking in the dark")
add(3, r"electric bulb flared up", "The light came back on",
    "His words reached them. He then turns to the guards, and how people could do such things.", title="When the light came back",
    art=("frLamp", r"electric bulb flared up", "They came over to thank him."))
add(3, r"two races of men", "He found decent people where you wouldn't look",
    "Some guards were cruel, most were numb, and a few were kind. Knowing someone's group tells you almost nothing about them.",
    ("What does Frankl mean by \"two races of men\"?", ["Guards and prisoners", "The strong and the weak", "Decent people and indecent people"], 2, "He says both kinds turn up in every group, so no group is wholly one or the other."),
    "Two kinds of people", ("frLine", r"penetrate into all groups", "Both kinds, in every group."))
add(3, r"were you pleased today", "They were free, and felt nothing",
    "They walked out through the gates and couldn't take it in. The ability to feel glad had to be learned again.", title="Free")
add(3, r"larks' jubilation", "A field, an open sky, and his new life began",
    "First the body recovered, then speech, then feeling. Alone in a meadow, Frankl knelt, and began to be human again.", title="The meadow",
    art=("frLark", r"Larks rose to the sky", "Nothing but earth, sky and larks."))
add(3, r"stalks of oats", "Does being wronged give you the right to do wrong?",
    "Sudden release had its own dangers. Some men felt entitled to do harm, and many came home to empty phrases.", title="After the pressure lifts")
add(3, r"experience of disillusionment", "The door he had dreamed of, and no one behind it", "",
    title="Coming home")

# ---- Logotherapy in a Nutshell ----
add(4, r"twenty volumes in German", "Can you explain a whole therapy in one sentence?",
    "Logotherapy looks to the future, and to meaning. Logos is Greek for meaning.",
    ("What does Frankl say drives people most?", ["Pleasure", "Meaning", "Power"], 1, "Freud stressed the will to pleasure and Adler the will to power. Frankl puts the will to meaning first."),
    "Therapy through meaning", ("frLogos", r"will to meaning in contrast to the pleasure principle", "Three doctors from Vienna, three answers."))
add(4, r"public-opinion poll", "Money or meaning? Nearly 8,000 students answered",
    "The search for meaning is real, not a cover for something else. Most students surveyed put purpose first.",
    ("In the student survey, what did 78 percent name as their first goal?", ["Making a lot of money", "Being well known", "Finding a purpose and meaning"], 2, "Only 16 percent checked making a lot of money as very important."),
    art=("frPoll", r"Asked what they considered", "What mattered to 7,948 students."))
add(4, r"three ways: to refer to", "What happens when the search for meaning gets stuck?",
    "When the will to meaning is blocked, Frankl speaks of existential frustration. It can lead to its own kind of neurosis.")
add(4, r"high-ranking American diplomat", "Five years of analysis, and he only needed a new job",
    "A diplomat was told his trouble was his father. It was his job. Worrying about meaning is distress, not disease.",
    ("How does Frankl see despair over whether life is worthwhile?", ["As distress, but not a mental disease", "As a sign of a hidden illness", "As something to calm with drugs"], 0, "He says the doctor's task is to guide the person through it, not to bury it under tranquilizers."))
add(4, r"decrepit arch", "Peace of mind may not be what you need",
    "A healthy mind needs some tension, between what you are and what you could become.",
    ("How do architects strengthen a weak arch, in Frankl's example?", ["They take weight off it", "They put more load on it", "They rebuild it"], 1, "The load presses the parts together. In the same way, a worthwhile goal can steady a person."),
    art=("frArch", r"decrepit arch", "Add load, and the stones hold tighter."))
add(4, r"Sunday neurosis", "Why some people feel low on Sundays",
    "Without instinct or tradition to guide them, many feel empty inside. It often shows up as boredom.",
    ("How does the existential vacuum mainly show itself?", ["As boredom", "As anger", "As tiredness"], 0, "That's why it shows on Sundays, when the busy week stops and the emptiness is noticed."),
    art=("frSunday", r"Sunday neurosis", "The rush stops, and the gap shows."))
add(4, r"chess champion", "What's the best move in the world?",
    "There's no general meaning of life, only yours, now. And life is the one asking the question.",
    ("Why does Frankl bring up chess?", ["Life is a contest", "Good players plan ahead", "The best move depends on the game you're in"], 2, "In the same way, meaning depends on the person and the moment."),
    art=("frChess", r"best or even a good move", "It depends on the game in front of you."))
add(4, r"eye specialist rather than", "Imagine you're living this day for the second time",
    "Frankl names three ways to find meaning: doing something, experiencing something or someone, and the stand you take toward suffering you can't avoid.",
    ("What is a logotherapist more like?", ["A painter, showing you their view", "An eye doctor, helping you see for yourself", "A judge, telling you what's right"], 1, "The therapist widens what you can see. The choice stays yours."),
    art=("frEye", r"eye specialist rather than that of a painter", "Not a picture of the world. A clearer view of it."))
add(4, r"innermost core of his personality", "Love sees what a person could still become",
    "Love lets you see another person fully, and helps them become what they could be.")
add(4, r"elderly general practitioner", "He couldn't get over his wife's death. Frankl asked one question.",
    "When you can't change a situation, you can still change how you stand toward it. But suffering you can avoid should be removed.",
    ("What does Frankl say about suffering that could be avoided?", ["Bear it bravely", "Remove its cause", "Look for its meaning"], 1, "Suffering isn't needed to find meaning. Putting up with it when you needn't, he says, isn't heroic."))
add(4, r"Shema Yisrael\. How should", "In a dead man's coat, he found a single page",
    "He had lost his manuscript, and found a page of prayer. He asked whether the suffering had a meaning, not only whether he would survive.",
    art=("frPage", r"one single page torn out", "One page, where a whole book had been."))
add(4, r"pastor, priest or rabbi", "People used to ask a priest. Now they ask a doctor.",
    "Patients now bring psychiatrists human questions, not only symptoms.")
add(4, r"Kurt Kocourek", "Picture yourself at eighty, looking back",
    "A grieving mother looked back on her life as if from its end, and saw it had been full of meaning.")
add(4, r"sent me the measles", "What if there's a meaning we aren't able to grasp?",
    "Frankl calls it the super-meaning: a meaning beyond what reason can take in.",
    ("What does \"super-meaning\" refer to?", ["A meaning beyond our power to understand", "The most important goal you have", "A meaning everyone agrees on"], 0, "We aren't asked to bear a life without meaning, he says, only to accept that we can't fully grasp it."))
add(4, r"stubble field of transitoriness", "Is the past gone, or is it safe?",
    "Whatever you have done and lived is stored in the past, where nothing can take it away.",
    ("In Frankl's picture, what does the active person do with each calendar page?", ["Watches the pile shrink", "Throws it away", "Writes on it and keeps it"], 2, "The pessimist only sees the calendar getting thinner. The other keeps a growing record of a life lived."),
    art=("frCalendar", r"removes each successive leaf", "Each day used, noted and kept."))
add(4, r"fear is mother of the event", "Being afraid of blushing makes you blush",
    "Fear can bring on the very thing you fear. Trying too hard can block the very thing you want.",
    ("What does anticipatory anxiety do?", ["It warns you in time", "It brings about what you fear", "It fades by itself"], 1, "Expect to blush and you're more likely to. Frankl says the fear is mother of the event."),
    art=("frLoop", r"produces precisely that of which", "Each one feeds the next."))
add(4, r"what a good scribbler I am", "Afraid of sweating? Try to sweat ten quarts.",
    "Paradoxical intention: for a moment, wish for what you fear. The fear loses its grip.",
    ("What is paradoxical intention?", ["Avoiding whatever scares you", "Trying hard to stay calm", "Wishing for the very thing you fear"], 2, "It turns the fear around, often with some humor, and that breaks the circle."),
    art=("frScrawl", r"tried to scrawl but simply could not", "He tried to scrawl, and couldn't."))
add(4, r"hooked a ride on a streetcar", "Can't sleep? Try to stay awake.",
    "The same method helped with stuttering, a washing compulsion and sleeplessness.",
    art=("frSleep", r"stay awake as long as possible", "Stop chasing sleep, and let it come."))
add(4, r"no panacea", "Why fighting a thought can make it stronger",
    "Paradoxical intention isn't a cure for everything, but it can cut the circle of symptom and fear. In the end, what heals is looking beyond yourself.",
    ("What happens when a patient fights an obsessive thought?", ["It fades", "It gets stronger", "It turns into another thought"], 1, "Pressure brings counterpressure. Treating it with irony takes its power away."))
add(4, r"nothingbutness", "Are people \"nothing but\" their biology and their past?",
    "We aren't free from conditions, but we are free to take a stand toward them. Frankl says so as a survivor of four camps.",
    ("What kind of freedom does Frankl say we have?", ["Freedom from all conditions", "Freedom to take a stand toward conditions", "No real freedom"], 1, "Our freedom has limits, but how we face those limits is still up to us."))
add(4, r"mass murderer of Steinhof", "Can anyone say for certain what a person will do next?",
    "People can always change, so no one can be fully predicted. And freedom needs responsibility beside it.",
    ("What did Frankl suggest building on the West Coast?", ["A Statue of Responsibility", "A second Statue of Liberty", "A Statue of Hope"], 0, "Freedom, he says, is only half of the truth. Responsibility is the other half."),
    art=("frStatues", r"Statue of Responsibility on the West Coast", "Freedom is only half of it."))
add(4, r"psychiatric credo\. Without", "Behind every illness, there is still a person", "",
    ("What does Frankl say decides who a person becomes?", ["Their conditions", "Their luck", "Their decisions"], 2, "He had seen people in the same camps behave very differently. Both possibilities are in everyone."))

# ---- Postscript 1984: The Case for a Tragic Optimism ----
add(5, r"question, How is it possible", "Can you say yes to life, knowing about pain, guilt and death?",
    "Tragic optimism means staying hopeful in spite of pain, guilt and death, by making the best of each. It can't be ordered. It needs a reason.",
    ("What is tragic optimism?", ["Believing nothing bad will happen", "Staying hopeful in spite of pain, guilt and death", "Hiding your sadness from others"], 1, "It looks straight at the hard parts of life, and still makes the best of them."),
    "Tragic optimism", ("frTriad", r"turning suffering into a human achievement", "What each one can be turned into."))
add(5, r"urging him, or having him urge himself", "You can't laugh on command. You can't be happy on command either.",
    "Happiness needs a reason, just as laughter does. Without meaning, people reach for quick pleasure, and Frankl sees many who feel that lack.",
    ("Why does Frankl bring up saying \"cheese\" for a photo?", ["Forced happiness doesn't work", "Smiling lifts your mood", "Photos hide the truth"], 0, "Smile on command and the smile is frozen. Give someone a reason, and it comes by itself."),
    "A reason to be happy")
add(5, r"unemployment neurosis", "Enough to live by, but nothing to live for",
    "Out-of-work young people felt better once they had something meaningful to do, even unpaid. Feeling that life is empty is human, not an illness.",
    ("What helped the young unemployed patients?", ["Being told to cheer up", "Resting more", "Meaningful unpaid work"], 2, "They were just as poor and just as hungry, but the depression lifted. Being without a job had felt like being useless."),
    "Without work")
add(5, r"thousands upon thousands of individual pictures", "You can't know what a film means until its last scene",
    "Meaning can hold a person to life, and a shared task can end hostility. Life's full meaning, like a film's, may only show at the end.",
    ("What does Frankl say we should look for first?", ["The meaning of each situation as it comes", "The meaning of life as a whole", "What life means to other people"], 0, "A film is made of single pictures. You can't understand the whole without taking in each one."),
    "One picture at a time", ("frFilm", r"consider a movie", "Each picture counts toward the whole."))
add(5, r"Wertheimer's theory", "Finding meaning is seeing what can be done",
    "Meaning is down to earth: noticing what could be done in this situation. Conscience points the way.",
    ("In plain words, what is finding meaning?", ["Having a sudden vision", "Working out a theory of life", "Seeing what can be done about a situation"], 2, "Frankl calls it becoming aware of a possibility against the background of reality."),
    "What can be done")
add(5, r"three main avenues", "\"I broke my neck, it didn't break me\"",
    "There are three roads to meaning: work, love, and rising above what can't be changed. Jerry Long, paralyzed at 17, took the third.",
    title="Three roads to meaning", art=("frRoads", r"there are three main avenues", "Three ways to the same place."))
add(5, r"suffering is indispensable", "Do you have to suffer to find meaning? No.",
    "If you can change what hurts, change it. If you can't, you can still choose your attitude. And people who did wrong can still change.",
    ("What comes first, if you can do it?", ["Accepting the suffering", "Changing the situation that causes it", "Explaining why it happened"], 1, "Changing the situation has priority. Bearing it well is for when it truly can't be changed."),
    "Pain and guilt")
add(5, r"knives in her kitchen", "Why he thought the old should be envied",
    "Frankl rejects collective guilt. Every moment passes, but what you have done and loved is stored safely in the past.",
    ("Why does Frankl say young people should envy the old?", ["They have fewer worries", "They have more free time", "Their past is full, and no one can take it away"], 2, "The young have possibilities. The old have realities: work done, love given, hard times borne."),
    "The full granary", ("frBarn", r"full granaries of the past", "The field looks empty. The harvest is safe inside."))
add(5, r"unconditional value of each and every person", "Being valuable is not the same as being useful",
    "Every person keeps their dignity, useful or not. Frankl warns where it leads when people forget the difference.",
    title="Dignity, not usefulness")
add(5, r"sheep in wolf's clothing", "The last page, and what it asks of you",
    title="Passing the torch", art=("frTorch", r"passing the torch", "Not followers. People who carry it further."))
