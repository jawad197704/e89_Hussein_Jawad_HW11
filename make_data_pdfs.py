"""Create the four small test PDFs used in Problems 3, 4 and 5.

Hussein Jawad - CSCI E-89 Assignment 11

data/
  current_affairs/  politics_us_congress.pdf, sport_marathon.pdf
  lifestyle/        cooking_sourdough_bread.pdf, travel_kyoto_guide.pdf

I wrote the text myself so that the four documents are about very different subjects.
Run:  python make_data_pdfs.py   (needs reportlab)
"""
from pathlib import Path

from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer

AUTHOR = "Hussein Jawad"

DOCS = {
    "current_affairs/politics_us_congress.pdf": (
        "How a Bill Becomes a Law in the United States Congress",
        [
            ("The two chambers of Congress",
             ["The United States Congress is the legislative branch of the federal government. It has two "
              "chambers. The House of Representatives has 435 voting members, and the number of seats each "
              "state receives depends on its population, which is counted in the census every ten years. "
              "Representatives serve two-year terms, so the whole House is elected every second year.",
              "The Senate has 100 members, two from every state regardless of population. Senators serve "
              "six-year terms, and about one third of the Senate is elected every two years. The Vice "
              "President of the United States is the President of the Senate and may cast a vote only to "
              "break a tie. A bill must pass both chambers in exactly the same form before it can go to the "
              "President."]),
            ("Introduction and committee work",
             ["Only a member of Congress can introduce a bill. In the House a bill is introduced by placing "
              "it in a wooden box called the hopper; in the Senate it is introduced on the floor. Bills that "
              "raise revenue, such as tax bills, must start in the House of Representatives.",
              "After introduction the bill is sent to a committee that specializes in its subject, for example "
              "the Committee on Agriculture or the Committee on Armed Services. Most of the real work happens "
              "here. The committee or one of its subcommittees holds hearings, invites experts to testify, and "
              "then holds a markup session in which members amend the text line by line. Most bills never "
              "leave committee; a bill that the committee does not act on is said to die in committee."]),
            ("Floor debate and voting",
             ["In the House, the Rules Committee decides how long a bill will be debated and whether "
              "amendments are allowed. A simple majority of the members voting is needed to pass a bill.",
              "The Senate has fewer limits on debate. A senator can delay a vote by talking for as long as "
              "possible, a tactic known as the filibuster. Ending a filibuster requires a cloture vote "
              "supported by three fifths of the senators, which is 60 votes when all seats are filled. If the "
              "two chambers pass different versions of the same bill, a conference committee made of members "
              "of both chambers writes a compromise text, which both chambers must then approve again."]),
            ("The President and the veto",
             ["When the final bill reaches the President, there are three possibilities. The President can "
              "sign it, and it becomes law. The President can veto it and return it to Congress with the "
              "reasons for the objection. If the President takes no action for ten days, not counting "
              "Sundays, while Congress is in session, the bill becomes law without a signature.",
              "If Congress adjourns during those ten days and the President does not sign the bill, it does "
              "not become law. This is called a pocket veto, and Congress cannot override it.",
              "Congress can override a regular veto, but only with a two-thirds majority in both the House "
              "of Representatives and the Senate. Because that is a high bar, most vetoes are never "
              "overridden. When an override succeeds, the bill becomes law without the President's "
              "signature. This system of vetoes and overrides is one of the checks and balances between the "
              "legislative and executive branches described in the Constitution."]),
        ],
    ),
    "current_affairs/sport_marathon.pdf": (
        "The Marathon: History, Distance and Training",
        [
            ("Where the marathon comes from",
             ["The marathon is a long-distance road race named after a legend from ancient Greece. According "
              "to the story, a messenger named Pheidippides ran from the battlefield of Marathon to Athens to "
              "announce the Greek victory over the Persians in 490 BC, and collapsed after delivering the "
              "news. Historians doubt the details, but the legend inspired the organizers of the first modern "
              "Olympic Games in Athens in 1896 to include a race from Marathon to Athens. The winner was a "
              "Greek water carrier, Spyridon Louis.",
              "The Boston Marathon, first run in 1897, is the oldest marathon that has been held every year. "
              "It takes place on Patriots' Day in April, and most runners must run a qualifying time in "
              "another marathon to enter."]),
            ("Why the race is 42.195 kilometres long",
             ["The early Olympic marathons were about 40 kilometres, but the distance was not fixed. At the "
              "1908 Olympic Games in London, the course was laid out from Windsor Castle to the Olympic "
              "stadium, and the finish line was placed in front of the royal box. That course measured 26 "
              "miles and 385 yards, which is 42.195 kilometres.",
              "The London distance was used again in later races, and in 1921 the international athletics "
              "federation adopted 42.195 kilometres as the official marathon distance. Half marathons are "
              "21.0975 kilometres, and any race longer than a marathon is called an ultramarathon."]),
            ("Training for a marathon",
             ["Most training plans for beginners last between 16 and 20 weeks. Runners build up their weekly "
              "mileage gradually, usually by no more than about ten percent per week, to reduce the risk of "
              "injury. The most important session of the week is the long run, which is run at an easy, "
              "conversational pace and gradually grows to about 30 to 35 kilometres.",
              "During the last two to three weeks before the race, runners reduce their training volume. This "
              "period is called the taper, and it lets the muscles recover so the runner starts the race "
              "rested. In the final days many runners eat more carbohydrates, a practice known as carb "
              "loading, to fill the glycogen stores in their muscles and liver."]),
            ("Hitting the wall",
             ["Many marathon runners experience a sudden loss of energy around the 30 to 35 kilometre mark, "
              "roughly 20 miles into the race. Runners call this hitting the wall. It happens when the body "
              "runs low on stored glycogen and has to rely more on fat, which is converted into energy more "
              "slowly, so the runner is forced to slow down.",
              "To avoid the wall, runners start at a realistic pace instead of running the first half too "
              "fast, and they take in carbohydrates during the race with sports drinks or energy gels, "
              "usually every 30 to 45 minutes. Drinking water at aid stations helps too, but drinking far "
              "more than needed can be dangerous because it dilutes the sodium in the blood."]),
        ],
    ),
    "lifestyle/cooking_sourdough_bread.pdf": (
        "Baking Sourdough Bread at Home",
        [
            ("What makes sourdough different",
             ["Sourdough bread is leavened with a starter instead of commercial yeast. A starter is a mixture "
              "of flour and water that contains wild yeast and lactic acid bacteria. The yeast produces carbon "
              "dioxide that makes the dough rise, and the bacteria produce lactic and acetic acids that give "
              "sourdough its tangy flavour and help the bread stay fresh longer.",
              "To create a starter, mix equal weights of whole wheat or rye flour and water in a jar and leave "
              "it at room temperature. Every day, discard most of it and feed the rest with fresh flour and "
              "water. After one to two weeks the starter is active: it reliably doubles in size within four "
              "to eight hours after a feeding and smells pleasantly sour."]),
            ("Ingredients and baker's percentages",
             ["Bakers describe recipes with baker's percentages, in which the weight of every ingredient is "
              "given as a percentage of the total flour weight. A typical country loaf uses 1000 grams of "
              "flour, about 750 grams of water (75 percent hydration), 200 grams of active starter (20 "
              "percent) and 20 grams of salt (2 percent).",
              "Higher hydration gives a more open crumb with larger holes but makes the dough stickier and "
              "harder to shape. Beginners usually start at 65 to 70 percent hydration. Salt should never be "
              "left out: it controls fermentation, strengthens the gluten and is essential for flavour."]),
            ("Mixing and bulk fermentation",
             ["First mix only the flour and most of the water and let the mixture rest for 30 to 60 minutes. "
              "This rest is called the autolyse; it lets the flour absorb the water and gluten start to form. "
              "Then add the starter, the salt and the remaining water and mix until everything is combined.",
              "The next stage, bulk fermentation, takes about 4 to 6 hours at a dough temperature of 24 to 26 "
              "degrees Celsius. During the first two hours, perform a set of stretch and folds every 30 "
              "minutes: grab one side of the dough, stretch it up and fold it over the rest, then turn the "
              "bowl and repeat on all four sides. Bulk fermentation is finished when the dough has grown by "
              "about 50 percent, looks domed and shows bubbles on the surface and sides. In a colder kitchen "
              "it simply takes longer."]),
            ("Shaping, cold proof and baking",
             ["Shape the dough into a tight round or oval and place it seam side up in a floured basket. "
              "Cover it and put it in the refrigerator overnight, for 8 to 16 hours. This cold proof develops "
              "more flavour and makes the dough easier to score.",
              "Preheat the oven with a cast-iron Dutch oven inside to 250 degrees Celsius for 45 minutes. Turn "
              "the dough onto parchment paper, score the top with a razor blade so it can expand, and lower it "
              "into the hot pot. Bake for 20 minutes with the lid on, which traps steam, then remove the lid, "
              "lower the temperature to 230 degrees Celsius and bake for another 20 to 25 minutes until the "
              "crust is deep brown. The bread is done when the inside reaches about 96 degrees Celsius. Let it "
              "cool for at least one hour before cutting, because the crumb is still setting."]),
        ],
    ),
    "lifestyle/travel_kyoto_guide.pdf": (
        "Three Days in Kyoto: A Short Travel Guide",
        [
            ("About Kyoto",
             ["Kyoto was the capital of Japan for more than a thousand years, from 794 until 1868, when the "
              "emperor moved to Tokyo. Because the city was largely spared from bombing during the Second "
              "World War, it still has around 1,600 Buddhist temples and 400 Shinto shrines, and seventeen "
              "of its historic sites are listed together as a UNESCO World Heritage Site.",
              "The most popular seasons are spring and autumn. Cherry blossoms usually bloom from late March "
              "to early April, and the autumn leaves are at their best from mid to late November. Both "
              "periods are very crowded, and hotels should be booked months in advance. Summers are hot and "
              "humid, while winters are cold but quiet."]),
            ("Getting there and getting around",
             ["Most international visitors arrive at Kansai International Airport near Osaka. The easiest way "
              "to reach Kyoto is the JR Haruka limited express train, which goes directly to Kyoto Station in "
              "about 75 minutes. From Tokyo, the Tokaido Shinkansen bullet train reaches Kyoto in about two "
              "hours and fifteen minutes.",
              "Inside the city, buses and two subway lines cover most sights. A rechargeable IC card such as "
              "ICOCA can be used on trains, subways and buses, and also in many convenience stores. Renting a "
              "bicycle is a good way to explore the flat central and northern parts of the city."]),
            ("Day 1: Fushimi Inari and Higashiyama",
             ["Start early at Fushimi Inari Taisha, the head shrine of the god of rice, which is famous for "
              "its thousands of bright orange torii gates lining the paths up Mount Inari. The shrine is open "
              "24 hours and entry is free. Arriving before 8 a.m. is the best way to avoid the crowds, and the "
              "full hike to the summit and back takes two to three hours.",
              "In the afternoon walk through the Higashiyama district to Kiyomizu-dera, a temple whose large "
              "wooden stage stands on tall pillars above the hillside. Continue through the old streets of "
              "Sannenzaka and Ninenzaka to Gion, the geisha district, which is most atmospheric in the "
              "evening."]),
            ("Day 2 and Day 3: Arashiyama and the Golden Pavilion",
             ["On the second day visit Arashiyama in western Kyoto. Walk through the bamboo grove early in the "
              "morning, visit the Zen garden of Tenryu-ji, and cross the Togetsukyo Bridge over the river. "
              "The monkey park on the hill offers views over the whole city.",
              "On the third day see Kinkaku-ji, the Golden Pavilion, a Zen temple whose top two floors are "
              "covered in gold leaf. The current building is a reconstruction from 1955, after the original "
              "was burned down in 1950. Nearby Ryoan-ji has the most famous rock garden in Japan, with fifteen "
              "stones arranged on raked white gravel. End the trip at Nishiki Market, a narrow covered street "
              "of more than a hundred food stalls, known as Kyoto's kitchen."]),
        ],
    ),
}


def build(path, title, sections):
    styles = getSampleStyleSheet()
    doc = SimpleDocTemplate(str(path), pagesize=letter, title=title, author=AUTHOR,
                            subject="CSCI E-89 Assignment 11 - RAG test document")
    story = [Paragraph(title, styles["Title"]),
             Paragraph(f"Prepared by {AUTHOR} for CSCI E-89, Assignment 11", styles["Italic"]),
             Spacer(1, 12)]
    for heading, paragraphs in sections:
        story.append(Paragraph(heading, styles["Heading2"]))
        for p in paragraphs:
            story.append(Paragraph(p, styles["BodyText"]))
            story.append(Spacer(1, 6))

    def footer(canvas, d):
        canvas.setFont("Helvetica", 8)
        canvas.drawString(72, 30, f"{AUTHOR} - CSCI E-89 Assignment 11 - page {d.page}")

    doc.build(story, onFirstPage=footer, onLaterPages=footer)


if __name__ == "__main__":
    root = Path(__file__).parent / "data"
    for rel, (title, sections) in DOCS.items():
        out = root / rel
        out.parent.mkdir(parents=True, exist_ok=True)
        build(out, title, sections)
        print("wrote", out)
