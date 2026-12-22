# Class 12: openers, recaps, quizzes and captions, written for this reader (not text from the book).
# add(chapter, words found in just one scene, opener, recap, quiz, title=, art=(drawing, sentence it follows, caption))
# quiz = (question, [options], index of the right option, explanation)
E = []
def add(c, pat, hook, recap="", q=None, title="", art=None):
    E.append(dict(c=c, pat=pat, hook=hook, recap=recap, q=q, title=title, art=art))

# Scanning mistakes put right, in order. Only misread letters: the book's wording is untouched.
FIX = [
    (r"Iniroduc\}ion", "Introduction"), (r"\[The 'X'", "(The 'X'"), (r"sitting there\.\]", "sitting there.)"), (r"respect for \[interest in", "respect for and interest in others"),
    (r"\bq/terrnath ofa\b", "aftermath of a"), (r"\bqff|\bqtT(?=ect)", "aff"), (r"psychologr\b", "psychology"), (r"psych0104[TJ]", "psychology"), (r"Ec0104'", "Ecology"), (r"\bPlhere\b", "There"), (r"\bIYESD\b|\bITSD\b|IYI\*SD", "PTSD"), (r"\bmuis\b|\bRITIis\b", "This"), (r"\"?\bIhird\b", "Third"), (r"8\. l\.", "8.1."), (r"9\. [lI](?=[.)])", "9.1"), (r"writing P'", "writing 'P'"), (r"\bafriend", "a friend"), (r"sorneone", "someone"), (r"Cowards peace", "towards peace"), (r"ahinusa", "ahimsa"), (r"intensUied", "intensified"), (r"psychologicatfeeling", "psychological feeling"), (r"naturcd", "natural"), (r"traurnatic", "traumatic"), (r"problenus", "problems"), (r"\bof(?=aggression|adolescent)", "of "), (r"aircondition", "air-condition"), (r"selfdefence", "self-defence"),
    (r"makes the poor even In short, poverty and poorer\. discrimination", "makes the poor even poorer. In short, poverty and discrimination"), (r"a case of 3\. aggression", "a case of aggression"), (r"is shown 4\. as", "is shown as"), (r"onented", "oriented"), (r"theJieId", "the field"), (r"\bJield\b", "field"), (r"mod\(fication", "modification"), (r"d\(fferentiate", "differentiate"), (r"Spec!fic", "Specific"), (r"skillsforrn", "skills form"), (r"herse!f", "herself"), (r"hirnse!T", "himself"), (r"wayS Of", "ways of"), (r"warrn", "warm"), (r"psycho• as", "psychology as"), (r"\bJive\b", "five"), (r"yourse\(T", "yourself"), (r"sew-?perce", "self-perce"), (r"\bguestion", "question"), (r"\bIkt us", "Let us"), (r"\bIVter\b", "After"), (r"Au thenticity", "Authenticity"), (r"thatfecu;", "that fear,"), (r"particularfear", "particular fear"), (r"your se\(L empathy\.", "yourself? Empathy."), (r"\btlY\b", "try"), (r"the clients problem", "the client's problem"), (r"Somcong seeking help'", "Someone seeking help"), (r"allinclusive", "all-inclusive"), (r"faceto-face", "face-to-face"), (r"rural \(urban", "rural/urban"), (r"Ques'ions", "Questions"), (r"(?<!\w)-mey\b", "They"), (r"(?<!\w)-mere\b", "There"),
    (r"^mat is, there", "That is, there"), (r"\bP?PIhis\b", "This"), (r"psych0104\.'", "psychology"), (r"\bPIWO\b|\"IWo\b", "Two"), (r"•green", "'green"), (r"from I \(Very", "from 1 (Very"), (r"rating is I or", "rating is 1 or"), (r"rating of I is", "rating of 1 is"), (r"\bofyour", "of your"), (r"\bIfthis\b", "If this"), (r"sch 001", "school"), (r"\bIhrough\b|%roughout", lambda m: "Through" if m[0][0]=="I" else "Throughout"), (r"n-tasala", "masala"), (r"eares for", "cares for"), (r"\"Ihat is", "That is"), (r"\"?II-tis\b", "This"),
    (r"HelpJüI", "Helpful"), (r"\bJiant\b", "front"), (r"'alter means", "'alter' means"), (r"means 'sel\?\)", "means 'self')"), (r"on II July", "on 11 July"), (r"youJind", "you find"), (r"qffective", "affective"), (r"told a tie", "told a lie"), (r"Invressionformation", "Impression formation"), (r"Jündarnental|Jündamental", "fundamental"), (r"pro-sociat", "pro-social"), (r"experirnent", "experiment"), (r"Column I\b", "Column 1"), (r"6\. l\)", "6.1)"), (r"7\. I\)", "7.1)"),
    (r"Ffffect", "Effect"), (r"\bTue Asch", "The Asch"), (r"\bSherTs\b|\bSherifs\b", "Sherif's"), (r"loqfing", "loafing"), (r"ofgroup", "of group"), (r"syner4,•", "synergy"), (r"\bafootball", "a football"), (r"\bscune\b", "same"), (r"\bcyan\b", "can"), (r"evenrthing", "everything"), (r"thernfull", "them full"), (r"\bthern\b", "them"), (r"\bCorne\b", "Come"), (r"\bVVh|\bIVh|\bI-Vh", "Wh"), (r"regulari ties", "regularities"), (r"\"oven-ide", "\"override"), (r"\(iV\)", "(iv)"), (r"\bm-rey\b", "They"), (r"know Chat", "know that"), (r"different morns", "different rooms"),
    (r"people \('then'\)", "people ('they')"), (r"\bHOW did", "How did"), (r"I\.\.\.ye\b", "Life"), (r"say jai hind'", "say 'jai hind'"), (r"to say yes'", "to say 'yes'"), (r"\bO points", "0 points"), (r"\bTlink\b", "Think"), (r"called in social These", "called in social psychology. These"), (r"phases, Viz\.", "phases, viz."), (r"conformity Compliance could", "conformity'. Compliance could"), (r"When is good interpersonal there communication", "When there is good interpersonal communication"), (r"reduced we know", "reduced if we know"), (r"(?<=[a-z])Ji?(?=[a-z])", "fi"),
    (r"Aciivi\}v", "Activity"), (r"Pro(?:iec[ij]|jeci)\b", "Project"), (r"Quesfions", "Questions"), (r"L\(Te\b|\bI\(fe\b|\bIWe\b|\bIffe\b|\bITe\b", "life"), (r"^life Events", "Life Events"), (r"\bITestyIe", "lifestyle"), (r"HormoneS", "Hormones"),
    (r"\bF1hat\b", "That"), (r"\bPlhese\b|-mese\b", "These"), (r"\"IhUS|\b[Fl]hUS|%us\b|\bffus\b", "Thus"), (r"R111is", "This"), (r"\bm?qjor\b|\brnqjor\b", "major"), (r"Ernotion", "Emotion"), (r"\brn(?=[a-z])", "m"), (r"rnent", "ment"), (r"dynarnic", "dynamic"), (r"forrnulation", "formulation"), (r"\bfrorn\b", "from"), (r"arnnesia", "amnesia"), (r"abnorrnal", "abnormal"), (r"cornponents", "components"), (r"staternent", "statement"),
    (r"-fifend", "friend"), (r"ener4'", "energy"), (r"withfriends", "with friends"), (r"everythingjust", "everything just"), (r"watching PIV", "watching TV"), (r"'IV serial", "TV serial"), (r"\bJire\b", "fire"), (r"\bJilm", "film"), (r"dUTerent", "different"), (r"spec!fic", "specific"), (r"\bOfcoping", "of coping"), (r"^I I\. ", "11. "), (r"refemng", "referring"), (r"day to-dayfunctioning", "day-to-day functioning"),
    (r"techn0104h", "technology"), (r"Demon0104\.'", "Demonology"), (r"path0104'", "pathology"), (r"psychopathoÄ", "psychopathology"), (r"\(f there are some commonfeatures", "if there are some common features"), (r"\(fit was done cuter", "if it was done after"), (r"trqffic", "traffic"), (r"\((?:VESD|VISD)\)", "(PTSD)"), (r"IYISD|VI'SD", "PTSD"), (r"PIAST_\)", "PTSD"), (r"loosing control", "losing control"), (r"\(Tor example", "(for example"), (r"known as nat affect", "known as flat affect"),
    (r"DSM-TV-TR", "DSM-IV-TR"), (r"\(ADHI\)\)", "(ADHD)"), (r"DeJiant", "Defiant"), (r"any orthe", "any of the"), (r"ident! Ty", "identify"), (r"sensirnilla", "sensimilla"), (r"\bof(?=(?:abnormal|psychotherapy|Large)\b)", "of "), (r"learnin<", "learning"), (r"yourse!T", "yourself"), (r"targettedfor", "targeted for"), (r"Ma\(functioning", "Malfunctioning"), (r"\(RE'I\)", "(RET)"), (r"the CBI' school", "the CBT school"), (r"\(EC\"I\)", "(ECT)"), (r"antecedentbelief", "antecedent-belief"),
    (r"led to the l\. problem", "led to the problem"), (r"therapeutic 4\. relationship", "therapeutic relationship"), (r"clinicalformulation", "clinical formulation"), (r"\biS\b", "is"), (r"actiVity", "activity"), (r"score iS", "score is"),
    (r"(least|4 to|survey of|about) IO\b", r"\1 10"), (r"\(IO feet", "(10 feet"), (r"^IO\.$", "10."), (r"phobia IO\. be", "phobia be"),
    (r"ICD-I[O0]", "ICD-10"), (r"Infroduc\}ion", "Introduction"), (r"Ques\}ions", "Questions"), (r"\bse\(fcare", "self-care"), (r"Pavl ov", "Pavlov"), (r"^Sew-", "Self-"),
    (r"(?:[\"“”'‘’]|\b[RFl1I%]{1,2}|\b)[Il1]h(e|is|us|ese|ose|erefore|ere|en|ey|ematic)\b", r"Th\1"), (r"\b[FR][1Il]h(e|is|us|ese|ose|ere)\b", r"Th\1"),
    (r"[\"“”]?[Il1]heodore", "Theodore"), (r"F1hUS|FIhus|F1hus|Rlhus", "Thus"), (r"\bTlink Of\b", "Think of"), (r"^Think Of 3 Other", "Think of 3 other"), (r"%ese\b", "These"), (r"^muis\b", "This"), (r"(?<!\w)-me\b", "The"), (r"you ident!$", "you identify"), (r"^Ty which", "which"), (r"'II-lis\b", "This"), (r"\bqWenty\b", "Twenty"),
    (r"\ba IO-year", "a 10-year"), (r"90—1 IO", "90—110"), (r"\bof IO inkblots", "of 10 inkblots"), (r"\binto IO subscales", "into 10 subscales"), (r"between O and 18", "between 0 and 18"), (r"in life IO\. and", "in life and"),
    (r"an 10 of 120", "an IQ of 120"), (r"The 19 score", "The IQ score"), (r"What is 19\?", "What is IQ?"), (r"quotient \(19\)", "quotient (IQ)"), (r"\bIOS\b", "IQs"), (r"\bI[O0]\b", "IQ"),
    (r"\b[Gg]uotient", "Quotient"), (r"\b[Gg]uestionnaire", "Questionnaire"), (r"\bIow\b", "low"), (r"\bld\b", "Id"), (r"\brnost\b", "most"), (r"\brnarks\b", "marks"), (r"\brnodel\b", "model"), (r"\bun-iters\b", "writers"),
    (r"ener-4'Y|ener4T", "energy"), (r"typ0104Y", "typology"), (r"termin0104T", "terminology"), (r"psych0104'", "psychology"), (r"Psych0104'", "Psychology"), (r"Rqjas", "Rajas"), (r"rqjas", "rajas"), (r"\bF[I1]Ype-A|FIYpe-A|\brlUpe-A", "Type-A"), (r"RIYpe-B", "Type-B"),
    (r"\b[Ss]e(?:W|w)-", "self-"), (r"herself/ ?himse\(f", "herself/himself"), (r"\bse\(f", "self"), (r"\bonese\(fand", "oneself and"), (r"d\(f+erences", "differences"), (r"sign\(ficantly", "significantly"), (r"spec\(fic", "specific"), (r"coqflicts", "conflicts"),
    (r"deJinitions", "definitions"), (r"deJicient", "deficient"), (r"culturally-Jair", "culturally-fair"), (r"d!f+erent", "different"), (r"overcorne", "overcome"), (r"perforrnance", "performance"), (r"Ernotional", "Emotional"), (r"\barnong\b", "among"), (r"Frornrn", "Fromm"), (r"diagrarns", "diagrams"),
    (r"typo@JicaI", "typological"), (r"I!(?:f|T)e", "life"), (r"ideal seU'", "ideal self'"), (r"\bset/ develops", "self develops"), (r"the se! Tand", "the self and"), (r"seiqTorcernent", "reinforcement"), (r"self-reiqTorcernent", "self-reinforcement"), (r"PQjective", "projective"), (r"measuæs", "measures"),
    (r"\bQ/|\bQT\b", "of"), (r"\bqTter\b|\bqfter\b", "after"), (r"\bChat result", "that result"), (r"\bcamed out", "carried out"), (r"The \(Mord Dictionary", "The Oxford Dictionary"), (r"\bttv to\b", "try to"), (r"\bUping Aptitude", "Typing Aptitude"),
    (r"ofyour personality WOUId you", "of your personality would you"), (r"a Ji-iend", "a friend"), (r"\bofone's\b", "of one's"), (r"\bs/ he\b", "s/he"), (r"\b([Hh])er/ (his|him)", r"\1er/\2"), (r"s/ he", "s/he"), (r"Simultaneoussuccessive", "Simultaneous-successive"), (r"structureof-intellect", "structure-of-intellect"),
    (r"\bbellshaped\b", "bell-shaped"), (r"\bselfratings\b", "self-ratings"), (r"\bperformancebased\b", "performance-based"), (r"\bcrosssituational\b", "cross-situational"), (r"\beventempered\b", "even-tempered"), (r"\bthrillseeking\b", "thrill-seeking"), (r"\bachievementrelated\b", "achievement-related"), (r"\btimeconsuming\b", "time-consuming"), (r"\badrenalpituitary\b", "adrenal-pituitary"), (r"\bfollowthrough\b", "follow-through"), (r"\bphilosopherphysicians\b", "philosopher-physicians"), (r"\bcountermagic\b", "counter-magic"), (r"\bsecondperson\b", "second-person"), (r"\bthirdperson\b", "third-person"), (r"\bfearprovoking\b", "fear-provoking"), (r"\bselfgrowth\b", "self-growth"), (r"\bselfacceptance\b", "self-acceptance"), (r"\bselfmedicate\b", "self-medicate"), (r"\bselfactualised\b", "self-actualised"), (r"\bgroupbased\b", "group-based"), 
    (r"\borall the", "of all the"), (r"^Averaee$", "Average"), (r"\bNLEIYI'", "NLEPT"), (r"throughpsychological", "through psychological"), (r"\bofvarious", "of various"), (r"\bAffred\b", "Alfred"), (r"\bLUe(?=style)", "Life"), (r"\bLUest[yv]?e?\b", "Lifestyle"), (r"reiqTorcement", "reinforcement"), (r"biopsycho-social", "biopsychosocial"), (r"\bInfact\b", "In fact"), (r"\beverytime\b", "every time"), (r"hyperactivityimpulsivity", "hyperactivity-impulsivity"), (r"dextroamphetamines, metaamphetamines", "dextroamphetamines, methamphetamines"), (r"Freiderick", "Frederick"),
    (r"\bmat is, there", "That is, there"), (r"(?<=[a-z]) \d{1,2}\. (?=[a-z])", " "), (r"(?<=[a-z]{3})(?<!etc)(?<!viz)\. (?=(?:and|which|whom|they|when|who|try|or|you|what)\b)", ", "), (r"it\. therefore\. becomes", "it, therefore, becomes"), (r"abilities\. expressed", "abilities, expressed"), (r"analysis\. performance\. speed", "analysis, performance, speed"), (r"deviant\. distressing\. dysfunctional", "deviant, distressing, dysfunctional"), (r"are\. i\.e\.", "are, i.e."), (r"all three factors\. viz\. biological\. psych", "all three factors, viz. biological, psych"), (r"interviews\. case studies\. obs", "interviews, case studies, obs"), (r"tests\. interviews", "tests, interviews"), (r"understand the world\. think", "understand the world, think"), (r"social needs\. goal", "social needs, goal"), (r"schema\. a stereotype\. contains", "schema, a stereotype, contains"), (r"proper message\. tackling", "proper message, tackling"), (r"observation\. ratings", "observation, ratings"), (r"anaemia\. cancer", "anaemia, cancer"), (r"hearing loss\. increase", "hearing loss, increase"), (r"natural disaster\. showing", "natural disaster, showing"), (r"However; sometimes", "However, sometimes"), (r"is present\. drop", "is present, drop"), (r"school/college\. meet your friends\. return", "school/college, meet your friends, return"), (r"highs and lows\. ups", "highs and lows, ups"),
    (r"Uordt•rifne above 130", "Those with IQ above 130"), (r"Table l\. l", "Table 1.1"),
]

# ---- Chapter 1: Variations in Psychological Attributes ----
add(1, "Theory of Multiple Intelligences Triarchic", "People differ. Whole careers have gone into measuring by how much.",
    "This chapter asks how people differ, what intelligence is, and how anyone could measure it.", title="What This Chapter Covers")
add(1, "each and every object is of the same colour", "Imagine a world where everything is blue. Would you want to live there?",
    "Everyone carries a different mix of traits. Situationists add a warning: the setting shapes what you do, too.",
    ("An aggressive man turns meek in front of his boss. Which idea explains that?", ["Heredity", "Aptitude", "Situationism"], 2, "Situationism says circumstances influence behaviour, sometimes more than traits do."),
    title="Individual Differences", art=("mono", "How would the world appear", "Variety is what makes it worth looking at."))
add(1, "Harish is dominant", "\"Harish is dominant.\" Says who? And how dominant, exactly?",
    "Assessment means measuring an attribute against some standard. Formal assessment is objective, standardised and organised.",
    ("What makes an assessment formal?", ["It is objective and standardised", "It takes place in an office", "A friend agrees with it"], 0, "Informal judgments change with the case and with whoever is judging."),
    title="Assessing Psychological Attributes", art=("gauge", "Harish is dominant", "Calling someone dominant is a claim about how much."))
add(1, "think of a box", "Could you do the job? Would you enjoy it? Those need two different tests.",
    "Intelligence, aptitude, interest, personality and values: five separate ways to describe one person.",
    ("Aptitude is best described as...", ["What you enjoy doing", "Your potential to pick up a skill", "Your marks so far"], 1, "Interest is what you like. Aptitude is what you could become good at with training."),
    title="Five Things Psychologists Measure", art=("box", "only in terms of its three dimensions", "One dimension is a line. People are more like boxes."))
add(1, "from a person on a one-to-one basis", "Test them, ask them, watch them, or study their whole life. Which would you trust?",
    "Tests, interviews, case studies, observation and self-report each show a different side of a person.",
    ("You want to see how mothers and children behave together in real life. Best method?", ["An aptitude test", "Observation", "A diary"], 1, "Observation records behaviour as it naturally happens, though the observer has little control."),
    art=("methods", "provides factual information", "Five ways to find out about a person."))
add(1, "Wechsler, whose intelligence tests", "Smart people adapt to the world. Do the smartest ones change it?",
    "Binet stressed judging and reasoning. Wechsler added dealing well with life. Gardner and Sternberg added reshaping your surroundings.",
    ("What did Gardner and Sternberg add to the idea of intelligence?", ["Actively shaping your environment", "A better memory", "Quicker reactions"], 0, "Adapting is only half of it: intelligent people also modify the world around them."),
    title="What Is Intelligence?", art=("wall", "actively modifies or shapes", "You can climb over the wall. Or you can put a door in it."))
add(1, "intelligent of your classmates", "Who is the most intelligent person in your class? Now say why.",
    "An activity: describe the cleverest people you know, then build your own definition from what they share.", title="Activity: What Makes Someone Intelligent?")
add(1, "Spearman proposed", "One ability? Two? Seven? Or 180? Psychologists couldn't stop counting.",
    "Binet saw one ability, Spearman two factors, Thurstone seven abilities, and Guilford 180 cells.",
    ("In Spearman's theory, what is the g-factor?", ["A gift for one field", "An ability shared by all performances", "A score out of 100"], 1, "g is general. The s-factors are what lift a singer or an athlete in their own field."),
    art=("gfactor", "general factor", "One general ability, plus something special for each craft."))
add(1, "Howard Gardner proposed", "A poet, a dancer, a farmer and a surgeon. Which one is intelligent?",
    "Gardner described eight intelligences, each independent of the others.",
    ("Someone quickly senses what other people feel and want. In Gardner's terms, that's...", ["Interpersonal intelligence", "Intrapersonal intelligence", "Spatial intelligence"], 0, "Inter- means between people. Intra- means within yourself."),
    art=("eight", "described eight types", "Eight kinds. Being strong in one says little about the rest."))
add(1, "Robert Sternberg", "Top of the class, lost in the marketplace. What's missing?",
    "Sternberg's three intelligences: analysing problems, creating something new, and coping with everyday life.",
    ("Which of Sternberg's three is close to \"street smartness\"?", ["Componential", "Experiential", "Contextual"], 2, "Contextual intelligence is practical: you adapt, choose or change your surroundings."),
    art=("three", "business sense", "Work it out, think it up, make it work."))
add(1, "Jack Naglieri", "Before you can think, your brain has to wake up. Just not too much.",
    "The PASS model has three steps working together: get alert, process the information, then plan.",
    ("Learning a multiplication table by heart is an example of...", ["Simultaneous processing", "Successive processing", "Planning"], 1, "Each item leads to the next in a series. Seeing a whole pattern at once is simultaneous."),
    title="The PASS Model", art=("arousal", "Too much or too little arousal", "Somewhere between sleepy and panicked, you can concentrate."))
add(1, "Twins separated early", "Identical twins grow up in different homes. How alike will their IQs be?",
    "Twin studies point to heredity. Adoption into a richer home raises scores. The book's verdict: both matter, together.",
    ("How does the book describe heredity's part in intelligence?", ["It fixes your exact score", "It has no effect", "It sets a range that the environment works within"], 2, "Support and opportunity decide where in that range you end up."),
    title="Nature and Nurture", art=("twins", "studies of adopted children", "How closely IQs match. 1.0 would be a perfect match."))
add(1, "first successful attempt to formally", "A ten-year-old who thinks like a twelve-year-old. What's the IQ?",
    "IQ began as mental age divided by actual age, times 100. So 100 means right on track.",
    ("A 10-year-old has a mental age of 7. What is the IQ?", ["70", "107", "130"], 0, "7 divided by 10, times 100, is 70."),
    title="How IQ Is Worked Out", art=("iq", "mental age of 12 would", "Mental age on top, real age below."))
add(1, "American Association on Mental Deficiency", "About 2 people in 100 score above 130. About as many score below 70.",
    "A low score alone isn't enough for a diagnosis. Daily functioning and the age it began count too.",
    ("Besides a low IQ, what does the definition in this section require?", ["Poor school marks", "Difficulty managing everyday life", "A family history"], 1, "It also has to show up during the developmental years, before 18."),
    title="The Two Ends of the Curve", art=("bell", "similar percentage have", "Most people crowd the middle. Few sit at either end."))
add(1, "Lewis Terman followed", "In 1925 a study began of about 1,500 very bright children. It followed them through life.",
    "Giftedness is broad, talent is narrow. Teachers look for ability, creativity and commitment together.",
    ("What separates giftedness from talent?", ["Giftedness is broad, talent is in one field", "Talent is stronger", "Only talent can be tested"], 0, "A prodigy may be extraordinary at one thing. Giftedness shows across many."),
    art=("gifted", "narrower term", "Gifted: strong all round. Talented: remarkable at one thing."))
add(1, "establish a rapport", "Alone with an examiner, or in a hall full of strangers. Is it still the same test?",
    "Individual tests let the examiner notice how you feel. Group tests are quicker, but nobody notices.",
    ("What can an individual test do that a group test can't?", ["Use multiple choice", "Test many people at once", "Take the person's mood into account"], 2, "The tester builds rapport and can watch feelings and expressions."),
    art=("hall", "one person at a time", "One examiner can see you're nervous. A hall can't."))
add(1, "Block Design Test contains", "How do you test someone's mind without a single word?",
    "Verbal tests need language. Non-verbal ones use pictures, and performance tests have you handle objects.",
    ("Arranging wooden blocks to match a design is...", ["A verbal test", "A performance test", "An interview"], 1, "You act on objects, so written language isn't needed."),
    title="Verbal, Non-Verbal and Performance Tests", art=("matrix", "examines an incomplete pattern", "No words needed. Which piece is missing?"))
add(1, "nearly impossible to design a test", "Can a test be unfair before you've read the first question?",
    "Tests carry the culture that wrote them. Used carelessly, they can label children and underrate them.",
    ("What helps make a test fairer across cultures?", ["Using less language", "Making it longer", "Adding harder words"], 0, "Non-verbal and performance items lean less on one culture's language."),
    title="Are Intelligence Tests Fair?", art=("tilt", "do not respect the cultural perspectives", "Written for one culture, a test can tilt against everyone else."))
add(1, "S.M. Mohsin made", "Binet wrote his test in France. How do you ask it in Bengali?",
    "From the 1930s, researchers in India adapted Western tests and built their own.")
add(1, "Vygotsky, a Russian psychologist", "Fast and first, or thoughtful and helpful? Your culture decides which counts as clever.",
    "Technological societies prize speed and analysis. Many others prize getting on with people and knowing yourself.",
    ("For Vygotsky, which is largely produced by culture?", ["Crying", "Walking", "Problem solving"], 2, "Elementary functions are universal. Higher ones take the shape a culture gives them."),
    art=("culture", "skills to relate to others", "Quick and alone, or wise and together?"))
add(1, "Sanskrit word 'buddhi'", "Sanskrit has a word for intelligence that includes your feelings.",
    "Buddhi joins knowing with feeling and will. The Indian tradition calls for thinking and living well together.",
    ("How is buddhi broader than the Western idea of intelligence?", ["It is measured in Sanskrit", "It includes feeling and motivation", "It leaves out knowledge"], 1, "Knowing is part of it, along with effort, conscience, feeling and will."),
    art=("buddhi", "affective and motivational", "Knowing, feeling and doing, held together."))
add(1, "Salovey and Mayer", "Brilliant marks, and life still keeps going wrong. What did the exams miss?",
    "Emotional intelligence is reading, expressing and managing feelings, your own and other people's.",
    ("Which is a sign of emotional intelligence?", ["Never feeling angry", "Noticing feelings and using that to decide what to do", "High marks in every subject"], 1, "It's about reading and managing emotion, not having none."),
    art=("eq", "feeling side of intelligence", "Reading the face in front of you is a skill."))
add(1, "Aman for help", "Good at it but bored by it. Or in love with it and terrible. Now what?",
    "Aptitude is what you could learn to do. Interest is what you like. Doing well takes both.",
    ("Who is most likely to become a successful mechanical engineer?", ["High aptitude, no interest", "Strong interest, low aptitude", "High aptitude and strong interest"], 2, "Either one alone tends to end badly."),
    title="Aptitude and Interest", art=("venn", "both aptitude and interest", "The middle is where people do well."))
add(1, "Tagore, Einstein", "Einstein was creative. Is the potter down the road?",
    "Creativity means making something new and fitting, at any level. Heredity sets limits, but surroundings bring it out.",
    ("What do all the examples of creativity share?", ["They made money", "Something new came out of them", "They needed a genius"], 1, "A poem, a recipe or a theory: the common element is something new and unique."),
    art=("potter", "simple occupations like pottery", "It doesn't take a Nobel Prize to make something new."))
add(1, "Sunita is regarded", "Sunita gets top marks. Rita invents things at home. Who's the clever one?",
    "Learning fast and thinking up new ideas are different strengths. A high IQ doesn't guarantee creativity.",
    ("What did Terman find about people with high IQs?", ["They were not necessarily creative", "They were always creative", "They were never creative"], 0, "And creative ideas also came from people without very high IQs."),
    art=("sunita", "more intelligent and the latter", "Sunita gets it right. Rita gets it new."))
add(1, "creativity tests is that they", "This test has no right answers. That's the whole point of it.",
    "Creativity needs some intelligence, but past that point the two drift apart. Its tests reward many different answers.",
    ("Divergent thinking means...", ["Finding the one right answer", "Remembering accurately", "Coming up with many different ideas"], 2, "Intelligence tests mostly use the opposite: convergent thinking, which closes in on one answer."),
    title="Testing Creativity", art=("diverge", "go in different directions", "One kind of test wants the answer. The other wants lots of them."))
add(1, "Baqer Mehdi", "Everything in this chapter, in a few swipes.", title="Key Terms and Summary")
add(1, "How do psychologists characterise and define", "Think you've got it? Try these.", title="Review Questions")

# ---- Chapter 2: Self and Personality ----
add(2, "I know who I am", "You say \"I know who I am.\" So who's doing the knowing?",
    "The self plays two parts at once: the one who knows, and the one being known.",
    ("\"I am one who easily gets hurt.\" Here the self is described as...", ["A subject", "An object", "Neither"], 1, "Something happens to it. In \"I am a dancer\", the self is the one doing."),
    title="Self as Subject and Object", art=("mirror", "the self is being described as a 'knower'", "You're the one looking, and the one being looked at."))
add(2, "newborn child cries", "When did you first become \"I\"?",
    "It starts with hunger. Then a personal self grows around your own goals, and a social self around other people.",
    ("Which belongs to the social self?", ["Personal comfort", "Sharing and cooperation", "Personal achievement"], 1, "The social, or relational, self values family and social ties."),
    art=("cry", "I am hungry", "One of the first things a self has to say."))
add(2, "is also called self-concept", "Brave on the field, hopeless in the exam hall. Which one is you?",
    "Self-concept is your picture of yourself. It can be bright in one area and dim in another.",
    ("How do psychologists usually find out someone's self-concept?", ["They ask the person", "They ask the parents", "They test reflexes"], 0, "It's the most common method, though the book warns it isn't easy."),
    title="Self-Concept", art=("mixed", "positive self-concept about one's reading", "One person, several verdicts."))
add(2, "by the age of 6 to 7 years", "By six or seven, you had already started grading yourself.",
    "Self-esteem is the value you put on yourself. Warm parenting builds it. Taking over when a child can cope wears it down.",
    ("Which kind of parenting is linked here with low self-esteem?", ["Warm and accepting", "Deciding for children who don't need help", "Praising effort"], 1, "Needless help can tell a child they aren't capable."),
    art=("marks", "by the age of 6 to 7 years", "Four subjects every child is marking themselves on."))
add(2, "based on Bandura's social learning", "Do you steer your life, or does it just happen to you?",
    "Self-efficacy is believing you can do what a situation asks. It changes what you try, and what you risk.",
    ("Self-efficacy is...", ["How much you like yourself", "Believing you can do what's needed", "Being lucky"], 1, "Self-esteem is about worth. Self-efficacy is about what you can do."),
    art=("steer", "controlled by luck or fate", "Are you driving, or is it down to the dice?"))
add(2, "gratification of needs is called self-control", "Willpower isn't magic. It's a few tricks you can learn.",
    "Watch yourself, tell yourself what to do, and reward yourself when you do it.",
    ("You let yourself see a film because you did well in an exam. That's...", ["Self-reinforcement", "Self-observation", "Self-instruction"], 0, "You are rewarding your own behaviour so that it happens again."),
    art=("delay", "delay or defer the satisfaction", "A little now, or more later?"))
add(2, "shifting nature of this boundary", "Where do you end, and where do other people begin?",
    "The Western view draws a firm line around the self. In the Indian view, that line keeps moving.",
    ("In the Indian view, the boundary between self and others is...", ["Fixed", "Shifting", "Missing altogether"], 1, "The self can widen to take in others, then draw back to its own needs."),
    art=("edge", "shifting nature of this boundary", "One line stays put. The other opens and closes."))
add(2, "Latin word persona", "The word \"personality\" began as a mask.",
    "Personality is what stays fairly steady in how you think, feel and act, across places and over time.",
    ("In psychology, personality mainly means...", ["Good looks", "How famous you are", "Your characteristic ways of responding"], 2, "Charm and looks are the everyday meaning, and a shallow one."),
    title="What Is Personality?", art=("persona", "Latin word persona", "Persona: the mask a Roman actor wore."))
add(2, "interactional approach holds", "Are you shy? Or just shy here?",
    "Types put people in boxes. Traits put them on a scale. Interactionists say: look at the situation, too.",
    ("Rating people from less shy to more shy is...", ["A type approach", "A trait approach", "An interactional approach"], 1, "A trait is a matter of degree. A type is a category."),
    title="Types, Traits and Situations", art=("sliders", "traits along which individuals can be rated", "A type is a box. A trait is a sliding scale."))
add(2, "Greek physician Hippocrates", "Feeling gloomy? Hippocrates would have blamed your body fluids.",
    "People have been sorted into types since ancient times, from Greek humours to India's tridosha and trigunas.",
    ("How are the three gunas spread among people?", ["One guna per person", "All three in everyone, in different degrees", "Only in children"], 1, "Whichever one dominates shapes behaviour."),
    art=("humours", "fluid or humour", "Four fluids, four kinds of people. That was the theory."))
add(2, "The endomorphs are fat", "Round, muscular or thin. One psychologist thought your shape gave you away.",
    "Body types, introverts, Type A: labels like these are catchy, but people don't fit them neatly.",
    ("What does the book say is wrong with personality types?", ["There are too many", "They are too simple for real people", "They are too old"], 1, "Human behaviour is too complex and variable for a few boxes."),
    title="Body Types, Introverts and Type A", art=("typea", "lack patience", "Type A: always feeling short of time."))
add(2, "Gordon Allport is considered", "Gandhi's non-violence. Your love of mangoes. Both are traits, says Allport.",
    "Cardinal traits run a whole life. Central traits describe most people. Secondary ones are small preferences.",
    ("\"Prefers ethnic clothes\" is which kind of trait?", ["Cardinal", "Central", "Secondary"], 2, "It is true of the person, but it influences very little of what they do."),
    art=("rings", "likes mangoes", "From the trait that runs a life, out to the mangoes."))
add(2, "Raymond Cattell believed", "How many traits does it take to describe anyone? One man said 16. Another said two.",
    "Cattell boiled a mass of adjectives down to 16 source traits. Eysenck began with just two broad dimensions.",
    ("Cattell's source traits are...", ["Stable building blocks", "Passing moods", "Surface habits"], 0, "Surface traits appear when source traits interact."),
    title="Cattell and Eysenck", art=("sixteen", "found 16 primary", "A heap of words in. Sixteen traits out."))
add(2, "Paul Costa", "After years of arguing over the number of traits, five came out on top.",
    "Openness, conscientiousness, extraversion, agreeableness, neuroticism: the Big Five.",
    ("Hardworking, dependable and self-controlled. High on which factor?", ["Openness", "Conscientiousness", "Neuroticism"], 1, "Low scorers are described as impulsive."),
    art=("bigfive", "Big Five Factors", "Five dials. Everyone is set differently."))
add(2, "three levels of consciousness", "You forgot a name. Freud would want to know why.",
    "Freud split the mind into three levels: what you know, what you could notice, and what you can't see at all.",
    ("Something you'd notice only if you paid close attention is...", ["Conscious", "Preconscious", "Unconscious"], 1, "Unconscious material stays out of reach without special methods."),
    art=("iceberg", "The third level is unconscious", "What you know about yourself is only the tip."))
add(2, "wants an ice-cream cone", "One ice cream. Three voices in your head.",
    "The id wants it now. The ego works out how. The superego asks whether it's right.",
    ("\"Ask first, or you'll be punished.\" Which part is talking?", ["Id", "Ego", "Superego"], 1, "The ego follows the reality principle. It wants the cone too, but safely."),
    title="Id, Ego and Superego", art=("cone", "asks his mother for it", "Id: grab it. Ego: ask first. Superego: is it right?"))
add(2, "set of new pens", "\"I'd have passed with better pens.\" You've just met a defence mechanism.",
    "The ego dodges anxiety by bending reality: repressing, projecting, denying, rationalising.",
    ("An aggressive person keeps saying everyone else is aggressive. That's...", ["Projection", "Denial", "Rationalisation"], 0, "Projection means seeing your own trait in other people."),
    art=("pens", "set of new pens", "New pens. Same revision."))
add(2, "Oral Stage", "Freud thought your personality was settled long before you had a say in it.",
    "Freud's stages began with the mouth and moved on through early childhood. Trouble at one could last a lifetime.",
    ("What did Freud say trouble at a stage could do?", ["Nothing lasting", "Hold development back", "Speed development up"], 1, "Problems can arrest development and leave long-term effects."),
    art=("fivesteps", "five-stage theory", "Freud's five stages, in order."))
add(2, "Latency Stage", "What happens if you get stuck in one of Freud's stages?",
    "Freud's last stages run from quiet school years to adulthood. Unfinished business can hold you back or pull you back.",
    ("Under stress, someone starts acting much younger. Freud called this...", ["Regression", "Latency", "Repression"], 0, "Regression is a return to an earlier stage's behaviour."))
add(2, "Jung worked with Freud", "Do we all dream from the same box of pictures?",
    "Jung broke with Freud. He saw people led by their aims, and joined by a collective unconscious full of shared images.",
    ("Where do Jung's archetypes come from?", ["Personal memories", "School", "They are inherited"], 2, "They turn up in the myths, dreams and art of all humankind."),
    title="After Freud: Carl Jung", art=("pool", "archetypes or primordial images", "Separate people, one shared pool underneath."))
add(2, "Horney was another disciple", "She told Freud he was wrong about women.",
    "Horney blamed culture and cold parenting, not biology. Adler said we are driven by goals, and by overcoming feeling small.",
    ("For Adler, what mainly motivates us?", ["Our own goals", "Inherited images", "Rewards from parents"], 0, "Goals give security and help us overcome feelings of inadequacy."),
    title="Horney and Adler", art=("climb", "purposeful and goal-directed", "Adler: you're pulled forward by where you want to go."))
add(2, "Fromm developed his theory", "Who are you going to be? Erikson thought every teenager has to build the answer.",
    "Fromm looked to society, and Erikson to identity. Critics say theories in this family rest on too few, unusual cases.",
    ("Which is a main criticism of psychodynamic theories?", ["They use too much maths", "They rest largely on case studies", "They ignore childhood"], 1, "Small, atypical samples and vague concepts make them hard to test."),
    title="Fromm and Erikson", art=("compass", "central perspective and a direction", "Erikson: find a direction that is really yours."))
add(2, "spinach, pumpkin", "How does a child end up liking spinach?",
    "For behaviourists, personality is a set of learned responses, kept going by reinforcement.",
    ("At first, why does the child eat the vegetable?", ["For the taste", "For the parents' approval", "Out of hunger alone"], 1, "Praise is the reinforcement. The taste for it may come later."),
    art=("greens", "acquire the taste", "First for the praise. Later for the taste."))
add(2, "The Birhor", "Hunters raise independent children. Farmers raise dutiful ones. Why?",
    "How a group makes its living shapes how it raises children, and so what kind of people they become.",
    ("Why are obedience and responsibility prized in farming societies?", ["They suit that way of life", "They are inherited", "Farmers are stricter by nature"], 0, "In this view, personality is an adaptation to a group's ecology and culture."),
    art=("land", "develop and display different personality", "The forest rewards independence. The farm rewards duty."))
add(2, "fully functioning person. He believes", "There's you, and there's who you'd like to be. How far apart are they?",
    "Rogers: we do best when real and ideal self match. Maslow: once basic needs are met, we reach for our full potential.",
    ("For Rogers, unhappiness often comes from...", ["A gap between real and ideal self", "Too many friends", "Childhood stages"], 0, "The closer the two selves, the happier the person tends to be."),
    art=("overlap", "correspondence between the real self", "The closer they get, the better you feel."))
add(2, "the courage to be", "What does a healthy personality actually look like?",
    "Humanists say healthy people know themselves and live in the present. To study a personality fairly, you need formal methods.",
    ("In the humanistic view, healthy people...", ["Adjust to whatever society wants", "Live in the here and now", "Plan every detail of the future"], 1, "Mere adjustment isn't enough. They also own their feelings and their choices."),
    title="The Healthy Person, and Assessing Personality", art=("now", "do not live in the past", "The past is over and the future isn't here yet."))
add(2, "consists of 567 statements", "567 statements about you. True or false?",
    "Self-report tests take your answers at face value and compare them with norms.",
    ("What does the MMPI ask you to do with each statement?", ["Rewrite it", "Mark it true or false", "Discuss it"], 1, "Your answers feed ten subscales, first built to help psychiatric diagnosis."),
    art=("ticks", "consists of 567 statements", "Four down. Only 563 to go."))
add(2, "Acquiescence is another", "Do you ever give the answer that makes you look good?",
    "Self-reports bend in two ways: we answer to look good, or we just say yes to everything.",
    ("Agreeing with every item, whatever it says, is called...", ["Social desirability", "Acquiescence", "Optimism"], 1, "Social desirability is different: that's answering to look good."),
    art=("yes", "saying 'yes' to items", "Some people say yes to anything. That spoils the score."))
add(2, "known as direct techniques", "How do you ask about feelings a person doesn't know they have?",
    "You show them something vague and ask what they see. What they add may come from inside.",
    ("Why are projective tests left vague?", ["To save time", "So people fill the gaps from within", "To make them harder"], 1, "The looser the picture, the more of yourself you bring to it."))
add(2, "folding the paper in half", "A blot of ink. What do you see?",
    "Rorschach showed inkblots. The TAT shows scenes and asks for a story. Both need a trained reader.",
    ("What does the TAT ask you to do?", ["Tell a story about a picture", "Solve a puzzle", "Draw a person"], 0, "What led up to it, what is happening now, what comes next, and how everyone feels."),
    title="Inkblots and Picture Stories", art=("inkblot", "folding the paper in half", "Drip, fold, open. Now, what is it?"))
add(2, "developed by Rosenzweig", "Finish this sentence: \"My greatest fear is...\"",
    "One test watches how you handle frustration in a cartoon. Another watches how you finish a sentence.",
    ("What does the Picture-Frustration Study look at?", ["Drawing skill", "How aggression is expressed when frustrated", "Vocabulary"], 1, "It notes where the anger goes: outward, inward, or smoothed over."),
    title="Frustration and Unfinished Sentences", art=("sentence", "number of incomplete sentences", "The ending is yours. That's the test."))
add(2, "asked to draw a person", "Draw a person. Someone will read a lot into it.",
    "Drawings can be fascinating to interpret, but scoring is shaky and hard to validate.",
    ("What is the main worry about projective tests?", ["They are dull", "Scoring and interpretation may be unreliable", "They need computers"], 1, "The book calls them useful, but notes problems with reliability and validity."),
    art=("draw", "draw a person on a sheet", "It's only a drawing. Or is it?"))
add(2, "Interview is a commonly used method", "Can you watch someone without changing what they do?",
    "Interviews and observation can show a lot, but they take time, training and a mature observer.",
    ("Why use a structured interview?", ["To compare people fairly", "To make it friendlier", "To avoid questions"], 0, "Same questions, same procedure, so the answers can be compared."),
    title="Interviews and Observation", art=("watched", "presence of the observer", "Being watched changes what there is to see."))
add(2, "known as the halo effect", "One nice thing about you, and suddenly you're good at everything.",
    "Ratings go wrong in predictable ways: one trait colours the rest, or the rater hugs the middle or the extremes.",
    ("A teacher rates a polite pupil as clever too, without evidence. That's...", ["The halo effect", "Middle category bias", "Acquiescence"], 0, "One favourable trait has spread its glow over the others."),
    art=("halo", "known as the halo effect", "One good trait, and everything else starts to shine."))
add(2, "person is asked to choose one or more persons", "Who would you pick for your team? The picks say a lot about the people picked.",
    "Ask people who know each other well whom they'd choose. It's surprisingly dependable, though bias still creeps in.")
add(2, "situational stress test", "You're given a task, and helpers who've been told not to help.",
    "Situational tests put you under pressure and watch what you do.", title="Situational Tests and Summary")
add(2, "Arihant wants to become a singer", "Think you've got it? Try these.", title="Review Questions")
add(2, "imagine that you have achieved your ideal self", "How close is the real you to the ideal you? Ask four people.", title="Project Ideas")

# ---- Chapter 3: Meeting Life Challenges ----
add(3, "'strictus', meaning tight", "Your chest tightens. Your breath gets short. There's a Latin word behind that.",
    "Stress isn't just in the event. It's in how you weigh the demand against what you think you can handle.",
    ("Two people face the same exam. Only one feels stressed. Why?", ["One got an easier exam", "They judge the demand and their own ability differently", "Stress is random"], 1, "Our perception of the demand, and of our ability to meet it, decides whether we feel stressed."),
    title="What Is Stress?", art=("squeeze", "origin in the Latin words", "Stress comes from Latin words for tight, and to tighten."))
add(3, "two types of appraisal", "Is this bad? Can I handle it? Your mind asks both before you notice.",
    "First you judge the event. Then you judge your own resources. Stress depends on both answers.",
    ("\"Do I have what it takes to cope with this?\" is...", ["Primary appraisal", "Secondary appraisal", "Harm"], 1, "Primary appraisal judges the event. Secondary appraisal judges your resources."),
    title="Sizing Up a Threat", art=("twoq", "secondary appraisal, which is the assessment", "Two quick questions decide how stressed you feel."))
add(3, "hypothalamus initiates", "Fight it, or run. Your body gets ready before you decide.",
    "Stress floods the blood with hormones and changes how you feel, think and act. Long, intense, unexpected stress does the most harm.",
    ("Which kind of stress usually does the most damage?", ["Short and expected", "Mild and simple", "Long, intense and unexpected"], 2, "Intensity, duration, complexity and unpredictability all add to the cost."),
    title="What Stress Does to You", art=("fight", "fight-or-flight response", "One surge of hormones, ready for either."))
add(3, "Lack of concentration, Memory loss", "Poor sleep, a short temper, a sore stomach. What are they trying to tell you?",
    "Everyone has their own warning signs: in the body, in feelings, or in behaviour. Learn yours.", title="Signs and Types of Stress")
add(3, "Frustration results from", "Dance or psychology? Wanting two things at once is a stress of its own.",
    "Some stress comes from outside: noise, heat, disasters. Some we make ourselves, out of frustration, conflict and impossible standards.",
    ("You badly want something, and something keeps blocking you. That's...", ["Conflict", "Frustration", "Social pressure"], 1, "Conflict is being pulled between two motives. Frustration is being stopped."),
    title="Physical and Psychological Stress", art=("signpost", "whether to study dance", "Two good roads can be harder than one bad one."))
add(3, "Attending parties may be stressful", "A big party on Saturday. Is that a treat or a punishment?",
    "What strains one person relaxes another. Major events, daily hassles and trauma are the main sources.",
    ("What does the party example show?", ["Parties are unhealthy", "Outgoing people don't feel stress", "Stress differs from person to person"], 2, "For an outgoing person, the quiet evening at home may be the stressful one."),
    title="Social Stress", art=("party", "Attending parties may be stressful", "Same Saturday night. Two very different evenings."))
add(3, "Holmes and Rahe developed", "Can you put a number on a bad year? Two researchers did.",
    "Life events get a stress score. Happy changes count too, because any change takes adjusting to.",
    ("Why does this scale count happy events as well?", ["To cheer people up", "Good changes can cause stress too", "By mistake"], 1, "Change itself makes demands on you, whether it's welcome or not."),
    title="Scoring Life Events", art=("scores", "failure in examination 43", "How much stress each event carries, on the Indian scale."))
add(3, "commuting, quarrelsome neighbours", "Traffic. Noise. No water again. Can small things wear you down?",
    "Daily hassles add up. The more stress people report from them, the worse their well-being.",
    ("What are \"hassles\" in this chapter?", ["Major disasters", "Small everyday irritations", "Arguments with doctors"], 1, "They are minor one by one, but they keep coming."),
    title="Life Events and Daily Hassles", art=("drip", "commuting, quarrelsome neighbours", "No single drop is the problem."))
add(3, "four major effects of stress", "The danger is over. Why does it keep coming back in dreams?",
    "Trauma can return as flashbacks and dreams. Stress shows up in feelings, body, thinking and behaviour.",
    ("Poor concentration and a weaker short-term memory are...", ["Emotional effects", "Cognitive effects", "Behavioural effects"], 1, "Cognitive means to do with thinking."),
    title="Trauma, and What Stress Does", art=("fourfx", "four major effects of stress", "Stress reaches all four."))
add(3, "known as burnout", "Why does everyone seem to fall ill at exam time?",
    "Long stress drains body and mind, and that's burnout. Before exams, a little worry helps. Too much gets in the way.",
    ("Burnout is...", ["Physical, emotional and psychological exhaustion", "Failing an exam", "A sudden panic"], 0, "It comes from long stress with too little support."),
    title="Burnout and Exam Nerves", art=("battery", "known as burnout", "Nothing left to run on."))
add(3, "called this pattern the General Adaptation", "Alarm. Resistance. Exhaustion. How long can a body hold out?",
    "Selye found the same three steps whatever the stressor: alarm, resistance, then exhaustion.",
    ("What did critics say Selye left out?", ["Hormones", "Animals", "How people see and judge the event"], 2, "His model gives psychology a very small part."),
    art=("gas", "GAS involves three stages", "Up, holding steady, then running out."))
add(3, "Natural killer cells are involved", "Your blood has guards in it. Exam stress sends some of them off duty.",
    "White blood cells defend you. Under heavy stress they work less well. Support from others helps them.",
    ("Whose immune system tends to work better?", ["People with social support", "People facing big exams", "People in mourning"], 0, "Exams, grief and depression are all linked here with weaker defences."),
    title="Stress and the Immune System", art=("guards", "found in people who are highly stressed", "Fewer guards on duty, so more gets through."))
add(3, "mistaken for a heart attack", "Worry can hurt so much that people think it's a heart attack.",
    "Long stress feeds fear, anger and low mood, and these seem to be tied to physical health as well.",
    title="Stress, Mood and Health")
add(3, "expose themselves to pathogens", "Junk food, cigarettes, late nights. Why do we do this when we're stressed?",
    "Stress pushes people towards habits that feel good now and cost them later.",
    ("Why do harmful habits stick?", ["They feel good at first, and we underrate the damage", "They reduce illness", "Nobody knows about the risks"], 0, "The pleasure is immediate. The harm is slow."),
    title="Stress and Bad Habits")
add(3, "given by Endler and Parker", "Bad news arrives. Do you make a plan, have a cry, or put on the TV?",
    "Coping can target the problem, the feelings, or neither. Most situations need some of the first two.",
    ("\"I made a plan of action and followed it.\" Which kind of coping is that?", ["Emotion-focused", "Problem-focused", "Avoidance"], 1, "It goes for the problem itself, not just the upset."),
    art=("cope", "protective thoughts", "Fix it, feel it, or switch it off for a while."))
add(3, "Stress is a silent killer", "You can't always remove the stress. You can turn down your body's alarm.",
    "Relaxation, meditation, biofeedback and visualisation all calm the body on purpose.",
    ("What does biofeedback give you?", ["Medicine", "Live information about your own body", "Advice from friends"], 1, "Seeing your heart rate, for instance, helps you learn to control it."),
    title="Ways to Calm Down", art=("breathe", "Deep breathing is used", "In. Hold. Out."))
add(3, "developed by Meichenbaum", "Can you be vaccinated against stress?",
    "Stress inoculation swaps irrational thoughts for realistic ones. Hardy people share three Cs: commitment, control and challenge.",
    ("For a hardy person, change is...", ["A threat", "A normal, even positive, challenge", "Something to ignore"], 1, "That's the third C. The others are commitment and control."),
    title="Stress Inoculation and Hardiness", art=("threec", "'the three cs'", "Three beliefs that help people stay well under pressure."))
add(3, "Assertiveness is a behaviour", "When did you last say no, and not apologise for it?",
    "Being assertive, managing time, thinking rationally, relating well and self-care can all be learned.",
    ("Which one is assertive?", ["Agreeing, then sulking", "Shouting until they give in", "Saying clearly and calmly what you want"], 2, "It's clear and confident, without attacking anyone."),
    title="Skills for Everyday Life", art=("sayno", "ability to say no to a request", "It's a whole sentence."))
add(3, "Procrastination means putting off", "\"I'll do it later.\" What are you really avoiding?",
    "Perfectionism, avoidance and delay bring relief now and more stress later. Food and exercise work the other way.",
    ("According to this section, why do people procrastinate?", ["To avoid facing a fear of failure or rejection", "They have too little to do", "They need more sleep"], 0, "Putting it off puts off the fear, for now."),
    title="Unhelpful Habits, Helpful Habits", art=("later", "I will do it later", "It doesn't get smaller while you wait."))
add(3, "Resilience has recently been defined", "Some people get knocked flat and come back up. What do they have?",
    "I have, I am, I can: people to trust, inner strength, and ways to solve problems. Resilience needs more than one.",
    ("Which matters more for well-being?", ["How many people you know", "How good the support from them is", "How often you go out"], 1, "Quality of support is linked to well-being. The size of the network isn't."),
    title="Resilience", art=("bounce", "capacity to 'bounce back'", "It isn't about never falling."))
add(3, "tangible support or assistance", "Your friend copies out notes for you. That's more than a favour.",
    "Support can be practical help, useful information, or simply being cared for. Giving it helps the giver too.",
    ("A friend who took the same exam tells you how it works. What kind of support is that?", ["Tangible", "Informational", "Emotional"], 1, "Notes or money would be tangible. Comfort would be emotional."),
    title="Three Kinds of Support", art=("friend", "gives notes to her/his friend", "Help you can hold in your hand."))
add(3, "Alarm reaction, Appraisal, Coping", "Everything in this chapter, in a few swipes.", title="Key Terms and Summary")
add(3, "State the symptoms and sources of stress", "Think you've got it? Try these.", title="Review Questions")

# ---- Chapter 4: Psychological Disorders (kept plain: this is about real illness) ----
add(4, "criteria used to identify such behaviours", "How do you tell \"different\" from \"unwell\"?",
    "This chapter asks what counts as a disorder, what causes one, and what the main ones are.", title="What This Chapter Covers")
add(4, "often called the 'four Ds'", "Unusual isn't the same as ill. So where's the line?",
    "Four Ds mark a disorder: deviance, distress, dysfunction and danger. Shame about it keeps people from getting help.",
    ("Seeing abnormal behaviour as maladaptive means asking...", ["Does society approve of it?", "Does it get in the way of living well?", "Is it rare?"], 1, "On this view even behaviour everyone accepts can be a problem, if it blocks growth."),
    title="What Counts as Abnormal?", art=("fourd", "often called the 'four Ds'", "The four Ds."))
add(4, "Johann Weyer emphasised", "Spirits. Body fluids. Witchcraft. People have blamed almost anything for mental illness.",
    "Three explanations keep returning: supernatural, biological and psychological. Today body, mind and society are studied together.",
    ("What did Johann Weyer say about people accused of being witches?", ["They needed medical help", "They were dangerous", "They were lying"], 0, "He argued for medical, not religious, treatment."),
    title="A Short History", art=("biopsych", "interactional, or biopsychosocial", "Today's answer is usually all three."))
add(4, "you are a traffic policeman", "Someone stands in the road, waving both arms. Is that abnormal?",
    "Disorders are grouped into official lists, so that professionals mean the same thing. Context always matters.",
    ("Which classification does the book say is officially used in India?", ["ICD-10", "DSM-IV", "The four Ds"], 0, "ICD-10 comes from the World Health Organisation. The DSM is American."),
    title="Classifying Disorders", art=("police", "you are a traffic policeman", "It depends on the job."))
add(4, "tiny space called synapse", "A message has to cross a tiny gap in your brain. What if it doesn't arrive properly?",
    "Biology, early relationships, inner conflict and learning have all been offered as causes. None covers everything.",
    ("For the behavioural model, a disorder is...", ["A learned way of behaving", "A single faulty gene", "A hidden wish"], 0, "And what has been learned can be unlearned."),
    title="Causes: Brain, Mind and Learning", art=("synapse", "release a chemical, called a neurotransmitter", "Chemical messengers carry the signal across."))
add(4, "diathesis-stress model. This model states", "Same bad year, two people. Only one becomes ill. Why?",
    "Beliefs, families and labels play a part. The diathesis-stress model says illness starts when stress meets vulnerability.",
    ("In the diathesis-stress model, a diathesis is...", ["A stressful event", "A built-in vulnerability", "A treatment"], 1, "On its own it may never cause trouble. Stress can set it off."),
    title="Causes: Thoughts, Society and Stress", art=("overflow", "set off by a stressful situation", "The same stress goes in. One glass had less room."))
add(4, "Deb felt his heart beating", "Deb was only driving home when his heart began to race.",
    "Anxiety is normal before an exam. It becomes a disorder when it is intense, lasting and stops you living your life.",
    ("Constant, vague fear that isn't about anything in particular is...", ["A specific phobia", "Panic disorder", "Generalised anxiety disorder"], 2, "A phobia has a target. Panic comes in sudden attacks."),
    title="Anxiety Disorders", art=("pulse", "Deb felt his heart beating", "No danger in sight, but the body sounds the alarm."))
add(4, "Compulsive behaviour is the need", "You know the door is locked. You go back and check again.",
    "Obsessions are thoughts that won't stop. Compulsions are acts that have to be repeated. Trauma can leave its own marks.",
    ("Washing your hands again and again, unable to stop, is...", ["An obsession", "A compulsion", "A delusion"], 1, "Obsessions happen in thought. Compulsions are done."),
    title="Obsessions, Compulsions and Trauma", art=("loop", "Compulsive behaviour is the need", "Checking settles it. But not for long."))
add(4, "absence of a physical disease", "The pain is real. The doctors can't find a disease.",
    "In somatoform disorders the body carries the distress, as pain, weakness or loss of function.",
    ("Sudden blindness or paralysis with no physical cause is called...", ["Conversion disorder", "Phobia", "Amnesia"], 0, "It often follows a stressful experience."))
add(4, "Dissociation can be viewed", "Part of your past has gone missing. It's the part that hurt.",
    "Dissociation cuts off memories, identity or the sense of being real, often after overwhelming stress.",
    ("Someone travels away, takes a new identity and forgets the old one. That's...", ["Hypochondriasis", "Dissociative fugue", "Depersonalisation"], 1, "It usually ends suddenly, with no memory of what happened."),
    title="Health Worries and Dissociation", art=("gap", "extensive but selective memory loss", "Some pages are there. Some aren't."))
add(4, "Major depressive disorder is defined", "Everyone feels low sometimes. Depression is when it doesn't lift.",
    "Depression, mania, or both in turn. These are illnesses, and timely help from a professional can save a life.",
    ("Depression and mania alternating is known as...", ["Bipolar mood disorder", "Major depression", "Social phobia"], 0, "It was once called manic-depressive disorder."),
    title="Mood Disorders", art=("moods", "alternately present", "Far above ordinary, then far below."))
add(4, "descriptive term for a group of psychotic", "Schizophrenia is not a split personality. So what is it?",
    "It's a group of disorders that disturb thinking, perception, emotion and movement, and it is hard on families too.",
    title="What Is Schizophrenia?")
add(4, "A delusion is a false belief", "A voice speaks. Nobody else in the room can hear it.",
    "Positive symptoms add something, such as delusions or voices. Negative ones take something away, such as speech or feeling.",
    ("Hearing voices when nobody is speaking is...", ["A delusion", "A hallucination", "A compulsion"], 1, "A delusion is a false belief. A hallucination is a false perception."),
    art=("voices", "Auditory hallucinations are most common", "To the person hearing it, the voice is real."))
add(4, "Achenbach has identified", "Some children's distress is loud. Some is so quiet that nobody notices.",
    "Externalising problems disturb others. Internalising ones, such as anxiety, can stay hidden.",
    ("Which is an internalising problem?", ["Bullying", "Anxiety", "Breaking rules"], 1, "It's felt inside and may not be obvious to anyone else."),
    title="Disorders in Childhood", art=("quiet", "may not be evident to others", "Both of them need help."))
add(4, "An infant may show sadness", "Sadness doesn't look the same at two, at eight and at fifteen.",
    "Children show distress through behaviour. Autism affects relating and communicating. Eating disorders distort how you see your body.",
    ("How might a depressed school-age child come across?", ["Argumentative", "Always cheerful", "Unusually calm"], 0, "What looks like bad behaviour may be low mood."),
    title="Defiance, Separation, Autism and Eating")
add(4, "Tolerance means that the person", "At first, one was enough. Now it takes three.",
    "Dependence brings craving, tolerance and withdrawal. Abuse means use that keeps damaging health, work and relationships.",
    ("Physical symptoms when someone cuts down or stops are called...", ["Tolerance", "Withdrawal", "Craving"], 1, "Tolerance is needing more to get the same effect."),
    title="Intellectual Disability and Substance Use", art=("tolerance", "Tolerance means that the person", "More and more, for the same effect."))
add(4, "Ethyl alcohol depresses those areas", "Alcohol slows the brain down. So why do people get louder?",
    "It first dulls the areas that control judgment, then speech, memory and movement.",
    ("Why do people seem more confident after drinking?", ["Alcohol speeds up the brain", "The areas for judgment and inhibition are slowed", "They think more clearly"], 1, "The brakes go first."),
    title="What Alcohol Does")
add(4, "Heroin intake significantly", "When a substance starts to run someone's day.",
    "Heroin and cocaine can take over work, relationships and health. Stopping brings withdrawal, so help matters.",
    title="Heroin, Cocaine and Key Terms")
add(4, "symptoms associated with depression and mania", "Think you've got it? Try these.", title="Review Questions")
add(4, "Thinness is valued in fashion models", "What do magazines tell you a normal body looks like?", title="Project Ideas")

# ---- Chapter 5: Therapeutic Approaches ----
add(5, "voluntary relationship between the one", "Talking to a friend helps. What can a therapist do that a friend can't?",
    "Therapy is a trusting, confidential partnership with someone trained, aimed at changing what isn't working.",
    ("Why shouldn't just anyone practise psychotherapy?", ["It costs too much", "An untrained person may do harm", "Clients prefer doctors"], 1, "Good intentions aren't enough. It takes training under supervision."),
    title="What Is Psychotherapy?", art=("chairs", "is the vehicle for change", "The relationship does much of the work."))
add(5, "Empathy is different from sympathy", "\"I feel sorry for you\" and \"I feel it with you\" are not the same.",
    "Trust, warmth, no judging, strict confidence, and empathy: that is the alliance that heals.",
    ("Which one is empathy?", ["Pitying someone", "Analysing their problem", "Feeling the situation from their side"], 2, "Sympathy looks on from outside. Empathy steps in."),
    title="The Therapeutic Relationship", art=("shoes", "in the other person's shoes", "Try them on before you give advice."))
add(5, "chronological order, psychodynamic", "Is the trouble in your past, your habits, or your search for meaning?",
    "Psychodynamic therapy looks for old conflicts, behaviour therapy for faulty learning, existential therapy for meaning.",
    ("Which therapy traces problems to faulty learning?", ["Psychodynamic", "Behaviour", "Existential"], 1, "If it was learned, it can be changed."),
    title="Three Kinds of Therapy", art=("doors", "source of psychological problems", "Three places to look for the cause."))
add(5, "Emotional insight is present", "Who has the answer: the therapist, or you?",
    "Two of the approaches expect the therapist to find it. The existential one helps you find it yourself.",
    ("In existential therapy, the therapist mainly...", ["Interprets your dreams", "Provides warmth while you explore", "Corrects your behaviour"], 1, "The therapist is a facilitator, not the one with the answers."),
    title="How the Therapies Differ")
add(5, "inability to hold a job", "They keep losing jobs. The real problem is something else.",
    "A formulation turns a vague trouble into clear targets, and those decide the treatment.",
    ("When should the formulation be made?", ["Before therapy starts in earnest", "After therapy ends", "Never"], 0, "The first session or two usually give enough to start with, and it can be revised."),
    title="Working Out the Problem", art=("target", "target areas have thus been identified", "Find what to aim at first."))
add(5, "free association method is the main", "Lie down. Say whatever comes to mind. Don't tidy it up.",
    "Freud's two ways in: talking without a filter, and dreams read as symbols of hidden wishes.",
    ("Why do dreams use symbols, according to Freud?", ["To slip past the ego", "To be more artistic", "Because sleep is random"], 0, "Said plainly, the wish would be suppressed."),
    art=("couch", "speaks whatever comes to mind in an atmosphere", "One thought leads to the next."))
add(5, "This stage is called transference neurosis", "You're furious with your therapist. But is it really the therapist you're angry with?",
    "In transference, old feelings land on the therapist. In resistance, the client backs away. Interpretation makes sense of both.",
    ("Turning up late just as therapy gets painful may be...", ["Insight", "Clarification", "Resistance"], 2, "Unconscious resistance protects a person from painful memories."),
    title="Transference and Resistance", art=("shadow", "punitive father", "She is talking to the therapist. She is seeing her father."))
add(5, "outcome of working through is insight", "Insight isn't a flash of lightning. It's more like a slow sunrise.",
    "Old conflicts are understood first in the head, then in the heart. Classical analysis can take years.",
    ("Emotional insight goes beyond intellectual insight because...", ["You accept it and change how you feel", "You can explain it in words", "It comes in a dream"], 0, "Knowing why isn't the same as feeling differently."),
    title="Insight, and the End of Analysis", art=("sunrise", "Insight is not a sudden event", "It comes up slowly."))
add(5, "past is not activated or relived", "Could you fix a problem without digging up your childhood?",
    "Behaviour therapy works on what you do and think now. The past matters only for understanding how it started.",
    ("What does behaviour therapy focus on?", ["Dreams", "Present behaviour and thoughts", "The meaning of life"], 1, "The symptom and the diagnosis guide which technique is used."))
add(5, "started smoking when he was preparing", "He started smoking before an exam. The exam ended. The smoking didn't.",
    "To change a habit, find what sets it off and what keeps it going.",
    ("What kept him smoking?", ["The exam timetable", "The relief from anxiety", "His family"], 1, "Relief is the maintaining factor: it rewards the habit every time."),
    title="What Keeps a Habit Going", art=("habit", "maintaining factor for him", "Relief is what keeps the wheel turning."))
add(5, "Aversive conditioning refers to", "If a habit always ends badly, does it fade?",
    "Behavioural techniques lower arousal, or change what follows a behaviour, or teach by example.", title="Behavioural Techniques")
add(5, "This is known as token economy", "Your favourite dish, but only on homework days. Would it work?",
    "Relax the body, reward what you want to see, and ignore what you don't.",
    ("A child sulks to get her way. Which method does the book call less painful but just as effective?", ["Punish the sulking", "Give in quickly", "Ignore the sulking and reward asking politely"], 2, "The sulking stops paying off, and politeness starts to."),
    title="Relaxation, Rewards and Tokens", art=("tokens", "tokens are collected and exchanged", "Small rewards now, a bigger one later."))
add(5, "introduced by Wolpe", "Terrified of lizards? Start by just thinking about a very small one.",
    "Climb the fear one step at a time, staying relaxed. You can't be deeply calm and afraid at once.",
    ("In systematic desensitisation, where do you begin?", ["With the worst fear", "With the least frightening step", "With a dream"], 1, "You move up only when you can stay relaxed."),
    title="Facing a Fear, Step by Step", art=("fear", "hierarchy of anxiety-provoking stimuli", "One step up, and only when you're calm."))
add(5, "Albert Ellis formulated", "\"Everyone must like me.\" Who says?",
    "It's not only the event that hurts, but the belief about it. Gentle questions loosen the \"musts\" and \"shoulds\".",
    ("In Ellis's ABC analysis, what does B stand for?", ["Behaviour", "Belief", "Blame"], 1, "A is what happened, B is what you believe about it, C is how you end up feeling."),
    art=("abc", "antecedentbelief-consequence|belief-consequence", "Change the middle one, and the last one changes."))
add(5, "most popular therapy presently", "Your body, your thoughts, your surroundings. Why treat only one?",
    "CBT works on all of them, and it's short. Humanistic therapy trusts you to grow once the obstacles are gone.",
    ("CBT combines cognitive therapy with...", ["Hypnosis", "Dream analysis", "Behavioural techniques"], 2, "It changes thoughts and habits together."),
    title="CBT and Humanistic Therapy", art=("cbt", "biological, psychological, and social realms", "CBT works on all three."))
add(5, "propounded the Logotherapy", "Can life still mean something in the worst of circumstances? Frankl said yes.",
    "Logotherapy helps people find meaning and take responsibility, whatever their life is like.",
    ("What is the goal of logotherapy?", ["To help people find meaning", "To remove all stress", "To recall childhood"], 0, "Frankl's own account is in Man's Search for Meaning, which is on your shelf."),
    title="Frankl and the Search for Meaning", art=("flame", "life-threatening circumstances", "Even here, something to live for."))
add(5, "Rogers combined scientific rigour", "Suppose someone accepted you completely, whatever you told them.",
    "Rogers offered empathy and unconditional positive regard, so people feel safe enough to be themselves.",
    ("Unconditional positive regard means...", ["Praising everything you do", "Accepting you whatever you reveal", "Agreeing with you"], 1, "The warmth doesn't depend on what you say or do."),
    art=("regard", "total acceptance of the client", "Accepted as you are."))
add(5, "gestalt means 'whole'", "What if the feeling you're ignoring is the missing piece?",
    "Gestalt therapy brings blocked feelings into awareness. Medicines can help too, under a psychiatrist's care.",
    ("According to the book, who should prescribe medicines for mental disorders?", ["Any therapist", "A psychiatrist", "A pharmacist"], 1, "Psychiatrists are medical doctors. The medicines have side effects that need watching."),
    title="Gestalt Therapy and Medicines", art=("whole", "gestalt means 'whole'", "Gestalt: the whole."))
add(5, "known as catharsis", "You tell someone at last, and feel lighter. Why?",
    "Technique helps. So do the relationship, unburdening yourself, and expecting to get better.",
    ("Letting out bottled-up emotion is called...", ["Catharsis", "Transference", "Modelling"], 0, "It often starts in the very first sessions."),
    title="What Makes Therapy Work", art=("unload", "unburdens the emotional problems", "It was heavy, carrying that alone."))
add(5, "Informed consent needs to be taken", "Breathe in. Notice it. Let the next thought go by.",
    "Therapists owe clients consent, confidentiality and respect. Yoga and meditation are used alongside other treatment.",
    ("In Vipasana, or mindfulness, meditation you...", ["Fix on one mantra", "Watch sensations and thoughts pass", "Breathe very fast"], 1, "There's no fixed object to hold on to. You simply observe."),
    title="Ethics, Yoga and Meditation", art=("sit", "passively observes the various", "Thoughts come. Thoughts go."))
add(5, "taught skills such as candle making", "The symptoms ease. Getting your life back is another job.",
    "Rehabilitation builds work habits, social skills, memory and a trade, so people can live as independently as possible.",
    ("Role play to practise getting on with others is part of...", ["Occupational therapy", "Social skills training", "Vocational training"], 1, "Occupational therapy builds a work routine. Vocational training teaches a job."),
    title="Getting Back to Life", art=("craft", "candle making, paper bag making", "Making something is a way back in."))
add(5, "Describe the nature and scope of psychotherapy", "Think you've got it? Try these.", title="Review Questions")

# ---- Chapter 6: Attitude and Social Cognition ----
add(6, "understand what are attitudes, how they are formed", "Where do your opinions come from? Did you choose them?",
    "This chapter covers how attitudes form, how we judge other people, and when we help them.", title="What This Chapter Covers")
add(6, "memorise a poem and recite it", "You know the poem by heart. Then you see people watching.",
    "Other people change how we act, even when we only imagine them there.",
    ("Working out why somebody behaved as they did is called...", ["Attribution", "Impression formation", "Social inhibition"], 0, "Attribution means assigning a cause to behaviour."),
    title="Explaining Social Behaviour", art=("poem", "recite this poem to an audience", "Same poem. Harder now."))
add(6, "quietly do the following mental exercise", "How many times today did you say \"in my opinion\"?",
    "An opinion is only a thought. An attitude comes with feeling, and a pull towards action.",
    ("What makes an attitude more than an opinion?", ["Other people agree with it", "It is always correct", "It carries feeling and a readiness to act"], 2, "That's why being challenged on an attitude makes you emotional."),
    title="Opinion or Attitude?")
add(6, "Taken together, these three aspects", "You love trees. You know why they matter. Did you plant one?",
    "An attitude has three parts: Affective (feeling), Behavioural (acting) and Cognitive (thinking). They don't always match.",
    ("Feeling angry when a tree is cut down is which part of the attitude?", ["Affective", "Behavioural", "Cognitive"], 0, "Affective means the emotional part."),
    title="The A-B-C of an Attitude", art=("feeldo", "referred to as the A-B-C components", "Feel it, do it, think it."))
add(6, "The valence of an attitude tells us", "For or against is only the first question. How strongly?",
    "Attitudes differ in direction, extremeness, complexity, and how central they are to everything else you think.",
    ("On a 1 to 5 scale, which rating shows the least extreme attitude?", ["1", "5", "3"], 2, "The middle is neutral. 1 and 5 are equally extreme, in opposite directions."),
    title="Four Features of an Attitude", art=("rate", "rating of 3 on the same scale", "Direction is one thing. Distance from the middle is another."))
add(6, "liking for a particular subject because of the teacher", "Did you like the subject, or did you like the teacher?",
    "We learn attitudes by association, by reward and punishment, by watching others, and from the norms around us.",
    ("Children respect elders after seeing their parents praised for it. That's learning by...", ["Association", "Modelling", "Direct reward"], 1, "They learned by observing others, without being rewarded themselves."),
    title="How Attitudes Are Learned", art=("teacher", "qualities get linked to the subject", "The warmth spreads from one to the other."))
add(6, "A driver in the army went", "He was the only one to survive. He went home and changed his village.",
    "Family, school, reference groups, media and personal experience all shape what we think.",
    ("When do reference groups matter most?", ["At the beginning of adolescence", "In old age", "Before age three"], 0, "That's when belonging to a group feels especially important."),
    title="Where Attitudes Come From")
add(6, "still in the formative stage", "Which is easier to change: a fresh opinion, or a lifelong belief?",
    "New attitudes shift easily. Ones that have become your values hardly move.", title="Can Attitudes Change?")
add(6, "proposed by Fritz Heider", "Your friend can't stand something you love. Something has to give.",
    "In Heider's triangle, an odd number of minuses feels wrong, so one of the three attitudes shifts.",
    ("Which triangle is balanced?", ["Two positives and one negative", "Three negatives", "Two negatives and one positive"], 2, "Three positives are balanced too. The other patterns pull towards change."),
    title="Heider's Triangle", art=("pox", "two positives and one negative", "Two pluses and a minus: something has to change."))
add(6, "proposed by Leon Festinger", "\"It's bad for me.\" \"I still eat it.\" Can one head hold both?",
    "When two of our own ideas clash, we feel uneasy, and we change one of them to make them fit.",
    ("What does \"consonant\" mean here?", ["Fitting together logically", "Strongly felt", "Shared by everyone"], 0, "Dissonant is the opposite: out of tune."),
    title="Cognitive Dissonance", art=("clash", "out of tune", "Two ideas that won't sit together."))
add(6, "very boring experiment, a group", "Paid $1 or $20 to tell a lie. Who ended up believing it?",
    "The $1 group came to believe their own lie, because the money was too small to explain why they'd told it.",
    ("Why didn't the $20 group change their minds?", ["They forgot the task", "The money explained the lie", "They enjoyed it more"], 1, "They had a good enough reason, so there was no dissonance to fix."),
    title="Telling a Lie for Twenty Dollars", art=("dollar", "more interesting than the", "The smaller payment changed more minds."))
add(6, "highly credible source", "Scare people enough and they'll listen. Or will they?",
    "Mild, less central attitudes shift most easily. Trusted sources persuade. Too much fear makes people switch off.",
    ("What happens when a message is too frightening?", ["It works best", "It works only on children", "People turn away from it"], 2, "Some fear helps. Too much, and the message stops getting in."),
    title="What Makes Attitudes Change?", art=("toomuch", "generates too much fear", "A little fear persuades. A lot doesn't."))
add(6, "cooking food in a pressure cooker", "\"Save on gas\" or \"care for your family\"? Which advert gets you?",
    "Messages can go to the head or to the heart. Talking face to face usually beats a leaflet.",
    ("Who changes their attitude more easily?", ["People with low self-esteem", "People with strong prejudices", "People who are very sure of themselves"], 0, "Less confidence in your own view makes it easier for others to move it."),
    title="Head or Heart?", art=("cooker", "major concern \\(emotional appeal\\)", "One pot, two ways to sell it."))
add(6, "Richard LaPiere", "The hotels said no by letter. What did they do at the front desk?",
    "What people say and what they do can differ. Strong, central attitudes with no outside pressure predict best.",
    ("What did LaPiere find?", ["Hotels refused in person but not by letter", "Most refused by letter, though they'd served the couple", "Letters and behaviour matched"], 1, "The stated attitude didn't match how people actually behaved."),
    title="Do We Do What We Believe?", art=("hotel", "would give accommodation to Chinese guests", "In writing, no. At the door, yes."))
add(6, "discovered that they liked the experiment", "Can you find out what you think by watching what you do?",
    "Sometimes behaviour comes first, and the attitude follows.", title="When Behaviour Comes First")
add(6, "Scapegoating: This", "Times are hard. Who gets the blame?",
    "Prejudice is the attitude. Discrimination is acting on it. It is learned, and it can turn a weak group into a scapegoat.",
    ("Which one is the behaviour?", ["Stereotype", "Prejudice", "Discrimination"], 2, "The stereotype is the idea, prejudice adds the feeling, discrimination is what people do."),
    title="Prejudice and Discrimination", art=("blame", "places the blame on a minority", "Easier than looking for the real cause."))
add(6, "Increasing intergroup contact allows", "Put two hostile groups in a room. Will they get on?",
    "Contact helps when the groups work together, get to know each other, and have equal status.",
    ("When is contact between groups likely to fail?", ["When they cooperate", "When one has more power", "When they talk closely"], 1, "The two groups should not differ in power or status."),
    title="Handling Prejudice", art=("mingle", "discovery of positive qualities", "Working together, as equals."))
add(6, "A schema is defined as", "You've never met anyone from group G. So why do you already have a view?",
    "Schemas are mental shortcuts. When one is about a group of people and allows no exceptions, it's a stereotype.",
    ("What is a schema for?", ["Processing information faster, with less effort", "Remembering faces", "Hiding feelings"], 0, "It saves work, but it can also mislead you."),
    title="Schemas and Stereotypes", art=("label", "do not allow for exceptions", "One label, stuck on everybody."))
add(6, "The person who forms the impression is called", "You've met someone for ten seconds. What have you already decided?",
    "Impression formation is getting an idea of the person. Attribution goes further and explains why they acted that way.", title="Perceiver and Target")
add(6, "known as the recency effect", "Tidy and punctual. So, hard-working too? Says who?",
    "First information usually counts most. And one good quality makes us assume others.",
    ("Assuming a tidy person must also be hard-working is...", ["The primacy effect", "The halo effect", "The recency effect"], 1, "One good quality casts a glow over the rest."),
    title="First Impressions", art=("firstcard", "called the primacy effect", "The first thing you hear carries the most weight."))
add(6, "Bernard Wiener", "Someone snaps at you. Bad temper, or a bad day?",
    "We tend to blame the person and overlook the situation. That's the fundamental attribution error.",
    ("The fundamental attribution error means giving too much weight to...", ["Luck", "The situation", "The person's own character"], 2, "We overrate internal causes and underrate the situation."),
    title="Why Did They Do That?", art=("cause", "external, situational cause", "Inside the person, or in the situation?"))
add(6, "This is called the actor-observer effect", "I passed because I worked hard. You passed because it was easy.",
    "We explain our own results kindly, and other people's less so.",
    ("You fail a test. How are you most likely to explain it?", ["Low ability", "Lack of effort", "A hard test or bad luck"], 2, "For ourselves, failure usually gets an outside cause."),
    title="Me and Everyone Else", art=("marks2", "attribute it to your own ability", "The same marks, explained two ways."))
add(6, "Norman Triplett observed", "Cyclists go faster with someone to race. Why?",
    "An audience improves what you already do well, and spoils what is new or hard.",
    ("When does an audience make performance worse?", ["When the task is new or complex", "When the task is easy", "When everyone is friendly"], 0, "Fear of making mistakes in front of others wins out."),
    title="Better or Worse With an Audience?", art=("race2", "cyclists racing with each other", "Company makes you quicker, at things you know well."))
add(6, "which means doing something for or thinking about", "They gave a fortune to charity, for the photo. Does that count?",
    "Pro-social behaviour helps someone else, freely, at some cost, and expects nothing back.",
    ("Which one is pro-social behaviour?", ["Donating to get into the newspaper", "Quietly helping a stranger, though it makes you late", "Helping because you were ordered to"], 1, "It's willing, it costs something, and nothing is expected in return."),
    title="Helping Others", art=("give", "without any self-interest", "Nothing expected back."))
add(6, "Baba Saheb Amte", "A crowd sees the accident. Nobody moves. Why?",
    "Empathy and good examples increase helping. A bad mood, or too many bystanders, reduces it.",
    ("When is an accident victim more likely to be helped?", ["When a crowd has gathered", "When the bystanders are busy", "When there is one bystander"], 2, "Alone, you can't assume somebody else will do it."),
    title="Who Helps, and When?", art=("bystander", "Each person thinks that it is not", "Everyone is waiting for someone else."))
add(6, "Actor-observer effect, Arousal", "Everything in this chapter, in a few swipes.", title="Key Terms and Summary")
add(6, "Your friend eats too much junk food", "Think you've got it? Try these.", title="Review Questions and a Survey")
add(6, "how well you and your best friend know", "Does your best friend see you the way you do?", title="Try It: How Well Do You Know Each Other?")

# ---- Chapter 7: Social Influence and Group Processes ----
add(7, "Have you ever been away to a place", "Away from family, school and friends. What did you miss?",
    "Groups support us and shape us, and we can change them too.", title="Why Groups Matter")
add(7, "drops an important catch", "Fifty people at a bus stop. Is that a group?",
    "A group shares goals, roles and norms, and its members depend on each other. A crowd just happens to be there.",
    ("What makes a group different from a crowd?", ["Its size", "Its members depend on each other", "They stand close together"], 1, "Interdependence, roles and norms make a group."),
    title="What Is a Group?", art=("linked", "will have consequence for the entire team", "On the left, a crowd. On the right, a group."))
add(7, "Mob behaviour is characterised by", "An audience sits quietly. What turns it into a mob?",
    "In a team, everyone feels responsible. An audience only watches, until it becomes a mob that acts as one.",
    ("In a team, who is responsible for the work?", ["All of the members", "Only the leader", "The audience"], 0, "In an ordinary group the leader holds the responsibility. In a team, everyone does."),
    title="Teams, Audiences and Mobs")
add(7, "There is power in the majority", "What do you get from a group that you can't get alone?",
    "Groups give security, status, self-esteem, belonging, knowledge, and goals you couldn't reach alone.",
    title="Why Do People Join Groups?", art=("lift", "cannot be attained individually", "Too heavy for one."))
add(7, "Proximity: Just think", "Would your best friend be your friend if you had grown up in another town?",
    "We form groups with people who are near us, like us, or want the same thing.",
    ("Why do we like people who agree with us?", ["They are more intelligent", "They live nearby", "They make us feel we're right"], 2, "Agreement validates our own opinions."),
    title="How Groups Form", art=("near", "not living in the same colony", "Often, it starts with who lives next door."))
add(7, "Tuckman suggested", "Every new group has a fight in it. When does it come?",
    "Forming, storming, norming, performing, adjourning: meet, clash, agree, work, part.",
    ("At which stage do members argue over who does what?", ["Storming", "Norming", "Forming"], 0, "Storming is the conflict. Norming settles the rules after it."),
    title="Five Stages of a Group", art=("stages", "five developmental sequences", "The usual order, though groups do skip and go back."))
add(7, "Roles are socially defined expectations", "Nobody ever said the rule aloud. Everybody follows it.",
    "Roles say what is expected of a person in a position. Norms are the group's unspoken rules.",
    ("A group's \"unspoken rules\" are its...", ["Roles", "Status", "Norms"], 2, "Roles belong to positions. Norms apply to the whole group."),
    title="Roles and Norms")
add(7, "Irving Janis", "Everyone agreed. Everyone was wrong. How does that happen?",
    "In very close groups, people hide their doubts to keep the peace. Inviting disagreement prevents it.",
    ("What helps to prevent groupthink?", ["Rewarding disagreement and critical thinking", "Keeping outsiders away", "Deciding quickly"], 0, "Outside experts and alternative plans help too."),
    title="Groupthink", art=("yesyes", "No one expresses dissenting opinion", "One of them has doubts, and keeps quiet."))
add(7, "In a primary group, there is a face-to-face", "You didn't choose your family. You did choose your club.",
    "Primary groups are given, close and warm. Secondary groups are chosen, less personal, and easier to leave.",
    ("Which is a secondary group?", ["Your family", "A political party", "Your religion"], 1, "You join a party by choice, and you can leave it."),
    title="Primary and Secondary Groups")
add(7, "A university is an example of a formal", "\"We\" are all different. \"They\" are all the same. Really?",
    "Formal groups run on rules, informal ones on closeness. We favour our ingroup over the outgroup.",
    ("The word \"they\" usually points to...", ["The ingroup", "The outgroup", "A formal group"], 1, "\"We\" is the ingroup, and it usually gets the kinder judgement."),
    title="Formal and Informal, We and They", art=("wethey", "one is categorising people as similar or different", "One line on the ground is enough."))
add(7, "Vassily Kandinsky", "They were split up over a painting. That was enough to take sides.",
    "Even a meaningless label made the boys favour their own group.",
    ("What did Tajfel's boys know about the others in their group?", ["Their names and faces", "Only a code number and the group", "Their school marks"], 1, "The bond was flimsy, and they still favoured their own side."),
    title="The Smallest Possible Group", art=("twopics", "children favoured their own group", "Two paintings. Two teams, just like that."))
add(7, "tug-of-war", "In a tug-of-war, who's only pretending to pull?",
    "When no one can see your share, you try less. Making each person's effort visible fixes a lot of it.",
    ("In the clapping study, as the group got bigger...", ["Everyone clapped louder", "The total noise fell", "Each person made less noise"], 2, "The total went up, but each person's share went down."),
    title="Social Loafing", art=("tug", "how much force each member", "Somebody here is just holding the rope."))
add(7, "whether a school has to be established", "Talk it over with people who agree with you. What happens to your view?",
    "Discussion pushes a group further the way it was already leaning.",
    ("After discussion, a group's first position usually becomes...", ["Stronger", "Weaker", "Neutral"], 0, "New arguments, approval and a sense of 'us' all push the same way."),
    title="Group Polarisation", art=("polar", "referred to as group polarisation", "A little apart before. Far apart after."))
add(7, "re-administer the attitude scale", "Can a discussion harden a class? Here's how to test it.", title="Try It: Assessing Polarisation")
add(7, "Kelman distinguished", "Your friends want your signature. You disagree. Do you sign?",
    "Conformity follows the norm, compliance answers a request, obedience answers an order.",
    ("Which is the most direct form of influence?", ["Conformity", "Compliance", "Obedience"], 2, "It's an order from someone in authority. Conformity is the most indirect."),
    title="Conformity, Compliance, Obedience", art=("direct", "Obedience is the most direct", "From a silent nudge to a straight order."))
add(7, "Following the norm is, thus, the simplest", "\"What will people say?\" How much of your life does that run?",
    "We follow norms because they make things clear, spare us disapproval, and seem likely to be right.",
    title="Why Do We Conform?", art=("whatsay", "simplest way of avoiding disapproval", "The question that keeps most of us in line."))
add(7, "asked to concentrate on a point of light", "A light in a dark room. How far did it move? It didn't.",
    "Sherif's participants judged a light that never moved, and their answers drifted towards the group's average.",
    ("What did the light really do?", ["Moved slowly", "Stayed still", "Went on and off"], 1, "It only seemed to move, yet the group still built a norm about it."),
    title="The Light That Never Moved", art=("darkroom", "point of light actually did not move", "Watch it long enough and it seems to drift."))
add(7, "Size of the minority", "Everyone disagrees with you. Then one person takes your side.",
    "We conform more in public and when there's a right answer, and less when even one other person dissents.",
    ("When is conformity lower?", ["When answers are private", "When answers are public", "When everyone else agrees"], 0, "A secret ballot takes the pressure off."),
    title="What Makes Us Conform?", art=("ally", "another participant who starts agreeing", "One ally changes a lot."))
add(7, "67 per cent subjects", "The answer is obvious. Five people say something else. Now what?",
    "Asch's subjects often gave an answer they could see was wrong, just because the others had.",
    ("How many real subjects were in each group of seven?", ["Seven", "One", "Three"], 1, "The other six were working with the experimenter."),
    title="The Asch Experiment", art=("lines", "equal to the standard line", "Which one matches? Now imagine five people saying A."))
add(7, "The foot-in-the-door technique", "\"Just one small favour.\" Where have you heard that before?",
    "Start small and ask for more, start huge and settle for less, or set a deadline.",
    ("They ask for something huge, you refuse, then they ask for what they really wanted. That's...", ["Door-in-the-face", "Foot-in-the-door", "The deadline technique"], 0, "Foot-in-the-door goes the other way, from small to big."),
    title="Three Ways to Get a Yes", art=("askbig", "the other person has already complied", "The small yes makes room for the big one."))
add(7, "Milgram conducted an experiment", "How far would you go because someone in charge told you to?",
    "65 per cent obeyed to the end, although they believed they were hurting someone. The shocks weren't real.",
    ("Why does authority work so gradually?", ["People enjoy orders", "Small orders lead on to bigger ones", "Orders are always fair"], 1, "Obeying a small order commits you, and the next is only slightly bigger."),
    title="Obedience", art=("sixtyfive", "65 per cent showed total obedience", "65 in every 100 went all the way."))
add(7, "croak like a frog", "Would a junior class croak like frogs because you told them to?", title="Try It: Obedience in Daily Life")
add(7, "In a relay race, victory depends", "Six people run the 100 metres. In the relay, who wins?",
    "In competition I win only if you lose. In cooperation we both get there, or neither does.",
    ("What did Deutsch find in the cooperative groups?", ["More rivalry", "Less work done", "More friendliness and coordination"], 2, "They also accepted each other's ideas more."),
    title="Cooperate or Compete?", art=("relay", "collective performance of all members", "My run only counts if you run too."))
add(7, "The water supply of both groups", "Two camps at war. Then the water stopped.",
    "Matches made Sherif's boys enemies. A problem they could only solve together brought them round.",
    ("A superordinate goal is one that...", ["Only the strongest can reach", "The leader sets", "Both groups want and neither can reach alone"], 2, "It lowered the hostility between the two groups."),
    title="The Summer Camp", art=("camp", "helped each other to overcome", "One broken pipe, and both camps need it."))
add(7, "How do you feel when India wins", "India wins, and you feel proud. You weren't even playing.",
    "Part of who you are comes from your groups. That gives you pride, and sometimes a low view of outsiders.",
    ("\"I am an Indian\" is part of your...", ["Social identity", "Personal identity", "Status"], 0, "Social identity comes from the groups you belong to."),
    title="Who Am I?", art=("whoami", "Have you ever asked the question", "Some answers are only yours. Some you share."))
add(7, "relative deprivation", "You were happy with yours, until you saw theirs.",
    "Groups clash over poor communication, unfair comparison, a sense of superiority, and old injuries.",
    ("Relative deprivation comes from...", ["Being poor", "Comparing your group with another", "Losing a war"], 1, "It's the comparison that hurts, whatever you actually have."),
    title="Why Groups Clash", art=("compare", "perceive that they do not have", "Enough, until you look across."))
add(7, "Gardner Murphy", "It began with name-calling. How did it get this far?",
    "Conflict feeds itself: less talk, less trust, bigger differences, wider issues.",
    ("What tends to happen to communication once conflict begins?", ["It gets worse", "It gets clearer", "It stays the same"], 0, "Then suspicion fills the gap."),
    title="How Conflict Grows", art=("snowball", "progression along a continuum", "Small at the top of the hill."))
add(7, "Redrawing group boundaries", "How do you turn \"us and them\" into just \"us\"?",
    "Shared goals, contact, empathy, wider boundaries, and negotiation all bring conflict down.",
    ("Who can make a decision that settles the dispute?", ["A mediator", "Either side", "An arbitrator"], 2, "A mediator helps both sides agree. An arbitrator hears them and decides."),
    title="Resolving Conflict", art=("bigger", "belonging to a common group", "Draw a bigger circle."))
add(7, "Arbitration, Cohesiveness", "The last two ways to calm a conflict, then the whole chapter in brief.", title="Key Terms and Summary")
add(7, "Tuckman's stage model help", "Think you've got it? Try these.", title="Review Questions")

# ---- Chapter 8: Psychology and Life ----
add(8, "pro-environmental behaviour helps to deal", "Noise, crowds, poverty, violence. What can psychology do about them?",
    "This chapter takes psychology outdoors, to the places and problems we live with.", title="What This Chapter Covers")
add(8, "Can a tree be your", "Can a tree be your best friend?",
    "The natural environment is what people haven't touched. The built environment is everything we've made in it.",
    ("Which one is part of the built environment?", ["A wild forest", "A park with an artificial pond", "A mountain top"], 1, "If people designed it, it's built, however green it looks."),
    title="People and Their Surroundings", art=("grown", "is the built environment", "Grown, and built."))
add(8, "psychologist named Stokols", "Is nature the background, a toolbox, or something sacred?",
    "Nature hardly matters, nature is for our use, or nature is to be respected: three ways to see it.",
    ("Which view treats the environment as something to respect, not exploit?", ["Minimalist", "Instrumental", "Spiritual"], 2, "The book links the traditional Indian view with this one."),
    title="Three Ways to See Nature", art=("views3", "traditional Indian view about the environment", "Three ways of standing next to the same tree."))
add(8, "The Bishnois, a small community", "They put their arms around the trees, so nobody could cut them down.",
    "The Bishnois and the Chipko movement protected trees with their own bodies.",
    ("What does \"chipko\" mean?", ["Sticking to, or hugging", "Cutting", "Planting"], 0, "People held on to the trees to save them."),
    title="The People Who Hugged Trees", art=("hug", "literally means 'sticking to'", "To cut the tree, you'd have to go through them."))
add(8, "geometric illusion", "Can the shape of your house change what your eyes see?",
    "Where we live shapes how we see, how we feel, how we work, and even how much we cooperate.",
    ("Why did people living in circular huts show less error in the illusion?", ["They had better eyesight", "They'd practised it", "They weren't used to angular walls"], 2, "City people live among corners, and the illusion depends on them."),
    title="How Surroundings Shape Us", art=("hut", "live in houses with angular walls", "The two lines are equally long. Your walls may be fooling you."))
add(8, "chlorofluorocarbons", "We changed nature to make life better. Did it work?",
    "What we do to air, water and forests comes back to us. Noise, pollution and crowding are stressors we made.",
    title="What We Do to Nature", art=("back", "worsening the quality of life", "It comes back round."))
add(8, "Three characteristics of noise", "You can sleep through a fan. So why not a dripping tap?",
    "Noise hurts most when it's loud, unpredictable and out of your control, and when the task is hard.",
    ("Which noise disturbs hard work the most?", ["Steady and soft", "Sudden, loud and beyond your control", "Loud, but you can switch it off"], 1, "Being able to switch it off cuts down the mistakes."),
    title="Noise", art=("din", "requires full concentration, then intense", "Hard task, sudden noise: the worst pairing."))
add(8, "Bhopal gas tragedy", "Can dirty air make you anxious, as well as ill?",
    "Pollution harms attention, mood and memory as well as the body.",
    ("Compared with a residential area, people in Kolkata's industrial area reported...", ["More tension and anxiety", "Better concentration", "No difference"], 0, "Pollution showed up in how they felt."),
    title="Pollution", art=("smoke", "reported greater tension and anxiety", "The same city. A different state of mind."))
add(8, "fifteen persons trying to squeeze", "Fifteen people in four seats. Fifteen people in a hall. Which one is crowded?",
    "Crowding is a feeling, tied to density. At a wedding the same crush can be fun.",
    ("Crowding, as psychologists use the word, is...", ["Any large number of people", "The discomfort of too many people in the space", "A public meeting"], 1, "The number alone doesn't decide it. Density does, and so does the occasion."),
    title="What Is Crowding?", art=("fifteen", "Place the same fifteen persons", "Fifteen here. Fifteen there."))
add(8, "in a study of rats", "What happens when there are too many in one room, for too long?",
    "Crowding can bring aggression and poorer performance, but people used to it cope better.",
    ("Who is likely to have more crowding tolerance?", ["Someone who has always lived alone", "Someone from a small family in a big house", "Someone from a large family in a small house"], 2, "Growing up with many people around builds tolerance."),
    title="What Crowding Does")
add(8, "Edward Hall, an anthropologist", "How close is too close?",
    "We each carry a space around us. When strangers are pushed into it, we get uncomfortable.",
    title="Personal Space")
add(8, "Public distance \\(10 feet to infinity\\)", "There's an empty chair next to a stranger. Do you take it?",
    "Intimate, personal, social, public: we keep four distances, depending on who it is and why we're there.",
    ("You're talking to a good friend. How far apart are you, usually?", ["10 feet or more", "4 to 10 feet", "18 inches to 4 feet"], 2, "That's personal distance. Social distance is for formal situations."),
    title="Four Distances", art=("zones", "distance of an audience from a public speaker", "Closest in the middle, strangers further out."))
add(8, "Show the following diagrams", "Where you sit says something about who's across the table.", title="Try It: Where Would You Sit?")
add(8, "immediate reaction to a disaster", "The water has gone down. What stays behind in the mind?",
    "Survivors go through shock, then reactions in body, feelings, thinking and relationships. Help makes recovery possible.",
    ("What is commonly the first reaction to a disaster?", ["Disorientation", "Anger", "A positive outlook"], 0, "It takes time to understand what has happened."),
    title="Natural Disasters")
add(8, "When cyclones or high tides are predicted", "First food, clothes and shelter. Then what?",
    "Warnings, safety measures, then care for the mind. Believing \"I can come through this\" matters.",
    ("What does self-efficacy mean?", ["Working fast", "Believing that you can do it", "Being on your own"], 1, "It's one of the key attitudes to build in survivors."),
    title="After the Disaster", art=("rebuild", "very first step involves providing material relief", "One thing at a time."))
add(8, "Saying 'no' to plastics", "One person's rubbish. Does it make any difference?",
    "Less honking, sorted rubbish, more trees, less plastic: small actions, if the whole community joins in.",
    ("Why separate kitchen waste from plastic?", ["It weighs less", "Kitchen waste can be composted", "Plastic smells"], 1, "Biodegradable waste goes back to the soil. Plastic doesn't."),
    title="Looking After the Environment", art=("bins", "separation of biodegradable garbage", "Two bins are a good start."))
add(8, "poverty is not merely an economic problem", "Poverty and violence. Are they only about money and law?",
    "Both have psychological causes, and psychological costs.", title="Psychology and Society")
add(8, "both a cause and a consequence of poverty", "Two children, equally able. Only one gets through the door.",
    "Poverty is a real shortage. Deprivation is the feeling of having less than you deserve. Discrimination keeps both going.",
    ("How does deprivation differ from poverty?", ["It is a feeling of having got less than you deserve", "It is measured in calories", "It only affects the poor"], 0, "Someone who isn't poor can feel deprived too."),
    title="Poverty and Discrimination", art=("doorway", "kept away from opportunities", "The same ability. Not the same door."))
add(8, "smaller immediate rewards", "When tomorrow is uncertain, why wait for it?",
    "Long hardship can wear down hope, health and performance. The circumstances do this, not a lack of ability.",
    ("Why might someone choose a small reward now over a bigger one later?", ["They can't count", "The future feels too uncertain", "They dislike big rewards"], 1, "If you can't rely on tomorrow, taking it today makes sense."),
    title="What Poverty Does to a Person")
add(8, "Poverty begets poverty", "Little money, poor health, little schooling, no good job, little money.",
    "Poverty has many causes, and it runs in a circle that is hard to leave without help.",
    ("What is the poverty cycle?", ["A yearly rise and fall in prices", "Each disadvantage leading to the next, and back again", "Moving from village to city"], 1, "Low income leads to poor health and schooling, and those lead back to low income."),
    title="Causes of Poverty", art=("circle4", "lack of education, and lack of skills", "Each one leads to the next."))
add(8, "The concept of 'Antyodaya'", "Who should be helped first? The last person in the line.",
    "Education, work, small loans and dignity help people break the cycle, without making them dependent.",
    ("What does Antyodaya mean?", ["A small loan", "A village council", "The rise of the last person"], 2, "It starts with the poorest and most disadvantaged."),
    title="Reducing Poverty", art=("lastup", "'last person' in society", "Start at the back of the line."))
add(8, "kicking a motorbike", "They kick the bike hard. Is that aggression, or just a bad starter?",
    "Aggression means wanting to do harm. It can be a tool to get something, or come out of anger.",
    ("A bully hits a boy to take his chocolate. What kind of aggression is that?", ["Instrumental", "Hostile", "Displaced"], 0, "The goal is the chocolate. In hostile aggression, hurting is the goal."),
    title="Aggression and Violence")
add(8, "John Dollard along with", "A bad day at work. Why does the family pay for it?",
    "Biology, upbringing and frustration can all feed aggression, and it often lands on someone weaker.",
    ("Taking out your anger on someone weaker is called...", ["Modelling", "Displacement", "Arousal"], 1, "The anger moves away from its real cause to a safer target."),
    title="Where Aggression Comes From", art=("passon", "This phenomenon has been called displacement", "It gets passed down to whoever can't hit back."))
add(8, "such as Albert Bandura", "Who taught you how to be angry?",
    "Aggression is largely learned: by being rewarded for it, and by watching others.",
    ("What makes violence on screen more likely to end in real aggression?", ["Being provoked, with weapons at hand", "Watching alone", "A small screen"], 0, "Watching isn't the whole story. The situation matters."),
    title="Learning Aggression", art=("copytv", "may start imitating that behaviour", "Children copy what they see."))
add(8, "Portraying aggression as heroic", "Does hitting a child for hitting teach them not to hit?",
    "Don't reward it, don't model it, and make society fairer. Peace has to be built as well.",
    ("Why avoid showing aggression as heroic?", ["It bores people", "It costs too much", "People learn by watching"], 2, "It sets the stage for learning through observation."),
    title="Reducing Violence")
add(8, "Satyagrah in its essence", "\"The courage to face death without revenge.\" Is that weakness?",
    "For Gandhi, non-violence was active strength. The section then turns to health, which covers body, mind and spirit.",
    ("In traditional Indian and Chinese thinking, good health comes from...", ["A machine without blockages", "A balance of elements in the body", "Strong medicine"], 1, "The machine is the Western picture given in the book."),
    title="Gandhi on Non-violence, and What Health Is", art=("poise", "harmonious balance of various elements", "Health as balance."))
add(8, "quick to seek doctor's help", "Two people have the same fever. Only one goes to the doctor.",
    "What we believe about an illness, how we live, and our culture all affect our health.",
    ("Why is medical advice for women often delayed, according to this section?", ["They are ill less often", "They are less valued, or thought to be hardy", "They live further away"], 1, "Social beliefs, not biology, cause the delay."),
    title="What Shapes Our Health")
add(8, "about forty years ago a serious debate", "One more episode. What is it doing to you?",
    "TV can teach and it can distract. Studies disagree on violence, but unlimited watching isn't wise.",
    ("What did the studies on TV violence find overall?", ["It always makes children violent", "It never matters", "The results are mixed"], 2, "Some found a link, some said other factors are needed, and some found the opposite."),
    title="What Television Does", art=("tvtime", "children spend huge amounts of time", "Hours have to come from somewhere."))
add(8, "Crowding tolerance, Crowding, Disaster", "Everything in this chapter, in a few swipes.", title="Key Terms and Summary")
add(8, "What are the salient features of crowding", "Think you've got it? Try these.", title="Review Questions")
add(8, "NGOs working in the field of environment", "For teachers: ways to bring this chapter to life.", title="Notes for Teachers")

# ---- Chapter 9: Developing Psychological Skills ----
add(9, "need to develop skills among psychologists", "Could you do a psychologist's job? Here's what it takes.",
    "This last chapter is about skills: watching, listening, testing, interviewing and counselling.", title="What This Chapter Covers")
add(9, "Webster dictionary", "Schools want psychologists. So do armies and sports teams. Why?",
    "Psychology is both a science and a service. A skill is something you gain by training and experience.",
    ("In psychology, a \"client\" can be...", ["Only a patient", "Only someone who pays", "A person, a group or an organisation"], 2, "Anyone who seeks a psychologist's help with a problem."),
    title="Psychology as a Profession")
add(9, "everyday amateur psychology", "Everybody thinks they're a bit of a psychologist. Are they?",
    "Common sense often misfires. Professionals test their ideas, and need general, observational and specific skills.",
    ("What separates a real psychologist from an amateur?", ["Scientific training and professional values", "Using difficult words", "Being good at guessing"], 0, "They take the problem to the laboratory or the field before they answer."),
    title="Real and Amateur Psychologists", art=("guess", "addresses the problem at the scientific level", "One guesses. The other checks."))
add(9, "intellectual curiosity and flexibility", "Clever isn't enough. What else does this work ask of you?",
    "Listening, clear thinking, emotional balance, honesty, expression, self-reflection and good personal habits.",
    ("Staying calm when things are unclear is which kind of skill?", ["Expressive", "Affective", "Cognitive"], 1, "Affective skills are about handling emotion and uncertainty."),
    title="Personal and Intellectual Skills")
add(9, "Participant Observation is the variation", "Want to know how shoppers behave? Watch them, or get a job there.",
    "Naturalistic observation watches from outside. Participant observation joins in.",
    ("Taking a part-time job in the shop so you can study its customers is...", ["Participant observation", "Naturalistic observation", "An interview"], 0, "The observer becomes a member of the setting."),
    title="Learning to Observe", art=("inout", "becoming an active member", "Looking in, or joining in."))
add(9, "Its major advantage is that it allows", "People change when they know they're being watched. So what did you see?",
    "Observation shows real behaviour, but feelings, routine and the observer's presence can distort it.",
    ("What is one weakness of observation?", ["It only works in a laboratory", "Your presence may change what people do", "It needs expensive machines"], 1, "That can defeat the whole purpose."),
    title="Is Watching Reliable?")
add(9, "Learning how to be an effective communicator", "What's the skill you'll use every single day of your life?",
    "Communication is sending, receiving and understanding messages, with words or without.", title="Specific Skills")
add(9, "Communication is irreversible", "You said it. Now try to take it back.",
    "Communication keeps changing, never stops, can't be undone, and always goes both ways.",
    ("Talking to yourself about a decision is which kind of communication?", ["Interpersonal", "Public", "Intrapersonal"], 2, "Intra means within. Inter means between people."),
    title="What Communication Is Like", art=("spill", "once we send a message we cannot take it back", "You can say sorry. You can't put it back."))
add(9, "Do you have an extra pen", "\"Can I borrow a pen?\" How many things had to go right for that to work?",
    "You encode an idea, send it through a channel, and the other person decodes it. Feedback shows it landed.",
    ("Turning a message you've received back into meaning is called...", ["Encoding", "Decoding", "Channelling"], 1, "Encoding is putting the idea into a message. Decoding is making sense of it."),
    title="How a Message Travels", art=("sendit", "indicated that the message was successfully received", "Idea, words, idea again."))
add(9, "Hearing and listening are not the same", "You heard every word. Did you listen?",
    "Hearing is what your ears do. Listening adds attention, meaning and a response.",
    ("Which one is only biological?", ["Listening", "Hearing", "Paraphrasing"], 1, "Hearing is just one part of listening."),
    title="Hearing Isn't Listening", art=("ear", "It is only a part of listening", "The ear is just the beginning."))
add(9, "constantly whispering to her", "A whisper in front, a buzz in the speakers, an exam tomorrow. What was the film about?",
    "Divided attention loses the message. Repeating it in your own words shows whether you got it.",
    ("Paraphrasing means...", ["Saying the exact words back", "Restating the idea in your own words", "Replying quickly"], 1, "If you can't restate it, you probably didn't quite get it."),
    title="Attention and Paraphrasing", art=("pulls", "attention is being pulled in different directions", "Everything wants a piece of you."))
add(9, "categorising system for the word 'cheese'", "I say \"cheese\". What just appeared in your mind?",
    "We fit what we hear into categories we already have. Culture shapes how we listen, and bodies speak too.",
    ("In this section, mindfulness means...", ["Thinking of many things", "Giving full attention to what you are doing", "Emptying your mind"], 1, "It lengthens attention and makes for better listening."),
    title="Making Sense of What You Hear", art=("cheese", "relate the word 'cheese'", "One word, and a whole drawer opens."))
add(9, "crossing arms over the chest", "Crossed arms. Are they angry, shy, or only cold?",
    "Never read one signal alone. Look at the whole cluster, and at how the person usually is.",
    ("How should you read body language?", ["As a cluster of signals", "One gesture at a time", "Only by the eyes"], 0, "The same crossed arms can mean quite different things."),
    title="Listening Tips and Body Language", art=("arms", "tightened body muscles, a set clenched jaw", "The same arms. Look at the rest."))
add(9, "from the time of Galton", "Can a test tell who'll be good at the job?",
    "Tests measure how people differ. They need objectivity and proof that they predict what they claim to.",
    title="Psychological Testing Skills")
add(9, "The standardisation sample", "Who was this test tried out on? People like you?",
    "Before using a test, know its purpose, its error, whom it was built for, and what it can't do.",
    ("Who may use a psychological test?", ["Anyone with the manual", "Any teacher", "A psychologist trained in testing"], 2, "And they must follow the manual strictly."),
    title="Before You Use a Test")
add(9, "purposeful conversation between two or more", "An interview is just a chat, isn't it? Not quite.",
    "An interview has a purpose and three parts: an opening to put people at ease, the body, and the closing.",
    ("What is the opening of an interview for?", ["Asking the hardest question", "Making the person comfortable", "Summing up"], 1, "That's called building rapport."),
    title="Interviewing", art=("three3", "opening, the body, and the closing", "Warm up, ask, wrap up."))
add(9, "They are explicit and require specific", "\"You do like it here, don't you?\" What's wrong with that question?",
    "The way you ask shapes the answer. Leading questions push, open ones let people talk.",
    ("\"How happy were you with your job on the whole?\" is...", ["Bipolar", "Leading", "Open-ended"], 2, "It names the topic and leaves the answer to you."),
    title="Kinds of Questions", art=("askways", "encourages a response in favour", "Three questions, three amounts of room to answer."))
add(9, "getting into a wrong vocation", "What does the wrong job do to a person?",
    "Work that fits you spills over into the rest of life. Counselling looks at how the client feels about the problem.",
    ("What does a counsellor focus on most?", ["The client's feelings and view of the problem", "The objective facts", "Finding the culprit"], 0, "The person matters more than the bare facts."),
    title="What Is Counselling?", art=("peg", "does not have requisite aptitude", "Nothing's wrong with the peg. It's the wrong hole."))
add(9, "Counselling is not giving advice", "A counsellor won't tell you what to do. So what are they for?",
    "Counselling is voluntary, private and free of judgement. It isn't advice, persuasion or handing out information.",
    ("Which is true of counselling?", ["It is voluntary", "It is mainly advice", "It is the same as an interview"], 0, "The client chooses to come, and is never forced."),
    title="What Counselling Is, and Isn't", art=("notthat", "Counselling is not giving advice", "Less telling. More listening."))
add(9, "A will act as a counsellor", "Can you repeat what your friend just said, feelings included?",
    "A good counselling relationship is practice for better relationships everywhere else.",
    title="Building Helpful Relationships")
add(9, "also called 'significant others'", "There's the you that you know, and the you that others see.",
    "Good helpers are authentic, accept people, feel with them, and check that they've understood.",
    ("In this section, authenticity means...", ["Always being cheerful", "Agreeing with the client", "Acting in line with what you value and feel"], 2, "What shows on the outside matches what is inside."),
    title="Four Qualities of a Good Helper", art=("iandme", "different from your own self-perception", "I, and me."))
add(9, "thrown in a big basket", "Write down your worst fear. Now hear a stranger read it out.",
    "Sharing fears shows how common they are. And counsellors work under a strict code of ethics.",
    ("What's the difference between sympathy and empathy here?", ["There isn't one", "In sympathy you play the saviour", "Empathy is for strangers only"], 1, "Empathy steps into the other person's shoes and doesn't look down."),
    title="Confronting Fear, and Ethics", art=("basket", "have been read", "It turns out you weren't the only one."))
add(9, "Open mindedness", "The last stretch: the code of ethics, then the whole chapter in brief.", title="Key Terms and Summary")
add(9, "What are the generic skills", "That's the whole book. Try these last ones.", title="Review Questions")