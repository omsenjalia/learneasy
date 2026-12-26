# Boxes: (page, left, top, right, bottom) on an 827x1169 view.
from .basic_electronics import q
NAME, SLUG, CODE = "English for Technical Communication", "english", "101HS"

def b(p, t, bt): return (p, 60, t, 765, bt)

def blanks(*a): return "**Answers:** " + " ".join(f"{i}. **{x}**" for i, x in enumerate(a, 1))

def letter(s): return s.strip().replace("\n", "  \n").replace("  \n  \n", "\n\n")

RESUME = """
**Resume**

**{name}** | {name_mail}@example.com | 98XXXXXX10 | Anand, Gujarat

- **Objective:** to contribute to {firm} as a {post}.
- **Education:** {edu}
- **Experience:** {exp}
- **Skills:** C, Python, problem solving, teamwork, technical writing.
- **Languages:** English, Hindi, Gujarati.
- **Declaration:** the details above are true to the best of my knowledge.
"""

def job(name, post, firm, city, edu, exp):
    body = letter(f"""
{name}
Anand, Gujarat
[Date]

To
The HR Manager
{firm}
{city}

Subject: Application for the post of {post}

Dear Sir/Madam,

I wish to apply for the post of {post}, advertised in a local newspaper. My qualification is {edu} My experience: {exp}

I am hard-working, quick to learn and comfortable in a team. My resume is enclosed. I would be grateful for an interview.

Yours faithfully,
{name}

Encl.: Resume
""")
    return body + "\n" + RESUME.format(name=name, name_mail=name.split()[0].lower(), firm=firm, post=post, edu=edu, exp=exp)

def slides(*s):
    return "\n".join(f"{i}. **{t}:** {c}" for i, (t, c) in enumerate(s, 1)) + "\n\nDraw each slide as a box with its title at the top."

CHAPTERS = [
("1. Vocabulary building", [
 ("Synonyms and antonyms", 4, [
  q("S25","3(a)",2,b(1,930,972), """
| Word | Synonym | Sentence |
|---|---|---|
| Camouflage | disguise | The soldier's clothes were a good disguise. |
| Conception | idea | She had a clear idea of the design. |
| Risky | dangerous | Riding without a helmet is dangerous. |
| Daring | brave | The brave firefighter saved the child. |"""),
  q("S25","3(b)",2,b(1,974,1015), """
| Word | Antonym | Sentence |
|---|---|---|
| Careless | careful | Be careful while soldering. |
| Harsh | gentle | He spoke in a gentle voice. |
| Punishment | reward | She got a reward for honesty. |
| Raw | cooked | Eat only cooked rice. |"""),
  q("S26","3(a)",2,b(1,845,880), """
- **Appropriate:** suitable. *Wear suitable shoes in the lab.*
- **Enormous:** huge. *The dam is a huge structure.*"""),
  q("S26","3(b)",2,b(1,892,928), """
- **Twisted:** straight. *Draw a straight line.*
- **Shy:** confident. *She gave a confident speech.*"""),
  q("W24","3(a)",2,b(1,857,897), """
- **Wrong:** incorrect. *The reading was incorrect.*
- **Gradual:** slow. *Progress was slow but steady.*
- **Crooked:** bent. *The nail is bent.*
- **Awful:** terrible. *The noise was terrible.*"""),
  q("W24","3(b)",2,b(1,900,940), """
- **Nomad:** settler. *The settler built a house.*
- **Fertile:** barren. *Nothing grows on barren land.*
- **Borrow:** lend. *Can you lend me a pen?*
- **Raw:** cooked. *The food is well cooked.*"""),
  q("W25","3(a)",2,b(1,888,925), """
- **Enraged:** furious. *The customer was furious.*
- **Commence:** begin. *Classes begin on Monday.*
- **Show:** display. *The screen will display the result.*
- **Take:** accept. *Please accept this gift.*"""),
  q("W25","3(b)",2,b(1,930,970), """
- **Freedom:** slavery. *Slavery is a crime.*
- **Ripe:** unripe. *Unripe mangoes are sour.*
- **Frequent:** rare. *Snowfall is rare here.*
- **Agreement:** disagreement. *The disagreement was settled.*""")]),
 ("Prefixes and suffixes", 3, [
  q("S25","3(c)",2,b(2,65,110), """
| Base word | Meaning | With prefix |
|---|---|---|
| Fiction | invented story | **non**-fiction |
| Sensitive | easily affected | **in**sensitive |
| Active | busy, working | **in**active |
| Friendly | kind, pleasant | **un**friendly |"""),
  q("S25","3(d)",2,b(2,112,155), """
| Base word | Meaning | With suffix |
|---|---|---|
| Effort | hard work | effort**less** |
| Protect | keep safe | protect**ion** |
| Rude | impolite | rude**ness** |
| Emotion | strong feeling | emotion**al** |"""),
  q("S26","3(c)",2,b(1,942,978), """
- **Used** (already made use of): **un**used.
- **Solution** (answer to a problem): **re**solution."""),
  q("S26","3(d)",2,b(1,995,1030), """
- **Free** (not controlled): free**dom**.
- **Colony** (settlement ruled from outside): coloni**al**."""),
  q("W24","3(c)",2,b(1,945,983), """
- **Engage** (to involve): **dis**engage.
- **Ordinary** (usual): **extra**ordinary.
- **Active** (busy): **in**active.
- **Caution** (care): **pre**caution."""),
  q("W24","3(d)",2,b(1,988,1032), """
- **Shame** (feeling of guilt): shame**ful**.
- **Maintain** (keep in good state): maint**enance**.
- **Rude** (impolite): rude**ness**.
- **Create** (make): creat**ion**."""),
  q("W25","3(c)",2,b(1,975,1013), """
- **Social** (of society): **anti**social.
- **Accurate** (exact): **in**accurate.
- **Suitable** (fit for a purpose): **un**suitable.
- **Proper** (correct): **im**proper."""),
  q("W25","3(d)",2,b(1,1020,1060), """
- **Active** (busy): activ**ity**.
- **Grace** (elegance): grace**ful**.
- **Skill** (ability): skil**ful**.
- **Strength** (power): strength**en**.""")]),
 ("Abbreviations", 2, [
  q("S25","3(e)",4,b(2,157,197), "**Answers:** ISRO: Indian Space Research Organisation. AD: Anno Domini. CC: Carbon Copy. PS: Postscript."),
  q("S26","3(e)",4,b(2,68,105), "**Answers:** PS: Postscript. BCC: Blind Carbon Copy. ISRO: Indian Space Research Organisation. WEF: World Economic Forum (w.e.f. means with effect from)."),
  q("W24","3(e)",4,b(2,78,125), "**Answers:** CNG: Compressed Natural Gas. PTO: Please Turn Over. BCC: Blind Carbon Copy. FERA: Foreign Exchange Regulation Act."),
  q("W25","3(e)",4,b(2,95,140), "**Answers:** ASAP: As Soon As Possible. CC: Carbon Copy. MNC: Multinational Company. IPC: Indian Penal Code.")])]),

("3. Identifying common errors", [
 ("Verb forms and tenses", 5, [
  q("S25","1(a)",4,b(1,340,455), blanks("had","has worked","are building","will learn")),
  q("S26","1(a)",4,b(1,312,400), blanks("will be relaxing","bought","will be giving","have lived")),
  q("W24","1(a)",4,b(1,298,410), blanks("wakes","was playing","haven't seen","will visit") + "\n\n(\"is visiting\" is also correct English for a fixed plan in number 4.)"),
  q("W25","1(a)",4,b(1,322,430), blanks("goes","had been studying","is snowing","will be flying"))]),
 ("Modal verbs", 4, [
  q("S26","1(b)",4,(1,60,414,765,508), blanks("might","Could","should","May"))]),
 ("Articles", 3, [
  q("S25","1(b)",4,b(1,468,586), blanks("a","an","the","no article")),
  q("W24","1(b)",4,b(1,420,535), blanks("a","The","an","the")),
  q("W25","1(b)",4,b(1,435,550), blanks("a","the","the","an"))]),
 ("Prepositions", 4, [
  q("S25","1(c)",4,b(1,598,720), blanks("to","on","for","at") + "\n\nNumber 1 is misprinted: the correct word **to** is not among the printed options."),
  q("S26","1(c)",4,b(1,518,605), blanks("into","at","above","into")),
  q("W24","1(c)",4,b(1,548,668), blanks("through","at","for","at")),
  q("W25","1(c)",4,b(1,562,678), blanks("at","of","for","across"))])]),

("5. Writing practices", [
 ("Essay writing", 6, [
  q("S25","4(a)",10,b(2,215,252), """
**Waste Management**

Every day our homes, markets and factories throw away huge amounts of material. Food scraps, plastic bags, bottles, paper, old phones and chemicals all become waste. Waste management means collecting, sorting, treating and disposing of this material so that it does not harm people or nature.

Poor management causes serious problems. Open dumps smell, attract flies and rats, and spread disease. Liquid from rubbish seeps into the ground and pollutes water. Burning waste fills the air with smoke. Plastic blocks drains during the monsoon and is often swallowed by cattle and sea animals.

The best approach follows the three Rs: reduce, reuse and recycle. We can reduce waste by buying only what we need and refusing single-use plastic. We can reuse jars, cloth bags and old clothes. Paper, glass and metal can be recycled into new products, which saves raw materials and energy.

Sorting at the source is very important. Wet waste should go in one bin and dry waste in another. Wet waste can be turned into compost or biogas. Hazardous items such as batteries and medicines, and electronic waste, need special collection centres.

Government has a large role. Missions such as Swachh Bharat have improved awareness and collection. Municipal bodies need proper vehicles, treatment plants and safe landfills, and they should protect the health of sanitation workers. Industries must treat their own waste and take back used products.

However, rules alone cannot solve the problem. Citizens must change their habits. Schools and colleges can teach segregation and organise clean-up drives. A student who carries a water bottle and a cloth bag already makes a small difference.

In conclusion, waste is not only rubbish; much of it is a resource in the wrong place. With careful sorting, recycling and shared responsibility, we can keep our cities clean, protect our health and leave a better environment for the next generation."""),
  q("S26","4(a)",10,b(2,118,155), """
**Actions for a Healthy Planet**

The Earth gives us air, water, food and shelter. Yet pollution, deforestation and climate change are putting this home under great strain. Rising temperatures, floods, droughts and the loss of wildlife show that the planet needs urgent care. The good news is that practical actions can help.

The first action is to save energy. Most electricity still comes from coal and gas, which release greenhouse gases. Switching off unused lights and fans, using LED bulbs and choosing efficient appliances reduce this demand. Solar panels and wind farms can supply cleaner power.

The second action concerns transport. Walking and cycling cost nothing and keep us fit. Buses, trains and shared rides cut the number of vehicles on the road. Electric vehicles can further reduce smoke in cities.

The third action is to protect water and forests. Repairing leaking taps, harvesting rainwater and treating sewage keep water available and clean. Planting native trees and caring for them until they grow helps to cool our surroundings, hold the soil and shelter birds.

We must also waste less. Refusing single-use plastic, repairing things before replacing them and composting kitchen waste keep rubbish out of rivers and landfills. Not wasting food saves the water and labour used to grow it.

Individual effort matters, but it is not enough. Governments need strong laws and good public transport. Industries must control their emissions and design products that last. Scientists and engineers can create cleaner technologies, and schools can build responsible habits from an early age.

To conclude, a healthy planet is the result of millions of daily choices supported by wise policies. If each of us begins with one small change today and encourages others to follow, we can hand over a greener and safer world to those who come after us."""),
  q("W24","4(a)",10,b(2,130,168), """
**Renewable Resources**

Renewable resources are those that nature replaces in a short time. Sunlight, wind, flowing water, biomass and the heat inside the Earth are common examples. Unlike coal, oil and natural gas, they will not run out if we use them wisely.

Solar energy is the most familiar. Panels on rooftops turn sunlight into electricity, and solar heaters supply hot water. India receives plenty of sunshine, so this source has great promise. Wind turbines use moving air to generate power, especially along coasts such as those of Gujarat and Tamil Nadu. Hydroelectric dams use falling water, while biogas plants turn cattle dung and food waste into cooking fuel.

These resources offer many benefits. They produce very little air pollution and help to fight climate change. They reduce the money a country spends on importing fuel. They also create jobs in manufacturing, installation and maintenance. Small solar systems can light remote villages that power lines have not reached well.

There are challenges too. The sun does not shine at night, and the wind does not always blow. Storing energy in batteries is still costly. Large dams can displace people and disturb wildlife, and big solar parks need much land.

Research is steadily solving these problems. Better batteries, pumped water storage and smart grids can balance supply and demand. Government subsidies encourage families and industries to install their own systems.

Even renewable resources need care. Forests and groundwater can be exhausted if we take more than nature can replace.

In conclusion, renewable resources are central to a clean and secure future. By investing in them and using energy carefully, we can meet our needs without stealing from future generations."""),
  q("W25","4(a)",10,b(2,145,182), """
**Online Shopping**

Online shopping means buying goods and services through websites or mobile applications. A few years ago it was a novelty; today it is part of daily life for millions of Indians. With a smartphone, a person can order books, clothes, medicines or groceries at any hour.

Convenience is its greatest strength. There are no queues, traffic or closing times. Buyers can compare prices, read reviews and choose from a far wider range than any single shop can keep. People in small towns can obtain products that were once available only in big cities. Digital payments and cash on delivery make the process easy.

It also helps businesses. A small seller or craftsperson can reach customers across the country without renting a showroom. Delivery, packaging and technology services have created many jobs.

Yet there are drawbacks. A product may look different from its picture, and we cannot touch or try it first. Delivery can be delayed, and returns may be troublesome. Fake websites and payment fraud cheat careless users. Attractive discounts encourage people to buy things they do not need. Extra packaging adds to plastic waste, and local shopkeepers may lose customers.

Some simple precautions make online shopping safer. We should use trusted sites, check the seller's rating and return policy, and never share a one-time password or card details with a caller. It is wise to keep the invoice and to record the unpacking of costly items.

In conclusion, online shopping is a useful tool that saves time and offers choice. Used thoughtfully, alongside support for good local shops, it can benefit both buyers and sellers. The key is to shop with attention, not on impulse.""")]),
 ("Comprehension", 4, [
  q("S25","4(b)",8,b(2,255,690), """
1. **Cause and effect:** a suicide bomber drove an explosive-laden vehicle into a CRPF convoy, killing 40 personnel; it led to national outrage, protests and calls for justice.
2. **Response:** on 26 February 2019 the Indian Air Force struck a JeM training camp at Balakot.
3. **After the airstrike:** tension rose sharply, an aerial dogfight took place on 27 February, and Wing Commander Abhinandan Varthaman was captured and later released.
4. **Message:** India would not tolerate cross-border terrorism and would act to protect its sovereignty and security."""),
  q("S26","4(b)",8,b(2,160,672), """
1. AI companies are scaling up their technologies, so their data centres need much more electricity.
2. Solar depends on sunlight, wind depends on weather, and the grid needs more storage.
3. Satellites in geosynchronous orbit will collect sunlight and beam it to Earth as low-intensity near-infrared light, so solar plants can work day and night.
4. Google aims to send the data centres into space; Meta aims to send the energy from space to Earth."""),
  q("W24","4(b)",8,b(2,172,712), """
1. **10%** of passenger vehicles sold worldwide in 2022 were all-electric.
2. Falling costs and improving technology (government support is a third reason).
3. They emit fewer greenhouse gases than petrol and diesel vehicles, and even less on a zero-carbon grid.
4. **Norway**, at 80%."""),
  q("W25","4(b)",8,b(2,185,735), """
1. Through SMS, WhatsApp and high-priority calls.
2. Jio's existing **4G and 5G** networks.
3. "Fully comply" means the rollout will follow all legal rules, including data protection norms.
4. Warnings about accident-prone stretches, stray-cattle zones, fog-affected areas and emergency diversions.""")]),
 ("Précis writing", 6, [
  q("S25","4(b) OR",8,b(2,705,1030), """
**Title: How the Egyptian Pyramids Were Built**

The pyramids, built mainly as royal tombs, show remarkable planning and skill. Sites on the Nile's west bank were chosen, aligned accurately to true north and levelled. Local limestone formed the core, finer stone the casing, and Aswan granite the chambers. Workers cut blocks with copper tools and moved them by boat, sledge and ramps. Some suggest hydraulic methods, but this is unproven."""),
  q("S26","4(b) OR",8,(2,60,685,765,1046), """
**Title: Amazon Moves Quickly to Offer OpenAI Models**

Within hours of OpenAI ending its exclusive cloud arrangement with Microsoft, Amazon Web Services previewed OpenAI's models on its Bedrock platform, citing long-standing customer demand. AWS stressed that customers already trust it with their data, and OpenAI called the opportunity enormous. The two will also build an AI agent platform, extending their $50 billion investment and cloud deal."""),
  q("W24","4(b) OR",8,b(2,730,1030), """
**Title: The Value of Corporate Training**

Corporate training helps employees stay competitive as workplaces change. It closes skill gaps by updating technical and project skills, raising efficiency. It also develops leadership, communication and teamwork, and builds a culture of learning. It is therefore a wise investment that benefits both people and organisations."""),
  q("W25","4(b) OR",8,(2,60,754,765,1048), """
**Title: Delivery Worker Dies in Room Accident**

A 21-year-old delivery worker from West Bengal, Manzoor Alam, died in Gurugram after falling into a heater while asleep and intoxicated. Police are treating it as an accident, though his uncle has doubts. A friend who stayed with him informed the uncle early next morning.""")])]),

("6. Language skills: letters and presentations", [
 ("Business letters", 6, [
  q("S25","2(b)",10,b(1,780,825), letter('''
Empower Pvt. Ltd.
[Address]
[Date]

To
The Customer Service Manager
IBM
[Address]

Subject: Complaint about hardware faults in Smart-computer, Order No. [number]

Dear Sir/Madam,

We ordered Smart-computers from your company website on [date] and received them on [date]. Within a week several units developed faults: they restart without warning, the keyboards miss keys and two screens flicker.

These faults have delayed our office work. Please send a technician within seven days and repair or replace the faulty units free of cost under warranty. A copy of the invoice is enclosed.

We look forward to your early reply.

Yours faithfully,
S. P. Sharma
CEO, Empower Pvt. Ltd.

Encl.: Invoice copy
''')),
  q("S26","2(b)",10,b(1,668,728), letter('''
Delta Pvt. Ltd.
Pune
[Date]

To
Mr. Ronak Verma
Director, Sonic Pvt. Ltd.
Goa

Subject: Invitation to deliver an expert talk

Dear Mr. Verma,

We are pleased to invite you to speak to our staff on "Artificial Intelligence to Handle Complex Tasks at the Workplace". Your experience in this field would help our team greatly.

The talk is planned for [date], from [time], in our conference hall. It will be about one hour, followed by questions. We shall arrange your travel and stay.

Kindly confirm your availability by [date].

Yours sincerely,
S. D. Naik
CEO, Delta Pvt. Ltd.
''')),
  q("W24","2(b)",10,(1,60,712,765,750), letter('''
Skyscraper Solutions
[Address]
[Date]

To
The Customer Care Manager
[E-commerce company]
[Address]

Subject: Delay in delivery of smart-phone, Order No. [number]

Dear Sir/Madam,

We ordered a smart-phone on your website on [date] and paid in full. Delivery was promised by [date], but it has not arrived, and the tracking page has not changed.

The delay is affecting our work. Please deliver the phone within five days, or cancel the order and refund the full amount. The order confirmation and payment receipt are enclosed.

Yours faithfully,
[Name]
for Skyscraper Solutions
''')),
  q("W25","2(b)",10,b(1,735,788), letter('''
Sonic Pvt. Ltd.
Anand
[Date]

To
Mr. S. D. Naik
CEO, Delta Pvt. Ltd.
Surat

Subject: Thanks for your expert talk

Dear Mr. Naik,

I write to acknowledge with thanks your expert talk to our staff on "Smart-Phones at the Workplace" on [date].

Your clear explanation and practical examples showed how phones can raise productivity and how to avoid distraction and security risks. Our staff found the session very useful and have already begun applying your suggestions.

We value the time you gave us and hope to welcome you again.

Yours sincerely,
Rohit Sharma
Managing Director, Sonic Pvt. Ltd.
'''))]),
 ("Job application and resume", 6, [
  q("S25","2(b) OR",10,b(1,848,895), job("[Your Name]","Sr. Engineer","Surana Engineering Ltd.","Pune","B.Tech in Engineering.","5 years as an Engineer at [company], leading small project teams.")),
  q("S26","2(b) OR",10,b(1,745,800), job("Jaimin Patel","Jr. Engineer","Star Pvt. Ltd.","Pune","an M.Tech degree.","2 years as a trainee engineer at [company], working on testing and documentation.")),
  q("W24","2(b) OR",10,b(1,778,812), job("[Your Name]","Jr. Engineer","Metropolis Makers","Pune","B.Tech in Engineering.","a six-month internship at [company].")),
  q("W25","2(b) OR",10,b(1,808,852), job("Ravi Shah","Jr. Engineer","Star Pvt. Ltd.","Pune","B.Tech in Engineering.","a six-month internship at [company]."))]),
 ("Presentation slides", 4, [
  q("S25","2(a)",8,b(1,735,778), slides(("Title","Common Errors in Writing"),("Why it matters","errors confuse readers and reduce trust"),("Subject-verb agreement","*He go* becomes *He goes*"),("Tense","*I seen it* becomes *I saw it*"),("Articles","*an university* becomes *a university*"),("Prepositions","*discuss about* becomes *discuss*"),("Spelling and homophones","their, there, they're"),("Punctuation","avoid joining sentences with only a comma"),("Summary","read aloud, proofread, revise"))),
  q("S26","2(a)",8,(1,60,616,765,660), slides(("Title","Prefix and Suffix"),("Word parts","root, prefix (before), suffix (after)"),("Negative prefixes","un-, in-, dis-: unfair, inactive, dislike"),("Other prefixes","re-, pre-, mis-: rewrite, preview, misread"),("Noun suffixes","-ness, -tion, -ment: kindness, creation, payment"),("Adjective suffixes","-ful, -less, -al: useful, careless, national"),("Verb and adverb suffixes","-en, -ise, -ly: strengthen, organise, quickly"),("Summary","prefixes mostly change meaning; suffixes often change word class"))),
  q("W24","2(a)",8,b(1,672,712), slides(("Title","Word Formation"),("Meaning","ways of making new words"),("Prefixation","un + happy = unhappy"),("Suffixation","teach + er = teacher"),("Compounding","note + book = notebook"),("Conversion","*email* (noun) to *email* (verb)"),("Clipping","advertisement to ad"),("Blending","breakfast + lunch = brunch"),("Acronyms","NASA, ISRO"),("Summary","knowing these builds vocabulary"))),
  q("W25","2(a)",8,b(1,688,725), slides(("Title","Word Formation"),("Meaning","ways of making new words"),("Affixation","unhappy, teacher"),("Compounding","classroom, software"),("Conversion","*text* as noun and verb"),("Clipping and blending","lab, smog"),("Abbreviations and acronyms","CPU, ISRO"),("Summary","one root can give many words")))])])]
