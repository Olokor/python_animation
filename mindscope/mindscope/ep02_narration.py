"""MindScope Episode 2 · How Numbers Lie — narration for the main documentary
and the vertical short.

Grounded in Part One ("Evaluating Numbers") of Daniel J. Levitin, Weaponized
Lies (2017): Plausibility, Fun with Averages, Axis Shenanigans, Hijinks with
How Numbers Are Reported, How Numbers Are Collected.

Sourcing convention used in the script:
  * Examples from the book are attributed ("Levitin", "the book", "he").
  * Examples I added to make an idea easier to see are introduced as
    "illustrative" in the narration and labelled on screen.

Pacing: slots are sized at 2.78 words/second, close to GuyNeural at +5%, with
short gaps, so silence between lines stays well under two seconds.
"""
from __future__ import annotations

from .narration import Segment

WPS = 2.78
G = 0.3   # default gap

_MAIN = [
    # ---------------------------------------------------------- 1 · The power of a number
    ("e2_s1_01", "Imagine seeing a statistic that says ninety-seven percent of people agree with something. Would you believe it?", 0.4),
    ("e2_s1_02", "Now imagine discovering that the number is technically correct... but the way it was presented completely changed what you understood.", 0.3),
    ("e2_s1_03", "Because sometimes, the most dangerous statistics aren't false. They're incomplete, selectively presented, or stripped of the context that gives them meaning.", 0.3),
    ("e2_s1_04", "This is MindScope. And this is how numbers lie.", 0.4),
    ("e2_s1_05", "Every day, you scroll past numbers. Four out of five. Up three hundred percent. One in ten. A record high.", 0.3),
    ("e2_s1_06", "They feel solid. Objective. Like facts handed to us by nature.", 0.3),
    ("e2_s1_07", "But in Weaponized Lies, Daniel Levitin makes a point that changes how you see every one of them.", 0.2),
    ("e2_s1_08", "People gather statistics. People choose what to count, how to count it, which numbers to share with you, and which words to wrap around them.", 0.3),
    ("e2_s1_09", "As he puts it, statistics are not facts. They are interpretations.", 0.4),
    ("e2_s1_10", "And your interpretation may be just as good as the interpretation of the person reporting them.", 0.3),
    ("e2_s1_11", "So here is the question this episode is built around. Can a number be true, and still mislead you?", 0.5),

    # ---------------------------------------------------------- 2 · Context and baselines
    ("e2_s2_01", "Let's start with the most familiar number of all. The percentage.", 0.3),
    ("e2_s2_02", "Here's an illustrative example. Two headlines describe the same event.", 0.2),
    ("e2_s2_03", "The first says: complaints about a new product rose one hundred percent.", 0.2),
    ("e2_s2_04", "The second says: complaints went from one to two.", 0.3),
    ("e2_s2_05", "Both are true. One hundred percent sounds like a crisis. One extra complaint sounds like an ordinary Tuesday.", 0.3),
    ("e2_s2_06", "A percentage describes change relative to where you started. Without the starting point, you can't tell how big the change really is.", 0.3),
    ("e2_s2_07", "Levitin shows how easily this trips people up, even when the arithmetic looks simple.", 0.2),
    ("e2_s2_08", "Suppose you earn a thousand dollars a week, and your pay is cut by fifty percent. You're now on five hundred.", 0.2),
    ("e2_s2_09", "Then you get a fifty percent raise. Are you back to a thousand? No. Fifty percent of five hundred is only two hundred and fifty. You're at seven hundred and fifty.", 0.3),
    ("e2_s2_10", "Same percentage. Different baseline. Different amount of money.", 0.3),
    ("e2_s2_11", "Here's another from the book. If an interest rate rises from three percent to four percent, that's an increase of one percentage point.", 0.2),
    ("e2_s2_12", "But measured against the starting value of three, it's also a thirty-three percent increase.", 0.2),
    ("e2_s2_13", "Both descriptions are accurate. Someone who wants it to sound small says one point. Someone who wants it to sound big says thirty-three percent.", 0.3),
    ("e2_s2_14", "And some percentages simply can't be true. A cost that falls by one hundred percent has already dropped to zero.", 0.2),
    ("e2_s2_15", "Yet Levitin cites published claims of a two hundred percent reduction in complaints, and even a twelve thousand percent drop in the cost of a phone call.", 0.3),
    ("e2_s2_16", "So whenever you see a percentage, always ask: what is the actual baseline?", 0.5),

    # ---------------------------------------------------------- 3 · Charts
    ("e2_s3_01", "Levitin points out that our brains didn't evolve to read long tables of numbers. We look for patterns in pictures.", 0.2),
    ("e2_s3_02", "That's what makes charts so useful, and so easy to abuse.", 0.3),
    ("e2_s3_03", "The simplest trick is not to label the axes at all. Without units, a line can mean almost anything.", 0.2),
    ("e2_s3_04", "One chart in the book shows a company's sales with no vertical axis, and a caption that simply says: it's been another great year.", 0.3),
    ("e2_s3_05", "Now watch what a labeled axis can still do.", 0.2),
    ("e2_s3_06", "In 2012, a television news graphic compared the top income tax rate today with the rate if a tax cut were allowed to expire.", 0.2),
    ("e2_s3_07", "Thirty-five percent, against thirty-nine point six percent.", 0.2),
    ("e2_s3_08", "The vertical axis started at thirty-four percent. So the second bar stood more than five times taller than the first.", 0.3),
    ("e2_s3_09", "Now let the axis start at zero. The real increase is four point six percentage points, about thirteen percent more than thirty-five.", 0.2),
    ("e2_s3_10", "Noticeable. But nowhere near five times.", 0.3),
    ("e2_s3_11", "To be fair, a truncated axis isn't automatically dishonest. Sometimes you need to zoom in to see real variation.", 0.2),
    ("e2_s3_12", "The problem comes when the quantity could be zero, and the picture invites you to read the height of a bar as the size of the change.", 0.3),
    ("e2_s3_13", "Here's a subtler trick from the book. A company's sales drop twelve percent from one quarter to the next.", 0.2),
    ("e2_s3_14", "Plot sales per quarter, and the line goes down. Not a great look for a press conference.", 0.2),
    ("e2_s3_15", "So plot cumulative sales instead: the running total of everything sold so far.", 0.2),
    ("e2_s3_16", "A running total can only go up. The drop is still there, hidden in a slightly flatter slope, but most eyes never notice it.", 0.2),
    ("e2_s3_17", "Levitin notes that Apple's chief executive, Tim Cook, used exactly this kind of cumulative chart in a presentation on iPhone sales.", 0.3),
    ("e2_s3_18", "So before you trust a chart, check the labels, check where each axis starts, and check exactly what is being plotted.", 0.2),
    ("e2_s3_19", "Remember. The chart is not the data. It is a representation of the data.", 0.5),

    # ---------------------------------------------------------- 4 · Averages
    ("e2_s4_01", "Next, the average. One number that claims to describe everyone.", 0.2),
    ("e2_s4_02", "Levitin's first warning is about the word itself. An average can mean three different things: the mean, the median, or the mode.", 0.3),
    ("e2_s4_03", "Picture a room with nine people. Eight of them have a net worth of around a hundred thousand dollars.", 0.2),
    ("e2_s4_04", "The ninth is on the verge of bankruptcy, with debts that leave him at minus five hundred thousand.", 0.2),
    ("e2_s4_05", "Add everything up and divide by nine. The mean is about thirty-three thousand dollars.", 0.2),
    ("e2_s4_06", "That number describes nobody in the room. One outlier dragged it down.", 0.3),
    ("e2_s4_07", "Now line everyone up from lowest to highest, and take the person in the middle. That's the median: one hundred thousand dollars.", 0.2),
    ("e2_s4_08", "The most common value, the mode, is one hundred and one thousand. Here, both describe the room far better than the mean.", 0.3),
    ("e2_s4_09", "Outliers can pull the other way too. The book imagines two towns, each with one hundred people.", 0.2),
    ("e2_s4_10", "In Town A, ninety-nine people earn eighty thousand a year, and one person who struck oil earns five million.", 0.2),
    ("e2_s4_11", "In Town B, half earn one hundred thousand, and half earn one hundred and forty thousand.", 0.2),
    ("e2_s4_12", "Town A has the higher mean income: about one hundred and twenty-nine thousand, against one hundred and twenty thousand for Town B.", 0.2),
    ("e2_s4_13", "But pick one person from each town at random, and in ninety-nine cases out of a hundred, the person from Town B earns more.", 0.2),
    ("e2_s4_14", "Assuming an individual matches the average of their group has a name. Levitin calls it the ecological fallacy.", 0.3),
    ("e2_s4_15", "Here's one that surprises most people. For Americans born in 1850, life expectancy at birth was only around forty years.", 0.2),
    ("e2_s4_16", "That doesn't mean people rarely reached sixty. So many infants and children died that those early deaths pulled the average down.", 0.2),
    ("e2_s4_17", "According to the book, a woman who had already reached fifty in 1850 could expect to live to about seventy-three.", 0.3),
    ("e2_s4_18", "And an average tells you nothing about the range. Death Valley's average annual temperature is a comfortable seventy-seven degrees Fahrenheit. Its recorded extremes run from fifteen to one hundred and thirty-four.", 0.3),
    ("e2_s4_19", "One average cannot always describe an entire population.", 0.5),

    # ---------------------------------------------------------- 5 · The missing denominator
    ("e2_s5_01", "Now, the number hiding underneath the number.", 0.2),
    ("e2_s5_02", "News reports called 2014 one of the deadliest years for plane crashes. Twenty-two accidents. Nine hundred and ninety-two deaths.", 0.3),
    ("e2_s5_03", "Every one of those deaths is a tragedy. But the count alone can't tell you whether flying is getting safer or more dangerous.", 0.2),
    ("e2_s5_04", "For that you need the denominator: how many people flew. And there are far more flights today than ever before.", 0.2),
    ("e2_s5_05", "Measured that way, Levitin writes, flying is safer now than it has ever been. On a single flight with a major airline, the chance of being killed is about one in five million.", 0.3),
    ("e2_s5_06", "Counts and rates answer different questions. A count tells you how many. A rate tells you how likely.", 0.3),
    ("e2_s5_07", "The book has a quieter example. A survey of streets in Los Angeles found one street recycling two point two times as much as any other.", 0.2),
    ("e2_s5_08", "Before handing out an award, ask how many people live there. That street might simply be longer, or lined with apartment buildings.", 0.2),
    ("e2_s5_09", "Measure recycling per resident, and the champion street might look completely ordinary.", 0.3),
    ("e2_s5_10", "Watch for one word in particular: access. A cable channel available in a hundred million homes, Levitin notes, doesn't mean a hundred million people are watching. It doesn't mean even one person is.", 0.3),
    ("e2_s5_11", "A number without its denominator can hide the real story.", 0.5),

    # ---------------------------------------------------------- 6 · Correlation
    ("e2_s6_01", "Some of the most persuasive charts show two lines moving together.", 0.2),
    ("e2_s6_02", "Here's a pairing Levitin uses. As the weather warms, ice cream sales climb. So does the number of people wearing shorts.", 0.2),
    ("e2_s6_03", "Put them on one chart, and they rise and fall almost in lockstep. Statisticians call this a correlation.", 0.2),
    ("e2_s6_04", "So does ice cream make people wear shorts? Do shorts make people buy ice cream?", 0.3),
    ("e2_s6_05", "Neither. A third factor drives both: the summer heat. Statisticians call this the third factor x explanation.", 0.3),
    ("e2_s6_06", "When two things move together, there are four possibilities. A causes B. B causes A. Something else causes both. Or it's pure coincidence.", 0.3),
    ("e2_s6_07", "Coincidences are more common than you'd think. The book shows a chart from Tyler Vigen's collection, where pool drownings track the number of films starring Nicolas Cage.", 0.2),
    ("e2_s6_08", "Search through enough data, and you are almost guaranteed to find two unrelated things moving together.", 0.3),
    ("e2_s6_09", "Charts can even manufacture a relationship. Give a graph two vertical axes, and the right-hand scale can be stretched or squeezed until the lines match, or until they don't.", 0.3),
    ("e2_s6_10", "None of this makes correlation useless. A correlation tells you two things are associated, and that is often where good questions begin.", 0.2),
    ("e2_s6_11", "To show that one thing causes another, you need more: a controlled experiment, or careful logic that rules out the alternatives.", 0.3),
    ("e2_s6_12", "Two things moving together does not automatically mean one caused the other.", 0.5),

    # ---------------------------------------------------------- 7 · Selective statistics
    ("e2_s7_01", "Every statistic begins with a choice: which data to collect, and which to leave out.", 0.2),
    ("e2_s7_02", "Here's an illustrative field of measurements. Shine a spotlight on just the right corner,", 0.1),
    ("e2_s7_03", "and a convincing pattern appears. A clean, rising trend.", 0.3),
    ("e2_s7_04", "Pull back to all the data, and the trend dissolves into noise.", 0.3),
    ("e2_s7_05", "Levitin puts it bluntly. Want a tall average height? Measure people near the basketball court. Want incomes to look low? Ask near the unemployment office.", 0.2),
    ("e2_s7_06", "And if you don't disclose how you selected your sample, no one will know.", 0.3),
    ("e2_s7_07", "A sample is only representative if everyone in the group you're studying has an equal chance of being chosen.", 0.2),
    ("e2_s7_08", "Sometimes the bias comes from who chooses to answer. In 1936, the Literary Digest poll predicted that Alf Landon would beat Franklin Roosevelt.", 0.2),
    ("e2_s7_09", "Roosevelt won in a landslide. As Levitin explains, his supporters were far less likely to take part in the poll.", 0.3),
    ("e2_s7_10", "The same thing happens when a university surveys its graduates about their salaries. The ones doing well are eager to reply. The ones who are struggling stay quiet.", 0.3),
    ("e2_s7_11", "Even the famous four out of five dentists can mislead. In the survey behind that claim, dentists could recommend more than one brand.", 0.3),
    ("e2_s7_12", "What you don't see may matter as much as what you do see.", 0.5),

    # ---------------------------------------------------------- 8 · Become a better reader of numbers
    ("e2_s8_01", "So how do you become a better reader of numbers? Levitin's advice starts with something simple: a plausibility check.", 0.2),
    ("e2_s8_02", "A telemarketing boss claims his best salesperson made one thousand sales in a single day.", 0.2),
    ("e2_s8_03", "Five seconds to dial. Five to ring. Ten for the pitch, and forty to take the details. That's one sale a minute at best, or four hundred and eighty in an eight-hour day.", 0.2),
    ("e2_s8_04", "One thousand isn't impressive. It's impossible. No calculator needed.", 0.3),
    ("e2_s8_05", "Then work through the questions this episode has given you.", 0.1),
    ("e2_s8_06", "Is the claim even plausible?", 0.2),
    ("e2_s8_07", "Is it percent or percentage points, and what's the baseline?", 0.2),
    ("e2_s8_08", "Where does each axis start, and what exactly is plotted?", 0.2),
    ("e2_s8_09", "Which average is this, and how spread out are the values?", 0.2),
    ("e2_s8_10", "Is it a count or a rate? What's the denominator?", 0.2),
    ("e2_s8_11", "Could a third factor, or plain coincidence, explain the pattern?", 0.2),
    ("e2_s8_12", "How was the sample collected, and who is missing?", 0.2),
    ("e2_s8_13", "And is the number precise, or actually accurate?", 0.2),
    ("e2_s8_14", "That last one is easy to forget. If someone says sixteen point three nine percent of new car sales are electric, the decimals sound authoritative.", 0.1),
    ("e2_s8_15", "But as Levitin points out, they may have made it up, or asked a handful of people near an electric car dealership. Precision is not the same as accuracy.", 0.4),

    # ---------------------------------------------------------- 9 · The final revelation
    ("e2_s9_01", "Let's go back to where we started. Ninety-seven percent of people agree.", 0.2),
    ("e2_s9_02", "Here's the context we never showed you. This is an illustrative poll.", 0.2),
    ("e2_s9_03", "Two thousand people were invited, all of them from the brand's own newsletter.", 0.2),
    ("e2_s9_04", "Only thirty-four replied. Thirty-three of them agreed.", 0.3),
    ("e2_s9_05", "So the number is technically correct. Ninety-seven percent of the people who answered. And it tells you almost nothing about people in general.", 0.4),
    ("e2_s9_06", "Numbers are powerful. They help us measure the world, discover patterns, and make better decisions. But they are not a substitute for thinking.", 0.3),
    ("e2_s9_07", "Before you believe the next impressive statistic, look beyond the number. Look at the evidence behind it.", 0.4),
    ("e2_s9_08", "Don't just read the numbers. Understand them.", 0.5),
    ("e2_s9_09", "This is MindScope. Explore ideas. Understand the world.", 0.3),
    ("e2_s9_10", "If this changed how you see statistics, subscribe, and join us for the next episode.", 0.6),
]

_SHORT = [
    ("sh_01", "Would you trust a statistic that says ninety-seven percent of people agree?", 0.2),
    ("sh_02", "What if I told you the number was technically correct, but the presentation was designed to mislead you?", 0.3),
    ("sh_03", "Numbers feel like cold, hard facts. But people choose what to count, how to count it, and which numbers to show you.", 0.2),
    ("sh_04", "Trick one. The percentage.", 0.1),
    ("sh_05", "Complaints up one hundred percent sounds alarming. Until you learn they went from one complaint to two.", 0.2),
    ("sh_06", "Or cut a thousand-dollar paycheck by fifty percent, then raise it by fifty percent. You don't get back to a thousand. You end up at seven fifty.", 0.2),
    ("sh_07", "A percentage without its baseline tells you almost nothing.", 0.2),
    ("sh_08", "Trick two. The chart.", 0.1),
    ("sh_09", "These bars compare a tax rate of thirty-five percent with thirty-nine point six. The second bar looks more than five times bigger.", 0.2),
    ("sh_10", "Because the axis starts at thirty-four. Start it at zero, and the real difference appears.", 0.2),
    ("sh_11", "Always check where the axis begins.", 0.2),
    ("sh_12", "Trick three. The average.", 0.1),
    ("sh_13", "Nine people in a room. Eight are worth about a hundred thousand dollars. One is half a million in debt.", 0.2),
    ("sh_14", "The mean says the room averages thirty-three thousand. That describes nobody.", 0.2),
    ("sh_15", "The median, the person in the middle, says one hundred thousand. Much closer to reality.", 0.2),
    ("sh_16", "Trick four. The missing denominator.", 0.1),
    ("sh_17", "Nine hundred and ninety-two people died in plane crashes in 2014. Sounds terrifying.", 0.2),
    ("sh_18", "But with more flights than ever, flying was safer per passenger than it had ever been. A count is not a rate.", 0.2),
    ("sh_18b", "Trick five. Two lines moving together. Ice cream sales and shorts rise in perfect sync. Neither causes the other. Summer heat drives both.", 0.2),
    ("sh_19", "So, before you share a number, ask. Compared with what? Out of how many? Which average? And who was asked?", 0.3),
    ("sh_20", "Back to our ninety-seven percent. Two thousand people were invited. Only thirty-four replied. Thirty-three agreed.", 0.2),
    ("sh_21", "This is an illustrative example. But it's exactly how real statistics mislead. Not by being false. By hiding the context.", 0.2),
    ("sh_22", "These ideas come from Daniel Levitin's book, Weaponized Lies.", 0.2),
    ("sh_23", "Next time you see an impressive statistic, don't just ask whether the number is correct. Ask what story the number is telling, and what story it might be hiding.", 0.3),
    ("sh_24", "Follow MindScope for more.", 0.6),
]

MAIN = {sid: Segment(sid, text, gap, wps=WPS) for sid, text, gap in _MAIN}
SHORT = {sid: Segment(sid, text, gap, wps=WPS) for sid, text, gap in _SHORT}
MAIN_ORDER = [s for s, _, _ in _MAIN]
SHORT_ORDER = [s for s, _, _ in _SHORT]

if __name__ == "__main__":
    for name, d in (("main", MAIN), ("short", SHORT)):
        words = sum(len(s.text.split()) for s in d.values())
        tot = sum(s.slot + s.gap for s in d.values())
        print(f"{name}: {len(d)} lines, {words} words, narration slots+gaps {tot/60:.2f} min")
        for scene in sorted({k.split('_')[1] for k in d} if name == 'main' else []):
            t = sum(s.slot + s.gap for k, s in d.items() if k.split('_')[1] == scene)
            print(f"   {scene}: {t/60:.2f} min")
