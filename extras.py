# Hooks, recaps and quizzes, written for this reader (not text from the book).
# Each entry finds its scene with: chapter number, start of the heading, and a pattern the scene must contain.
# q = (question, [options], index of the right option, explanation)

E = []
def add(c, title, pat, hook, recap="", q=None):
    E.append(dict(c=c, title=title, pat=pat, hook=hook, recap=recap, q=q))

# ---- Chapter 1: Introduction ----
add(1, "Opening", "crayon box", "The crayon box is full of candles. A 3-year-old swears he knew that all along.",
    "Children say puzzling things, like a 3-year-old insisting he always knew the crayon box held candles. Theories try to turn moments like that into a story.")
add(1, "What Is a Theory", "axioms", "\"It's just a theory.\" What would a perfect one look like?",
    "An ideal theory is a tidy web of linked statements explaining what we can't see. Real theories rarely get that far.")
add(1, "What Is a Theory", "parsimonious", "How do you tell a good theory from a bad one?",
    "Good theories are consistent, testable and simple. No developmental theory fully gets there, but they still tell us where to look.",
    ("Calling a theory parsimonious means it...", ["Covers everything", "Uses as few assumptions as it can", "Has been proven"], 1,
     "Parsimony is thrift: explain a lot with a little."))
add(1, "What Is a Theory", "Jupiter", "Radio signals from Jupiter were heard for years. Everyone ignored them.",
    "Facts don't simply present themselves. What scientists already believe shapes what they notice, and what they miss.",
    ("What is the Jupiter story there to show?", ["Equipment was poor", "We overlook what we aren't looking for", "Astronomy is harder than psychology"], 1,
     "Assumptions make some facts easy to see and others easy to miss."))
add(1, "What Is a Theory", "Tolman", "A famous scientist admits his own system might not hold up. He keeps going anyway.",
    "Culture, gender and personality all leave marks on science. Tolman openly doubted his own system, and worked on it anyway.")
add(1, "What Is a Developmental", "change over time", "Studying children doesn't make you a developmental psychologist. So what does?",
    "A developmental theory is about change: what came before, what comes next, and how one becomes the other.",
    ("What makes a theory developmental?", ["It studies children", "It focuses on change over time", "It uses experiments"], 1,
     "You can study 6-year-olds all day without saying anything about development."))
add(1, "Organizing Information", "heap of stones", "When is a pile of facts not knowledge?",
    "Facts need a theory the way stones need a blueprint. Otherwise you just have a heap.")
add(1, "Guiding Research", "22-year", "One study of aggression ran for 22 years. The data stayed put, but its meaning kept changing.",
    "Theories send researchers looking for new things, and make them see old data in a new way.")
add(1, "What Is the Basic Nature", "mechanistic", "Are you a machine, a living system, or a thread in a tapestry? First up: the machine.",
    "In the mechanistic view, people are like machines: passive until something sets them in motion.")
add(1, "What Is the Basic Nature", "tapestry", "What if you can't understand a person without the whole tapestry around them?",
    "Organismic thinkers see children actively building knowledge. Contextualists say behavior only makes sense within its time and place.",
    ("Which worldview uses the tapestry as its image?", ["Mechanistic", "Organismic", "Contextual"], 2,
     "Machine, living system, tapestry: three pictures of what a person is."))
add(1, "Is Development Qualitative", "butterfly", "Does a child grow like a tree getting taller, or a caterpillar becoming a butterfly?",
    "Some change is more of the same, and some is a new kind of thing. Caterpillar to butterfly is the second sort.",
    ("A child goes from recalling three objects to recalling seven. Taken alone, that change is...", ["Quantitative", "Qualitative", "Not development"], 0,
     "It is a change in amount. A new way of remembering would be a change in kind."))
add(1, "Is Development Qualitative", "once per month", "Baby's first step looks sudden. Watch every day and it isn't.",
    "Whether change looks sudden or gradual can depend on how often you look.",
    ("Why can walking seem to appear overnight?", ["Babies hide it", "We check too rarely to see the gradual build-up", "It really is instant"], 1,
     "Daily observation shows the skill strengthening bit by bit."))
add(1, "How Do Nature", "blank slate", "Were you born with ideas, or were you a blank slate? The fight is ancient.",
    "Nature versus nurture goes back to ancient Greece. Psychology has since moved past asking simply which one wins.")
add(1, "How Do Nature", "library of books", "Your DNA is a library. Who decides which books get read?",
    "Genes are like books on a shelf: they do something only when they are read. Experience helps decide which ones are.",
    ("In the library picture of DNA, what does experience do?", ["Writes new books", "Affects which books get read", "Burns the library"], 1,
     "The same genes can have different effects, depending on what triggers them."))
add(1, "How Do Nature", "pruning", "Your baby brain built far too many connections. Then it started cutting.",
    "Young brains overbuild connections, then prune the ones experience doesn't use. Unused areas can take on other jobs.",
    ("In deaf children, what can happen to brain areas that usually process sound?", ["They shut down", "They take on visual processing", "They stay empty"], 1,
     "An area without its expected input can be put to other uses."))

# ---- Chapter 2: Piaget ----
add(2, "Opening", "celluloid duck", "A toy duck slips behind a fold in the sheet. Why does the baby stop looking for it?",
    "A baby lost interest in a duck the moment it vanished, and a 6-year-old explained why the moon wears out. Piaget built a theory from moments like these.")
add(2, "Biographical", "sparrow", "His first article came out when he was 10. It was about a sparrow.",
    "Piaget was a boy naturalist: mollusks, fossils, and an article on a partly albino sparrow. A museum offered him a job before he had finished school.",
    ("Why did young Piaget turn down a museum job?", ["He disliked mollusks", "He hadn't finished secondary school", "He had moved to Paris"], 1,
     "The offer came sight unseen, on the strength of his mollusk papers."))
add(2, "Biographical", "correct and incorrect answers", "He was hired to score children's tests. The wrong answers turned out to be the good part.",
    "While standardizing reasoning tests in Paris, Piaget got hooked on why children gave wrong answers. That question became his career.",
    ("What grabbed Piaget while he was testing children in Paris?", ["How fast they answered", "The reasoning behind their answers", "Differences between schools"], 1,
     "He asked children to explain right and wrong answers, and the explanations were the discovery."))
add(2, "Genetic Epistemology", "experimental epistemologist", "How do you come to know anything at all? Piaget thought babies could answer that.",
    "For Piaget, knowledge is something you do, not something you store. Children build it by acting on the world.",
    ("In Piaget's view, knowledge is best described as...", ["A storehouse you fill up", "A process of acting on the world", "Something you are born with"], 1,
     "Knower and known shape each other, so knowledge is a process rather than a state."))
add(2, "Stage Approach", "boldest", "The most argued-about idea in the whole theory starts here.",
    "Piaget's boldest claim is that thinking develops in stages, each with its own underlying structure.")
add(2, "Stage 1: Modification", "suckables", "Day one: you are a bundle of reflexes. What do you do with them?",
    "Newborns start with reflexes, then stretch and sort them. Sucking soon covers nipples, blankets and crib bars.")
add(2, "Stage 2: Primary", "centered on or around", "A baby does something by accident, likes it, and does it again.",
    "Babies began repeating actions that felt good, mostly involving their own bodies. Piaget called these primary circular reactions.",
    ("What makes a circular reaction \"primary\"?", ["It centers on the baby's own body", "It happens first each day", "It needs a parent's help"], 0,
     "Thumb sucking is the classic case. Later reactions turn outward, toward objects."))
add(2, "Stage 4: Coordination", "matchbox", "Laurent wants the matchbox. His father's hand is in the way.",
    "Laurent learned to knock a hand aside to reach a matchbox: one action as the means, another as the end.",
    ("Laurent hits his father's hand, then grabs the box. What is new here?", ["He is using a means to reach an end", "He is angry", "He understands ownership"], 0,
     "Two schemes are now coordinated toward a goal."))
add(2, "Stage 5: Tertiary", "infant scientists", "Dropping food off the high chair, again and again? That's research.",
    "Around a year old, babies run experiments. Laurent dropped objects from different positions just to see what would happen.",
    ("Laurent keeps dropping things from new positions. Why?", ["To get attention", "To see how the change affects the result", "His grip is weak"], 1,
     "He varies the action on purpose, like a small experiment."))
add(2, "Stage 6: Invention", "opens and shuts her mouth", "Lucienne can't get the chain out of the box. So she opens her mouth.",
    "Lucienne opened and closed her mouth while working out how to widen a matchbox. Thought was moving from the hands into the head.",
    ("Why did Lucienne open and shut her mouth at the matchbox?", ["She wanted to eat the chain", "She was copying her father", "She was acting out making the opening bigger"], 2,
     "Her mouth stood in for an idea she couldn't yet picture fully."))
add(2, "Concept of Object Permanence", "parrot", "She watches you hide it on the right. She looks on the left.",
    "Object permanence arrives in steps. For a while, babies search where a thing used to be, even after watching it move.",
    ("A baby sees a toy move to a new hiding place but searches the old one. This is the...", ["Conservation error", "A-not-B error", "Naming error"], 1,
     "Piaget's reading: part of what the object is, to her, is where it was found before."))
add(2, "Characteristics of the Period", "poker face", "Why 5-year-olds are terrible at poker.",
    "Preoperational children struggle to take another point of view. Piaget called that egocentrism, and he didn't mean selfishness.",
    ("In Piaget's sense, an egocentric child is...", ["Selfish", "Not yet able to take another's viewpoint", "Overconfident"], 1,
     "Think of the child asking about a picture while the listener can only see the back of the book."))
add(2, "Characteristics of the Period", "centration", "Pour the juice into a taller glass. Suddenly there's \"more\".",
    "Young children lock on to one feature, such as height, and miss the rest. So a taller glass seems to hold more.",
    ("A child says the tall, thin glass has more water. What is she ignoring?", ["The color", "The width", "The temperature"], 1,
     "Fixing on one feature while missing others is centration."))
add(2, "Characteristics of the Period", "great thaw", "Does a Halloween mask turn you into a witch?",
    "Thinking began to loosen: children grasp that a thing can look different and still be the same thing.",
    ("\"It looks different, but it's the same water.\" Which idea is that?", ["Identity", "Egocentrism", "Centration"], 0,
     "Identity is one of the steps toward full mental reversibility."))
add(2, "Characteristics of the Period", "15 cups", "Who is naughtier: the boy who broke 15 cups helping, or the one who broke 1 stealing?",
    "Young children judge by damage, not intention. Fifteen cups broken while helping counts as worse than one broken while stealing.",
    ("Who does a preoperational child call guiltier?", ["The boy who broke 15 cups while helping", "The boy who broke 1 cup while stealing", "Neither"], 0,
     "The visible damage outweighs the invisible intention."))
add(2, "Concrete Operational", "nonconserver", "Ask the same child twice, years apart. Both times, you'll look silly for asking.",
    "Conservers know that pouring water doesn't change how much there is. For Piaget, that showed real mental operations at work.",
    ("Which ability did Piaget think conservation depends on most?", ["A bigger vocabulary", "Mental reversibility", "Better eyesight"], 1,
     "If you can mentally pour the water back, the amount must be the same."))
add(2, "Concrete Operational", "necklace", "17 brown beads, 3 white. Are there more brown beads, or more wooden ones?",
    "Seeing that a bead can be both brown and wooden takes class inclusion: a part nested inside a whole.")
add(2, "Concrete Operational", "Genevan", "\"I'm already Swiss. I can't also be Genevan.\"",
    "Nine-year-old Pierre drew Geneva inside Switzerland, yet insisted he couldn't belong to both. New logic reaches social life slowly.",
    ("Pierre draws Geneva inside Switzerland but says he can't be both. What does this show?", ["He can't draw maps", "A skill can work in one area before another", "He dislikes Geneva"], 1,
     "He has the nested idea on paper, but is still working it into how he sees people."))
add(2, "Formal Operational", "pendulum", "What makes a pendulum swing faster? Most people test it the wrong way.",
    "Adolescents can test one factor at a time. Younger children mix several and draw the wrong conclusion.",
    ("What does a formal thinker do differently with the pendulum?", ["Pushes harder", "Changes one factor and holds the rest constant", "Guesses sooner"], 1,
     "The answer is string length, but what Piaget cared about was the method."))
add(2, "Memory", "10 sticks", "Six months later, their memory had got better. Nobody showed them the sticks again.",
    "Children redrew a set of sticks more accurately six months on. Piaget's point: memory is rebuilt from what you now understand.",
    ("Why did the children's stick drawings improve after six months?", ["They practiced", "They saw the sticks again", "Their understanding had developed"], 2,
     "In Piaget's account, memory is active understanding, not a stored photo."))
add(2, "Cognitive Adaptation", "newspaper", "A baby meets a newspaper for the first time. Chaos follows, and so does learning.",
    "We fit new things into what we know, and stretch what we know when they don't fit. It only works if the leap is small.",
    ("Changing your existing ideas to fit something new is called...", ["Assimilation", "Accommodation", "Centration"], 1,
     "Assimilation fits the world to you. Accommodation fits you to the world."))
add(2, "Cognitive Equilibration", "disequilibrium", "Feeling confused? Piaget would say that's the engine running.",
    "Being thrown off balance pushes thinking to a better balance. Piaget called this equilibration.")
add(2, "Nature Versus Nurture", "four-factor", "Nature or nurture? Piaget's formula has four parts.",
    "Piaget's formula: maturation, physical experience, social experience, and equilibration to tie them together.")
add(2, "Inadequate Account of Mechanisms", "described than explained", "He showed what changes. Did he ever explain how?",
    "Critics say Piaget described development better than he explained it. Noticing a contradiction doesn't tell you how to fix it.",
    ("What is the main complaint here?", ["He studied too few topics", "He described change better than he explained it", "He ignored infants"], 1,
     "Assimilation and accommodation give a framework, not a step-by-step account."))
add(2, "Underestimation", "miracle baby", "At 4 months, babies act surprised when a screen passes through a box. Piaget said they shouldn't.",
    "When tests rely on surprise instead of searching or talking, babies seem to know more than Piaget thought.",
    ("How did later studies find knowledge Piaget missed?", ["Longer interviews", "Less demanding measures, such as surprise", "Older children"], 1,
     "Searching and explaining are hard in themselves, so a child can know more than those tests reveal."))
add(2, "Piaget’s Own Modifications", "revisionists", "One of the biggest critics of Piaget's theory was Piaget.",
    "Late in life, Piaget played down stages and saw development as more of a spiral, with longer transitions.")
add(2, "Robbie Case", "executive processing space", "What if kids don't need better logic, just more room to think?",
    "Case argued that growth comes from working memory. As skills become automatic, they free up space for new ones.",
    ("For Case, why does practice help thinking grow?", ["It frees up mental space", "It makes children obedient", "It replaces maturation"], 0,
     "Once counting is automatic, there is room to count and remember together."))
add(2, "Robbie Case", "juiciness", "Which mix is juicier: 4 juice and 4 water, or 3 juice and 2 water?",
    "Judging which mix is juicier changes with age: from how it looks, to counting juice, to comparing juice and water.")
add(2, "Kurt Fischer", "dynamic structuralism", "You can be brilliant at 10am and hopeless at 10pm. Fischer says that's the data.",
    "Fischer treats ups and downs in ability as the thing to explain. What you can do depends on context and support.")

# ---- Other chapters: hooks for Discover ----
add(3, "Case Study", "phobia|Phobia", "A five-year-old fears horses. Freud handled the case by mail.")
add(3, "Ego", "blank", "Your mind goes blank right before the important part. Freud had a theory about that.")
add(3, "Stage 5: Identity", "dentity", "Who are you? Erikson gave that question its own stage of life.")
add(4, "Zone of Proximal", "proximal", "Forget what you can do. What can you almost do?")
add(4, "Private Speech", "rivate speech", "Why do children talk themselves through hard things out loud?")
add(5, "Opening", "Sock him", "Preschoolers watched an adult beat up a doll. Then they were left alone with it.")
add(5, "Self-Efficacy", "fficacy", "Believing you can do it changes what you do. Here's the research behind that.")
add(6, "Strategies", "rehears", "Nobody told you to repeat that phone number in your head. When did you start?")
add(7, "Learning Predispositions", "imprinting", "Some young animals bond with whatever they follow first.")
add(7, "The Developmental Course of Attachment", "Strange", "22 minutes, one stranger, and a parent who leaves the room.")
add(8, "Opening", "cliff", "Your mother is calling you from across a cliff. You're eight months old.")
add(9, "The Theory Theory", "theor", "What if a toddler thinks like a scientist, theories and all?")
add(9, "Critical", "ender", "Can a theory have a gender?")
add(10, "The Future", "theor", "So what's missing from every theory in this book?")

# ---- Illustrations (drawn in art.js) ----
# chapter, pattern of the sentence the picture follows, drawing, caption
ART = [
 (1, "occupy different levels", "levels", "The higher you climb, the further you get from anything you can see."),
 (1, "parsimonious", "simple", "Both get there. Scientists prefer the one with fewer twists."),
 (1, "biases in science", "lens", "Same tree. What you notice depends on who you are."),
 (1, "what came before", "grow", "One age is a snapshot. Development is how each one leads to the next."),
 (1, "edifice without", "base", "Careful description goes underneath. Everything else rests on it."),
 (1, "continuity underlying", "same", "It looks different at every age. Underneath, it may be the same thing."),
 (1, "heuristic device", "torch", "A theory is a flashlight. It decides where you look."),
 (1, "basic nature of humans", "four", "Every theory in this book has to answer these four."),
 (1, "struggling for success", "race", "Treat life as a race, and children and the old look like they're losing."),
 (1, "blank slate", "slate", "Locke's newborn: nothing written yet."),
 (1, "different behavioral effects", "soil", "Same seed, different conditions."),
 (1, "cells to societies", "zoom", "How far you zoom in decides what you think is developing."),
 (1, "framework for viewing", "frame", "You have the frame. The pictures come next."),
 (1, "presented first", "road", "Nine more chapters, and Piaget is the first stop."),
 (1, "opened to reveal candles", "crayon", "Now that he's seen the candles, he can't recall ever expecting crayons."),
 (1, "signals from Jupiter", "jupiter", "The signal was there all along. Nobody was listening for it."),
 (1, "Just as stones need", "stones", "Same stones. Now they have a plan."),
 (1, "likened to a watch", "gears", "One part pushes the next. In this view, that's a person."),
 (1, "main metaphor", "tapestry", "Pull out one thread and it stops making sense."),
 (1, "caterpillar", "butterfly", "Not a bigger caterpillar. A different thing."),
 (1, "once per month", "steps", "Check monthly and you see a jump. Watch daily and you see a climb."),
 (1, "Books sit on a shelf", "library", "A book does nothing until someone takes it down."),
 (1, "pruning away", "prune", "Use it and it stays. Leave it and it goes."),
 (2, "celluloid duck", "duck", "Gone from sight, so gone completely."),
 (2, "albino sparrow", "sparrow", "The bird that started a career."),
 (2, "hit his father", "hand", "First move the hand. Then take the box."),
 (2, "varies the positions", "drop", "Same question each time: what happens if I let go here?"),
 (2, "opens and shuts her mouth", "mouth", "She thinks it through with her mouth."),
 (2, "original hiding place", "parrot", "She saw where it went. She checks the old spot anyway."),
 (2, "back of the book", "view", "He sees a picture. His mother sees the cover."),
 (2, "taller, thinner container", "glasses", "Nothing was added. It just looks like more."),
 (2, "Halloween mask", "mask", "Same child, with or without the mask."),
 (2, "15 cups", "cups", "To a young child, the bigger mess is the bigger crime."),
 (2, "17 of them brown", "beads", "Every brown bead is also a wooden one."),
 (2, "two circles side by side", "geneva", "Geneva isn't next to Switzerland. It's inside it."),
 (2, "main determinant", "pendulum", "The short one swings faster. Weight has nothing to do with it."),
 (2, "75 percent", "sticks", "Their memory tidied itself up as they grew."),
 (2, "over her head", "news", "Step one with anything new: try it on."),
 (2, "surprised when a screen", "screen", "There's a box back there. So how did the screen fall flat?"),
 (2, "freeing previously needed", "slots", "Once counting takes less effort, there's room to think."),
 (2, "four glasses of juice and four", "juice", "Fewer glasses of juice, but a stronger mix."),
]
