"""
MindScope: Rich Dad Poor Dad documentary narration.

Single source of truth for the voiceover. Every scene pulls its beat text
from here, and sync_voice.py voices exactly the same text, so the picture
and the voice can never drift apart.

Beat ids are "<scene>.<beat>". An empty string means a silent beat.
"""

# Words per second used to size each beat at render time. Edge TTS
# en-US-GuyNeural at +5% speaks close to 2.7 words a second; we plan for a
# little slower so the voice rarely outruns the picture. When it does, the
# sync script holds the last frame of that beat until the line finishes.
PLANNED_WPS = 2.55
BEAT_TAIL = 0.45  # breathing room after each line, seconds


def planned_seconds(text: str) -> float:
    words = len(text.split())
    if words == 0:
        return 0.0
    return words / PLANNED_WPS + BEAT_TAIL


NARRATION = {
    # ------------------------------------------------------------- Cold open
    "ColdOpen": [
        ("c01", ""),  # alarm, no voice
        ("c02", "This is Alex. Alex does everything right. Wakes up early. Gets to work on time. Works hard, gets a decent salary, and does it again the next day. And the day after that. Every single day."),
        ("c03", "Then comes the moment he waits for all month. Payday."),
        ("c04", "And then, just as fast, the bills arrive. Rent. Food. Transport. Electricity. The loan."),
        ("c05", "And at the end of the month? This. Forty one dollars. After thirty days of work. Sound familiar? Because for millions of people, this is every month."),
        ("c06", "Now meet Jordan. Same city. Same six a.m. But Jordan is still asleep. And money is still arriving. Sales from a small shop. Rent from a tenant. A dividend from a few shares. None of it needed Jordan to be awake."),
        ("c07", "So here's the question this whole video is about. Why does one person work for money, while another person has money working for them?"),
        ("c08", "The answer comes from a book that has sold tens of millions of copies. Some of its ideas are brilliant. A few need a warning label."),
        ("c09", "Let's walk through all ten lessons, and test each one."),
    ],
    # ------------------------------------------------------------- Lesson 1
    "L01InventMoney": [
        ("a01", "Lesson one. Invent money."),
        ("a02", "Alex and Jordan walk past the same shop. A delivery business, for sale. Fifteen thousand dollars."),
        ("a03", "Alex says what most of us say."),
        ("a04", "Jordan asks something different. How could I afford it? Notice what happens. One sentence closes the door and the brain stops working. The other one opens it, and suddenly there are options. A partner. Starting smaller. Selling to customers before buying anything. Saving for six months."),
        ("a05", "Here's where money actually gets invented. Look at this market at lunchtime. Forty traders, all hungry, none of them able to leave their stalls."),
        ("a06", "That's not a crowd. That's a problem people will pay to solve."),
        ("a07", "So Jordan organizes three riders and an order line. Every delivery brings money in."),
        ("a08", "And the honest part. Fuel, wages and repairs take money out. What's left is the real profit."),
        ("a09", "Notice what made money here. Not luck. Not a big salary. Somebody saw a problem, organised a solution, and kept track of the numbers. Kiyosaki calls this financial intelligence, and he breaks it into four skills."),
        ("a10", "Accounting, so you can read the numbers. Investing, so money can make money. Markets, so you know what people want. And the law, so you know the rules you're playing by."),
        ("a11", "One thing this lesson is not. It's not think positive and get rich. Positive thinking pays zero bills. The question only matters if you go and answer it."),
    ],
    # ------------------------------------------------------------- Lesson 2
    "L02AssetsLiabilities": [
        ("b01", "Lesson two. Assets versus liabilities."),
        ("b02", "If you remember one idea from this book, make it this one."),
        ("b03", "Most people think an asset is anything expensive they own. Kiyosaki's version is brutally simple. An asset puts money in your pocket. A liability takes money out. That's it. That's the whole test."),
        ("b04", "So let's test some things. Rental property that pays more than it costs. Shares that pay dividends. A profitable business. A book that earns royalties. All money in."),
        ("b05", "Now credit card debt. A phone on a payment plan. A car loan. Money out."),
        ("b06", "Alex gets a raise and does what feels natural. A new car. Thirty five thousand dollars. He feels great. For about a week."),
        ("b07", "Then the car starts sending invoices. The loan. Fuel. Insurance. Maintenance."),
        ("b08", "That's over a thousand dollars leaving every month. More than twelve thousand a year. And here's the part nobody tells you at the showroom. The car is also losing value every single day it sits in the driveway."),
        ("b09", "Jordan spends far less. Eight thousand dollars on a small self service laundry kiosk."),
        ("b10", "Customers pay. Jordan pays for space, power and repairs. What's left, about two hundred and twenty dollars a month, flows back."),
        ("b11", "It's not glamorous. Nobody posts a laundry kiosk on social media. But every month, it adds a coin to the left pillar. And when Jordan buys a second one, and a third, those coins start stacking."),
        ("b12", "Put it on paper and the difference is obvious. Alex's money flows from salary straight into expenses. Jordan's assets feed her income, which feeds everything else."),
        ("b13", "Now the fine print the book skips. Context changes everything. That same car, driven for a ride hailing app, can bring in more than it costs. Flip. Asset."),
        ("b14", "A rental that costs more than its rent? Flip. Liability."),
        ("b15", "And in real accounting, your car and your home are assets either way, because they have value. The pocket test is a lens for cash flow. Not the official rulebook."),
    ],
    # ------------------------------------------------------------- Lesson 3
    "L03Systems": [
        ("d01", "Lesson three. Build systems, not just muscles."),
        ("d02", "Meet Azer. Azer is one of the hardest working people you'll ever see. Wake up. Commute. Work. Get paid. Repeat."),
        ("d03", "And it works. Honestly, it works. The bills get paid. But only as long as Azer keeps running. The income is attached to Azer's body. Every dollar needs Azer to show up and do the work."),
        ("d04", "Then Azer takes two weeks off. And the money takes two weeks off too."),
        ("d05", "Chuma started the same way. But Chuma spent two hard years building something. A website. A small team. Written processes, so the work didn't depend on one person."),
        ("d06", "Now orders come in at midnight, get packed in the morning and delivered by afternoon, whether Chuma is in the room or not."),
        ("d07", "And to be clear, this isn't passive income in the lazy sense. Systems break. Stock runs out. Staff get sick. Chuma still manages, every week."),
        ("d08", "Building it took effort, money and plenty of mistakes. Running it still takes attention. The difference is that Chuma's income doesn't vanish the day Chuma rests. Azer sells time. Chuma owns a system. Both work hard. Only one of them can take a week off and still get paid."),
    ],
    # ------------------------------------------------------------- Lesson 4
    "L04MindYourBusiness": [
        ("e01", "Lesson four. Mind your own business."),
        ("e02", "Kiyosaki asks a sharp question. Whose business are you minding? All day, Alex builds his employer's business."),
        ("e03", "That's not a bad thing. It pays the rent. But at the end of the day, what has Alex built for Alex?"),
        ("e04", "So Alex tries something. Two wallets. The first one is for survival. Rent, food, transport. The second is for freedom."),
        ("e05", "Every payday, before anything else, a slice goes into wallet two. Not what's left over at the end of the month, because there's never anything left over. It comes out first. Emergency savings first, so one bad month doesn't wreck everything. Then investments. Then skills, and maybe a small business. It looks tiny at the start. Two hundred and fifty dollars. But watch it after three years."),
        ("e06", "This is how plenty of people actually do it. A nurse who buys shares every month. A teacher with a weekend bakery. An engineer who owns one rental flat. They kept the job. They just built something next to it."),
        ("e07", "Nobody here is telling you to quit tomorrow. Keep the job. Just stop letting it be the only thing you build."),
    ],
    # ------------------------------------------------------------- Lesson 5
    "L05Leverage": [
        ("f01", "Lesson five. Debt, taxes and leverage."),
        ("f02", "Jordan finds a small rental house for one hundred thousand dollars. She doesn't have a hundred thousand. She has twenty. The bank lends the other eighty."),
        ("f03", "That ratio, eighty percent borrowed against the value, is called loan to value. Remember it, because the bank watches it closely. The more you borrow against something, the less room you have when things go wrong."),
        ("f04", "Now the part that decides everything. A tenant pays eleven hundred a month."),
        ("f05", "Out goes the mortgage, about five hundred and thirty at seven percent over thirty years. Property tax. Insurance. Maintenance, because things break. And a vacancy allowance, because sometimes nobody's living there."),
        ("f06", "What's left? About a hundred and fifty a month. Eighteen hundred a year on twenty thousand put in. Roughly nine percent."),
        ("f07", "Here's why investors love debt. If the house rises ten percent, Jordan's twenty thousand of equity becomes thirty. A fifty percent gain on her cash."),
        ("f08", "But run it backwards. A ten percent fall halves her equity. A twenty five percent fall and she owes more than the house is worth. That's negative equity."),
        ("f09", "Look at these two lines. Without a loan, the house moves and your money moves the same amount. With an eighty percent loan, every move is five times bigger. Leverage doesn't just multiply gains. It multiplies everything."),
        ("f10", "Now let's stress it. Rents in the area drop to nine hundred. Then interest rates reset and the mortgage jumps to about six hundred and forty. Cash flow goes negative."),
        ("f11", "And here's the thing. The bank doesn't care that rent fell. The payment is still due. Miss enough of them and you're looking at default."),
        ("f12", "Assume things go well instead. Six years later the house is worth a hundred and thirty thousand and she owes about seventy four."),
        ("f13", "A lender lets her refinance to seventy five percent, which frees up around twenty three thousand before fees. That becomes the down payment on house number two."),
        ("f14", "But notice what happened. It isn't free money. It's a bigger loan, a bigger payment, and now two houses share the same risks."),
        ("f15", "And taxes? In many places rental income is taxed, while some costs can be deducted. But the rules change completely from country to country. That's a conversation for a qualified local adviser."),
    ],
    # ------------------------------------------------------------- Lesson 6
    "L06MeasuringWealth": [
        ("g01", "Lesson six. Measuring wealth."),
        ("g02", "Two people. One earns ten thousand a month. The other earns four. Who's wealthier? Most people answer in about half a second. Hold that thought."),
        ("g03", "Now look at the rest of the dashboard."),
        ("g04", "The first measure is runway. If your income stopped today, how many months could you cover your essentials?"),
        ("g05", "Person A has twelve thousand and needs three thousand a month. Four months. Person B has thirty thousand and needs two. Fifteen months. The bigger salary has the shorter runway."),
        ("g06", "The second measure is different. How much of your monthly cost do your assets already pay, without you working?"),
        ("g07", "Person A, zero. Person B, fourteen hundred out of two thousand. Seventy percent. Runway tells you how long you'd last. This one tells you how close you are to not needing the paycheck at all."),
        ("g08", "And both numbers move with two levers. Spend less, and runway stretches. Build income producing assets, and the gauge climbs."),
        ("g09", "So next time someone tells you how much they earn, remember this. Income is how much flows in. Wealth is how long you can stand still. Salary is one row on the dashboard. It was never the whole dashboard."),
    ],
    # ------------------------------------------------------------- Lesson 7
    "L07GoWide": [
        ("h01", "Lesson seven. Go wide, not just deep."),
        ("h02", "School and work train us to go deep. Get really good at one thing. Alex is great at his job."),
        ("h03", "But running money, or a business, is a different game. And Alex only knows one piece on the board."),
        ("h04", "Look at two shops. Tola bakes the best cakes in the city. But nobody knows the shop exists, and the cakes go stale on the shelf."),
        ("h05", "Next door, Femi is a marketing genius. Queues around the block. But Femi never checked the numbers, and every sale costs more than it earns."),
        ("h06", "Two talented people. Two closed shops."),
        ("h07", "You don't need to master all eight. You need to know enough to ask good questions, read the numbers, and hire people who know more than you."),
        ("h08", "Each skill feeds the next. Marketing brings customers. Sales converts them. Finance funds growth. Accounting tells you if any of it actually works."),
        ("h09", "Tola didn't need to become a marketer. Femi didn't need to become an accountant. They each needed to know enough to see the gap. That's what a business owner really does. Not every job. Every connection."),
    ],
    # ------------------------------------------------------------- Lesson 8
    "L08Selling": [
        ("i01", "Lesson eight. The power of selling."),
        ("i02", "Here's a great product. A solar lamp. Cheap, bright, lasts for years. It sits on a stage under a spotlight. And people walk right past it."),
        ("i03", "Then someone does something simple. She stops a customer and asks a question first."),
        ("i04", "Turns out his power cuts out every evening and his kids study by candlelight."),
        ("i05", "So she doesn't list features. She switches the lamp on in a dark room. Sold."),
        ("i06", "Every business runs through the same funnel. Out of a thousand people who see the lamp, maybe three hundred get interested. Ninety seriously consider it. Twenty seven buy."),
        ("i07", "Now explain the value better at the top, and watch what happens at the bottom. Same product. Same price. A clearer message, and a third more customers. That's why Kiyosaki says the ability to sell is one of the most valuable skills you can have, whether you run a business, ask for a raise, or pitch an idea."),
        ("i08", "One rule though. Selling is not tricking. Trick someone and you get one sale and a lot of bad reviews. Help someone and you get a customer who comes back and brings friends."),
    ],
    # ------------------------------------------------------------- Lesson 9
    "L09FamilyHome": [
        ("j01", "Lesson nine. The myth of the family home."),
        ("j02", "Alex buys a house. Big moment. Biggest purchase of his life."),
        ("j03", "And this is where Kiyosaki says something that made a lot of people angry. Your house, he says, is not an asset."),
        ("j04", "By the pocket test, he has a point. Every month, the mortgage, property tax, insurance, repairs. Over sixteen hundred dollars out."),
        ("j05", "But that's not the whole picture. Alex would pay rent somewhere anyway. Part of each payment builds equity. And a home gives you something a spreadsheet can't measure. Stability."),
        ("j06", "Now the house next door, bought as an investment. A tenant pays sixteen fifty."),
        ("j07", "Take away the mortgage, tax, insurance, maintenance and a vacancy allowance. What's left is about a hundred and twenty a month. Not huge. But it pays its owner instead of the other way round."),
        ("j08", "So the honest answer isn't home good or home bad. A home is shelter first, and you judge it by stability and by what it costs compared to renting. An investment property is a business, and you judge it by cash flow, risk, and returns. And if a rental's numbers ever turn negative, it stops being an asset by this definition, no matter what anyone calls it."),
    ],
    # ------------------------------------------------------------- Lesson 10
    "L10Failure": [
        ("k01", "Lesson ten. Embrace failure."),
        ("k02", "Alex finally tries. A small stall selling phone accessories. He picks a spot, buys stock, opens up. And nobody comes."),
        ("k03", "Here's how Kiyosaki wants you to see this moment. Not as a dead end. As a GPS that just hit a wrong turn."),
        ("k04", "So he writes down what went wrong. Wrong location. Wrong price. No marketing. That page in the notebook is worth more than the stock he lost."),
        ("k05", "And he tries again. A product nobody wanted. A marketing push that flopped. A pricing mistake that cost him three hundred dollars."),
        ("k06", "Each one hurt. None of them was big enough to sink him. And each one taught him something. Then an improvement. Then a customer who comes back."),
        ("k07", "Failure is only useful if you study it, and if you survive it. So keep your bets small enough that a mistake teaches you instead of finishing you."),
    ],
    # ------------------------------------------------------------- Finale
    "Finale": [
        ("z01", "Six a.m. Same alarm. Same flat. Same Alex. But something's different."),
        ("z02", "Payday comes. Same salary. But now it doesn't just pour in and drain out. It flows into a system."),
        ("z03", "Survival first. A slice to freedom. An emergency fund with real runway. And look at the side streams. The kiosk. A few small investments."),
        ("z04", "The salary is still there. It's just not the only thing holding everything up anymore. Nothing here happened overnight. It took years of small, boring, repeated decisions. That's the real secret. It's not exciting. It just works."),
        ("z05", "Everything in this video comes down to five ideas. Understand money. Buy and build productive assets. Control liabilities and expenses. Develop valuable skills. Build sustainable systems."),
        ("z06", "Financial freedom doesn't begin when you become rich. It begins when you start thinking differently about money."),
    ],
    # ------------------------------------------------------------- Outro
    "Outro": [
        ("o01", "If this changed how you look at your paycheck, subscribe to MindScope. Next time, we go deeper on one of these ideas."),
    ],
    # ------------------------------------------------------------- Shorts
    "Shorts": [
        ("s01", "You got paid. Two and a half thousand dollars. Then rent, food, transport, electricity and the loan. Thirty days of work, and forty one dollars left. So where did it go?"),
        ("s02", "Meanwhile, someone else is still asleep. Rent from a tenant. Sales from a small shop. Money arriving while nobody clocks in. Why?"),
        ("s03", "One idea from Rich Dad Poor Dad explains a lot. An asset puts money in your pocket. A liability takes it out. That's the pocket test."),
        ("s04", "This car? Over a thousand dollars out every month. But put that same car to work on a ride hailing app, and it flips. Context decides."),
        ("s04b", "Now the other side. Eight thousand dollars on a small laundry kiosk. Customers pay, costs come out, and about two hundred and twenty dollars a month flows back. Every month."),
        ("s05", "Borrow eighty thousand to buy a hundred thousand dollar house. If it rises ten percent, your money grows fifty. If it falls twenty five, you owe more than it's worth."),
        ("s05b", "And if rents fall while rates rise, the cash flow goes negative. The bank still wants its payment. Leverage multiplies everything."),
        ("s06", "Ten thousand a month or four thousand. Who's safer? The higher earner has four months of runway. The lower earner has fifteen."),
        ("s06b", "And how much of the monthly bills do your assets already pay? For the first person, zero. For the second, seventy percent."),
        ("s07", "Five ideas. Understand money. Build assets. Control expenses. Learn skills. Build systems."),
        ("s08", "Financial freedom starts when you think differently about money. The full breakdown is on MindScope."),
    ],
}

SCENE_ORDER = [
    "ColdOpen",
    "L01InventMoney",
    "L02AssetsLiabilities",
    "L03Systems",
    "L04MindYourBusiness",
    "L05Leverage",
    "L06MeasuringWealth",
    "L07GoWide",
    "L08Selling",
    "L09FamilyHome",
    "L10Failure",
    "Finale",
    "Outro",
]


def text_for(scene: str, beat: str) -> str:
    for bid, txt in NARRATION[scene]:
        if bid == beat:
            return txt
    raise KeyError(f"No narration beat {scene}.{beat}")


if __name__ == "__main__":
    total = 0.0
    words = 0
    for name in SCENE_ORDER:
        s = sum(planned_seconds(t) for _, t in NARRATION[name])
        w = sum(len(t.split()) for _, t in NARRATION[name])
        total += s
        words += w
        print(f"{name:24s} {s:6.1f}s  {w:4d} words")
    print(f"{'TOTAL (voice only)':24s} {total:6.1f}s  {words:4d} words")
