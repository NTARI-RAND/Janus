# JFA: Janus Facing Architecture

## Introduction

Janus Facing Architecture (JFA) is a five-layer framework and technical specification for community-based research and development over the internet. With JFA, a community can build and govern its own coordination platforms, such as DoorDash, Fiverr, Airbnb or Uber, without proprietary software. The community does not depend on large, distant corporations. It still trades with other communities, and it shares software improvements with them when problems occur. The Record layer documents each exchange. When a community observes its socioeconomic history through these records, patterns emerge. This is how JFA captures research and development.

**Origin.** In 1921, a mob of European Americans destroyed Greenwood, the prosperous African American district of Tulsa, Oklahoma (Oklahoma Commission to Study the Tulsa Race Riot of 1921, 2001). The Network Theory Applied Research Institute (NTARI), which develops JFA, takes one lesson from that and similar attacks. When a community sees the gains of another community as its own loss, those gains are in danger. JFA lets communities that see themselves as “other” build wealth with a mix of national currency and their own internal credit, so that no community grows at the cost of another. Value stays home, and only truth is exchanged (Lines 3–5).

**Prosumers.** JFA assumes that every member of a society or economy is a prosumer: one who produces and consumes value at the same time (Toffler, 1980). Toffler expected the home to become a place of production again. In JFA, prosumers offer the storage, processing, rendering and print capacity of their small-office/home-office (SOHO) computers to the Substrate layer. They earn credit for this work (Line 2). Over time, this can reduce the need for large, distant datacenters.

**Mutual credit.** In most economies, the state declares what counts as money. Knapp (1924) called this kind of money chartal. Banks add credit money when they lend, in answer to the demand for loans (Moore, 1988). JFA moves a community to mutual credit: money that members issue to one another as they trade (Greco, 2009). Each trade makes an IOU, and the balances in a ledger always sum to zero (Line 1). Every deployment begins in escrow, and it changes to mutual credit only when it meets the conditions of Line 10.

**Records without identities.** JFA treats each transaction as data that the community can study in public. The shared record keeps hashes, types, timestamps and references, but no identities (Line 7). Scott (1998) showed how states make people “legible” in order to control them. Tau (2024) shows how governments now buy commercial data to watch their citizens. JFA gives a community the data that it needs for research, without the data that makes its members easy to control.

**Checks on power.** Liberty lasts only where society stays strong enough to check the power of the state (Acemoglu & Robinson, 2019). Digital platforms now change faster than the laws and institutions that check them (Network Theory Applied Research Institute, 2025). JFA puts these checks into the architecture. No single host, account or vendor can stop the network (Line 11), and a community’s records survive any operator (Line 12). A nonprofit organization governs the standard, and for-profit operators compete to serve each community.

**The name.** Janus, the Roman god of doors, gates and transitions, has two faces. The Stack also has two faces, and its members divide across them: prosumers on one face, operators and orchestrators on the other.

**In practice.** For a picture of JFA in use, read about the “dandelion networks” in the novel *A Half-Built Garden* (Emrys, 2022). In the novel, communities organized by watershed govern themselves by consensus through shared software. The novel shows the federated self-government that JFA supports. It does not describe a mutual credit system.

## The Standard

### License.

JFA software is designed for release and management in a copyleft environment, under the GNU Affero General Public License, version 3 only (AGPL-3.0-only), allowing new frontends, federations, protocols and architectures to evolve in the global market, forming a free software commons. The specification is licensed under AGPL-3.0-only.

### Terms

These words have the meanings below.

**Community.** The group of prosumers who trade with each other in one credit ledger. A community can be geographic, such as a town, or cultural, such as a language group. Two markets in one town that keep separate ledgers, for example food and rides, are two communities in this sense. Each community's ledger is sovereign (Line 3), and its records survive any operator (Line 12).

**Deployment.** One operator's running instance of JFA software for one community. Every deployment begins in escrow, and it can change to hybrid or full mutual credit only as Line 10 says.

**Escrow.** Trade without credit. The buyer pays in advance with their own funds or other collateral, and a third party holds the payment until the witnesses attest delivery. No balance goes below zero, and no one extends credit (Line 10). The collateral comes from outside the ledger, for example national currency that a payment processor holds. So escrow makes no IOU and creates no credit (Line 1), and the funds never buy credit (Line 2). The operator publishes who holds the funds, on what terms, and how a prosumer gets them back if the platform stops.

**Faith.** Trade on mutual credit. The seller accepts the buyer's IOU, and the buyer's balance can go below zero, up to the debt limit that the community's prosumers ratify. No third party holds anything, so the risk of no direct return makes it faith. The debt limit never comes from reputation.

**Federation.** A network of users operating the same software, connected across cultural and regional versions by a core digital protocol. A JFA stack has five core protocols with others emerging from Economy & Information. Each member belongs to the federation of each layer in which it operates.

**Hybrid.** A deployment in which escrow and mutual credit operate across the same system, and each prosumer decides which they accept. So in a hybrid deployment, a seller who reads a buyer's ratings can ask for escrow (trust) or accept credit (faith) (Line 9).

**Ledger.** The accounts of one community: each member's balance and every spend. The operator maintains the master ledger of all transactions between prosumers. Each ledger has its own unit, and no other community shares or converts that unit (Line 3).

**Member.** A user of JFA software. Users divide across the two faces of the Stack into prosumers, operators and orchestrators.

**Mutual credit.** Money that members issue to one another as they trade (Introduction). Each trade makes an IOU, a promise to give value back later: the buyer's balance goes down, the seller's balance goes up by the same amount, and all the balances in a ledger sum to zero (Line 1).

**Operator.** A host who maintains a SaaS (software as a service) instance of software as a compensated community service. Each operator is responsible for its mutual credit service and maintains its community's ledger. Operators are the frontend tier of the Economy & Information layer.

**Orchestrator.** A host who operates the function of connecting SaaS networks to one another across geography and cultures using the underlying protocol. Orchestrators carry signed spends to the witnesses for a fee, and they never decide whether an exchange occurred (Substrate layer, orchestration tier).

**Position.** What a member holds in a community at one time: their balance in the ledger, which shows what they owe or are owed, and any funds or collateral held for them in escrow. A member's positions survive any frontend (Line 12).

**Prosumer.** One who produces and consumes value at the same time (Introduction): a user granted the ability to produce and consume goods, services or information within a digital market.

**Public chain.** One chain of hashes, distributed across the substrate, that all JFA communities share. The hashes of each exchange's records go on it, so it is the record for everyone who holds no record of their own. It holds no identities (Line 7), and it binds the two spends of a trade between communities (Line 5).

**Rating level.** A step on the rating scale of a covenant (Covenant layer, protocol tier). A covenant is the agreement that the parties to an exchange accept. Its rating system represents that agreement: each rating shows whether a party kept the agreement, and how well. Both parties to an exchange rate each other. The ratings establish reputation, and others see the count of ratings at each level, never an average or a score (Line 8).

**Reputation.** What a prosumer derives for themselves by reading a peer's rating counts: their own judgment of the peer's recorded history, never a figure the platform asserts or ranks. Reputation decides only whether the prosumer trades with that peer on trust or on faith (Line 9).

**Specialized federation.** A federation of operators who share the same kind of market and the same protocol, for example food delivery or rides (Economy & Information layer, orchestration tier). That protocol is one of the protocols that emerge from Economy & Information, beside the five core protocols. Specialized federations form under the Economy & Information Federation, and they govern themselves through the governance layer's frontend tier. They follow guidelines from the designated authority of the governance layer, protocol tier. The office of the Treasurer develops these guidelines, and they bind only after the Economy & Information Federation adopts them.

**Spend.** One signed payment, recorded in one community's ledger. A trade between two communities is two spends, one in each ledger, bound by the public chain so that both take effect or neither does (Line 5).

**Stack.** A collection of communities possessing mobile and desktop compute power, employing JFA software for social or economic orchestration.

**Trust.** Trade in escrow. A third party holds the payment until the witnesses attest delivery, so neither side has to rely on the other: the third party makes it trust. The only trust escrow requires is in the operator's custody of the funds.

**Witness.** An individual whose machine records the broadcast of transmissions between prosumers, operators and orchestrators as a third-party observer. Witnesses adjudicate covenant breaches between these parties as they arise and are rated on the uptime of their machines and their conduct as adjudicators. Witnesses are compensated for the use of their machines as a process of the record layer. Each operator hires two random witnesses, and only witnesses attest delivery. Witnesses are drawn from a pool of users who sign up to provide witnessing service. Who decides a claim that a prosumer brings: against a prosumer, the operator; against an operator, the witnesses; against a witness, the covenant; across instances, the witnesses of the orchestrator.

### The Lines That Cannot Be Crossed

A build that crosses any of these lines breaks the architecture. In some cases creating chokepoints for information, in others opening community markets to the risks of financial regulation.

1. Every (mutual) credit is an IOU, created at the moment two members trade — one balance down, one up, always summing to zero. That is the only way money comes into being: nothing is minted, nothing is issued from outside, and nothing accrues as interest.

*New credit appears only when two members trade: the buyer’s balance goes down and the seller’s goes up by the same amount. No one prints credit or charges interest on it.*

2. Credit is earned, never bought, and never redeemable for fiat.

*You earn credit by selling to other members. You cannot buy it with national currency, and you cannot change it back into national currency.*

3. Each community's credit ledger is sovereign — no shared unit, no conversion between communities.

*Each community keeps its own accounts in its own unit. No unit is shared between communities, and no one converts one into another.*

4. Value stays home; only truth crosses.

*Credit never leaves its community. Only records of trades and ratings go to other communities.*

5. Cross-community exchange is two sovereign spends bound atomically by the public chain — no clearer, no exchange rate.

*A trade between two communities is two payments, one in each community’s own ledger. The public chain makes both payments happen or neither, with no one in the middle and no exchange rate.*

6. The record is append-only — forgive harm by annotating, never by erasing.

*Nothing is ever deleted from the record. A harm is forgiven by adding a note, never by erasing the entry.*

7. No identities in the shared record — hashes, types, timestamps, and references only.

*The shared record holds no names or personal details: only coded fingerprints (hashes), the kind of each event, its time and links to related entries.*

8. Reputation is never one number — what others see is the history of ratings at each level.

*No one gets a single score. Others see how many ratings a member got at each level.*

9. Reputation decides whether a prosumer trades on trust or faith, nothing else.

*A member reads the other side’s ratings to decide one thing only: whether to trade in escrow (trust) or on credit (faith). Ratings never set a price or a credit limit.*

10. A deployment begins in escrow — prosumer collateralized, no negative balances, no counterparty credit extended — and switches to a hybrid or full mutual credit system only after the operator builds capacity, the prosumer network ratifies the decision, and the local authorizations to provide mutual credit services or, where the jurisdiction requires none, a finding to that effect are published to the frontend tier of the governance layer.

*A new market starts in escrow: a third party holds each payment, and no one can go into debt. It can change to credit only when the operator is ready, the members vote yes, and the local legal permission, or a finding that none is necessary, is published.*

11. There must be no single host, account, or vendor whose removal could stop the network.

*The network must keep running if any one computer, account or company goes away.*

12. A member's positions and history survive any frontend; a community's records survive any operator.

*If an app closes, its members keep their balances and history. If an operator quits, the community keeps its records.*

### Functional layers.

1. **Substrate**— A network-based, consumer compute market used to orchestrate community services and socioeconomic exchange.

2. **Record**— A series of compensated functions recording syndicated, identity scrubbed transaction data between members and adjudicating discrepancies against those records.

3. **Covenant**— A social contract enforced through bidirectional rating in exchanges of goods/services or information.

4. **Governance**— The methods used to coordinate the community.

5. **Economy & Information (E&I)**— Operations are concerned with social and economic exchange facilitated by digital computing and global telecommunications broadcast ability.

In the Governance and E&I layers, the protocol tier is where JFA steps out of the computer and touches the real world.

Each layer is implemented in three tiers:

1. **Protocol**— the pattern for packaging/transmitting data across tiers and instances.

2. **Orchestration**— coordination across geographic or cultural communities;

3. **Frontend**— for prosumer collaboration;

### An example: two cities

This example is not part of the standard. It follows one trade between two fictional cities. Under each tier below, a paragraph that starts with "Example" shows what the tier does in this trade and which Lines it shows.

**The cities.** Highfold is a city in the mountains. Tidewick is a city on the coast. Each city is one community with its own operator. Each operator keeps its city's ledger in its own unit: Highfold credit and Tidewick credit (Line 3).

**The trade.** A cheese maker in Highfold needs clay jars to store and age cheese. A pottery maker in Tidewick makes and sells them. The cheese maker opens an account in Tidewick and makes three trades in escrow. Then the cheese maker buys jars on credit. Later, the cheese maker sells cheese in Tidewick and pays the debt back.

### Substrate Layer

A network-based, consumer compute market used to orchestrate community services and socioeconomic exchange.

#### Protocol Tier

The Protocol tier is a private compute market on home and office computers. It sends instructions and market orders between these computers through an encrypted overlay network. Nodes join the market over encrypted overlays and outbound polling, without requiring open inbound ports or a static address; the connection as a residential provider ships it is enough.

**Example.** Tidewick's operator buys processing and storage from people in Tidewick who sell the spare capacity of their home and office computers. The market software runs on several of these computers. The orders and instructions between them go through the encrypted overlay network. When one computer goes offline, the others keep the market running (Line 11).

#### Orchestration Tier

The Orchestration tier is an open transport market that connects compute power across communities. Orchestrators only carry signed spends to the witnesses for a fee, and they never decide if an exchange occurred.

**Example.** An orchestrator connects Highfold's operator to Tidewick's operator. The cheese maker can choose any orchestrator, because no orchestrator holds a region alone (Line 11). When the cheese maker releases their record, the orchestrator carries it to Tidewick. Later, it carries both signed payments of the credit trade to the witnesses. It carries messages, never credit (Line 4). Its published offer sets its fee for this carry: 1 Highfold credit. No one compares this fee with the price of the jars, and no one converts one unit into the other (Line 5: no exchange rate). The orchestrator attests nothing, and it never decides whether the trade occurred.

#### Frontend Tier

The user interface for prosuming substrate resources.

**Example.** A teacher in Tidewick uses this interface to offer the spare storage and processing of a home computer. The teacher sets the price and sees what the computer earned. The teacher earns Tidewick credit by selling this capacity, as every seller earns credit (Line 2).

### Record Layer

#### Protocol Tier

Hashed transmission logs from operators, orchestrators and the covenant layer witnessed by substrate prosumers, operators and their witnesses, orchestrators and their witnesses and the public chain.

**Example.** Each city's witnesses log the payment in their own city. When the jars arrive in Highfold, the cheese maker confirms receipt. Then Tidewick's two witnesses attest delivery, and the hash of their attestation goes on the public chain. The payment for the jars, in Tidewick's ledger, and the fee, in Highfold's ledger, both cite that hash. So both payments take effect together. If the witnesses do not attest delivery in the time that the offer gives, both payments are cancelled (Line 5). The logs hold hashes, types, times and references, never names. The two traders can know each other's names and the delivery address, but the shared record never holds them (Line 7). Nothing in the logs is ever erased (Line 6).

#### Orchestration Tier

Substrate market with record layer services available.

**Example.** Witnessing is a service on the substrate market. The market draws two witnesses for each operator and for the orchestrator, and anyone can check the draw. The operators and the orchestrator pay the market for this service, and the market pays the witnesses. So no witness is paid by the party that it watches. The traders, the operators, the orchestrator and the witnesses each keep a copy of the trade's record. No single copy is the record, so no single computer can stop or change it (Line 11).

#### Frontend Tier

Paid witnessing and adjudication services

**Example.** Witnesses sell two services: they attest delivery, and they decide claims. In the three escrow trades, the third party gives the payment to the pottery maker only after the witnesses attest delivery. A claim about the carried record goes to the orchestrator's witnesses. They decide by a majority, and a third witness joins them if they disagree. A claim between the cheese maker and the pottery maker goes to Tidewick's operator instead.

### Covenant Layer

#### Protocol Tier

A simple assessment to rate interactions across the Stack.

**Example.** After each trade, each side rates the other on the covenant's rating scale. The cheese maker rates the jars and their delivery. The pottery maker rates the cheese maker as a buyer. Each rating shows whether the other side kept the agreement, and how well. Each rating is recorded against the hash of the trade and a key that only the member holds, never against a name (Line 7).

#### Orchestration Tier

An API serving compliant assessments and reputation records.

**Example.** When the cheese maker releases their record, the API serves it to Tidewick's market. The record shows counts at each level, never a name and never a score (Lines 7 and 8). The cheese maker has 120 trades in Highfold over three years. Most of their ratings are at the higher levels of the covenant's scale, and no rating records a breach. The record also shows no default notes and no open debts.

#### Frontend Tier

The interfaces where the API is served.

**Example.** The pottery maker reads the cheese maker's record on a screen in Tidewick's market. Before the fourth trade, the record also shows three trades in Tidewick. The pottery maker chooses faith and accepts credit. Another seller can read the same record and ask for escrow. The ratings decide only this choice (Line 9). The debt limit stays at 100 Tidewick credits, the same for every account.

### Governance Layer

#### Protocol Tier

Nonprofit, 501(c)(3) organization.

**Example.** The nonprofit that keeps the standard is NTARI. It is a legal body in the real world: a nonprofit corporation in Kentucky, in the United States. It takes no part in the trade. It holds no ledger, carries no payment and attests nothing, so the trade does not depend on it (Line 11).

#### Orchestration Tier

Organization bylaws.

**Example.** Both cities follow the same rules of the organization. Each operator hires two random witnesses and annotates defaults without erasing them. Only the witnesses attest delivery. An operator's instance stays in the federation only while it crosses none of the twelve Lines. So the cheese maker meets the same rules in Tidewick as at home.

#### Frontend Tier

Software based on the bylaws’ ontology.

**Example.** Tidewick's market has a function to join, raise business in and vote in the Governance Federation Channel. Tidewick's prosumers voted in their own market to ratify two rules for every account, member or visitor. The debt limit is 100 Tidewick credits, and a newcomer makes three trades in escrow before any trade on credit. Tidewick's market began in escrow. Before it changed to a hybrid, the operator built capacity and the prosumers ratified the change. Then the local legal permission was published here (Line 10).

### Economy & Information Layer

#### Protocol Tier

Guidelines for specialized federation governance issued by a designated authority of the governance layer, protocol tier.

**Example.** The office of the Treasurer writes guidelines for each kind of market. The guidelines bind only after the Economy & Information Federation adopts them. In this example, the guidelines for goods markets say that each offer shows three things. They are the price in the local unit only, the delivery time and the escrow terms. So no offer in Tidewick shows a price in Highfold credit (Lines 3 and 5).

#### Orchestration Tier

Specialized operator federations that govern themselves through the governance layer's frontend tier.

**Example.** Highfold's operator and Tidewick's operator both run goods markets, so both belong to the specialized federation for goods markets. Its members vote on their shared protocol through the governance layer's frontend tier. One rule in that protocol is the dispute window: a buyer can make a claim up to 14 days after delivery. The federation shares rules, never a ledger. Each operator keeps its own city's ledger in its own unit (Line 3).

#### Frontend Tier

For-profit operators competing on cultural relevance and geographical proximity.

**Example: the visitor account.** Tidewick's operator is a local company that knows the trades of the coast. It earns fees, and other operators can compete with it for Tidewick's prosumers. When the cheese maker asks to trade in Tidewick, the operator opens a visitor account in Tidewick's ledger. The balance starts at zero.

**Example: escrow first.** The first three trades are in escrow (Line 10). For each trade, the cheese maker pays in advance with national currency. A third party, named in the operator's published rules, holds the payment. The currency pays for the jars, and it buys no credit (Line 2).

**Example: the credit trade.** The pottery maker sets the price of the jars: 20 Tidewick credits. In Tidewick's ledger, the cheese maker's balance goes from 0 to −20, and the pottery maker's balance goes up by 20 (Line 1). In Highfold's ledger, the cheese maker pays the fee. Their balance goes down by 1, and the orchestrator's balance goes up by 1.

**Example: paying back.** The cheese maker sells cheese to a restaurant in Tidewick for 25 Tidewick credits. Their balance goes from −20 to +5. So the cheese maker earns credit by selling, and never buys it (Line 2). The balance is a position in Tidewick. It survives any frontend, and Tidewick's records survive any operator (Line 12).

**Example: a default.** If the cheese maker left Tidewick with a debt, the operator would add a default note to the record and never erase it (Line 6). The whole Tidewick market would carry the loss, up to the debt limit. The note would stay on the cheese maker's record, so the next market would see it.

**Example: what stayed home, and what crossed.** The jars went up the mountain, and the cheese went down to the coast. No credit went from one city to the other (Line 4). From this trade, Highfold's ledger shows only the fee, in Highfold credit. Tidewick's ledger shows the visitor account, the jars and the cheese, in Tidewick credit. Only the record crossed: ratings, counts, notes and hashes.

## References

Acemoglu, D., & Johnson, S. (2023). Power and Progress: Our Thousand-Year Struggle Over Technology and Prosperity. PublicAffairs.

Acemoglu, D., & Robinson, J. A. (2012). Why Nations Fail: The Origins of Power, Prosperity, and Poverty. Crown Business.

Acemoglu, D., & Robinson, J. A. (2019). The Narrow Corridor: States, Societies, and the Fate of Liberty. Penguin Press.

Agrawal, R. (2023). Nuts and Bolts: Seven Small Inventions That Changed the World (in a Big Way). W. W. Norton & Company.

Ball, D. W. (2015). The Nature of Matter: Understanding the Physical World [Lecture series]. The Great Courses.

Beil, K. M. (2019). What Linnaeus Saw: A Scientist’s Quest to Name Every Living Thing. Norton Young Readers.

Boyle, R. (2024). Our Moon: How Earth’s Celestial Companion Transformed the Planet, Guided Evolution, and Made Us Who We Are. Random House.

Bullough, O. (2019). Moneyland: The Inside Story of the Crooks and Kleptocrats Who Rule the World. St. Martin’s Press.

Burke, J. (Writer & Host). (1985). The Day the Universe Changed [TV series]. BBC.

Cahill, T. (1995). How the Irish Saved Civilization: The Untold Story of Ireland’s Heroic Role From the Fall of Rome to the Rise of Medieval Europe. Nan A. Talese/Doubleday.

Carter, Z. D. (2020). The Price of Peace: Money, Democracy, and the Life of John Maynard Keynes. Random House.

Cassidy, C. (2020). Who Ate the First Oyster? The Extraordinary People Behind the Greatest Firsts in History. Penguin Books.

Denning, P. J., & Tedre, M. (2019). Computational Thinking. MIT Press.

Dini, P., & Kioupkiolis, A. (2019). The alter-politics of complementary currencies: The case of Sardex. Cogent Social Sciences, 5(1), Article 1646625. https://doi.org/10.1080/23311886.2019.1646625

Doidge, N. (2007). The Brain That Changes Itself: Stories of Personal Triumph From the Frontiers of Brain Science. Viking.

Downs, J. (2021). Maladies of Empire: How Colonialism, Slavery, and War Transformed Medicine. Belknap Press of Harvard University Press.

Emrys, R. (2022). A Half-Built Garden. Tordotcom.

Frank, A., Grinspoon, D., & Walker, S. (2022). Intelligence as a planetary scale process. International Journal of Astrobiology, 21(2), 47–61. https://doi.org/10.1017/S147355042100029X

Gallagher, W. (2016). How the Post Office Created America: A History. Penguin Press.

Gertner, J. (2012). The Idea Factory: Bell Labs and the Great Age of American Innovation. Penguin Press.

Givens, J. R. (2021). Fugitive Pedagogy: Carter G. Woodson and the Art of Black Teaching. Harvard University Press.

Goldstein, J. (2020). Money: The True Story of a Made-Up Thing. Hachette Books.

Goodman, P. S. (2024). How the World Ran Out of Everything: Inside the Global Supply Chain. Mariner Books.

Greco, T. H. (2009). The End of Money and the Future of Civilization. Chelsea Green Publishing.

Hathaway, O. A., & Shapiro, S. J. (2017). The Internationalists: How a Radical Plan to Outlaw War Remade the World. Simon & Schuster.

Herbert, F. (1965). Dune. Chilton Books.

Himanen, P. (2001). The Hacker Ethic and the Spirit of the Information Age. Random House.

Hirschman, A. O. (1970). Exit, Voice, and Loyalty: Responses to Decline in Firms, Organizations, and States. Harvard University Press.

Kimble, M. (2024). City Limits: Infrastructure, Inequality, and the Future of America’s Highways. Crown.

King, B. J. (2002). Biological Anthropology: An Evolutionary Perspective [Lecture series]. The Teaching Company.

The King James Version of the Bible. (1989). Project Gutenberg. https://www.gutenberg.org/ebooks/10 (Original work published 1611)

Kleppmann, M., Wiggins, A., van Hardenberg, P., & McGranaghan, M. (2019). Local-first software: You own your data, in spite of the cloud. In Proceedings of the 2019 ACM SIGPLAN International Symposium on New Ideas, New Paradigms, and Reflections on Programming and Software (pp. 154–178). Association for Computing Machinery. https://doi.org/10.1145/3359591.3359737

Klinenberg, E. (2018). Palaces for the People: How Social Infrastructure Can Help Fight Inequality, Polarization, and the Decline of Civic Life. Crown.

Knapp, G. F. (1924). The State Theory of Money (H. M. Lucas & J. Bonar, Trans.; Abridged ed.). Macmillan for the Royal Economic Society. (Original work published 1905)

Krell, M. (2022). Taking Down Backpage: Fighting the World’s Largest Sex Trafficker. New York University Press.

Kuang, R. F. (2022). Babel, or the Necessity of Violence: An Arcane History of the Oxford Translators’ Revolution. Harper Voyager.

Kurlansky, M. (2002). Salt: A World History. Walker & Company.

Kurlansky, M. (Ed.). (2009). The Food of a Younger Land: A Portrait of American Food—Before the National Highway System, Before Chain Restaurants, and Before Frozen Food, When the Nation’s Food Was Seasonal, Regional, and Traditional—From the Lost WPA Files. Riverhead Books.

Kurlansky, M. (2022). The Importance of Not Being Ernest: A Writing Life With an Uninvited Hemingway (A. Grupper, Narr.) [Audiobook]. Recorded Books.

Laozi. (1995). The Tao Teh King, or the Tao and Its Characteristics (J. Legge, Trans.). Project Gutenberg. https://www.gutenberg.org/ebooks/216 (Original work published 1891)

Laurie, B., Langley, A., & Kasper, E. (2013). Certificate Transparency (RFC 6962). Internet Engineering Task Force. https://doi.org/10.17487/RFC6962

Lessig, L. (1999). Code and Other Laws of Cyberspace. Basic Books.

Mackie, T., & Collins, J. (Hosts). (2015–present). BibleProject [Audio podcast]. BibleProject. https://bibleproject.com/podcasts/shows/the-bible-project-podcast/

Marks, R. J. (2022). Non-Computable You: What You Do That Artificial Intelligence Never Will. Discovery Institute Press.

Mars, R., & Kohlstedt, K. (2020). The 99% Invisible City: A Field Guide to the Hidden World of Everyday Design. Houghton Mifflin Harcourt.

Mayshar, J., Moav, O., & Pascali, L. (2022). The origin of the state: Land productivity or appropriability? Journal of Political Economy, 130(4), 1091–1144. https://doi.org/10.1086/718372

Mitchell Innes, A. (1913). What is money? The Banking Law Journal, 30, 377–408.

Montgomery, D. R., & Biklé, A. (2022). What Your Food Ate: How to Heal Our Land and Reclaim Our Health. W. W. Norton & Company.

Moore, B. J. (1988). Horizontalists and Verticalists: The Macroeconomics of Credit Money. Cambridge University Press.

Neeley, T. (2021). Remote Work Revolution: Succeeding From Anywhere. Harper Business.

Network Theory Applied Research Institute. (2025, October). Addressing democratic information velocity (P1-002). https://www.ntari.org/post/ntari-whitepaper-addressing-democratic-information-velocity

Network Theory Applied Research Institute. (2026, January). The material culture of democratic deliberation. https://www.ntari.org/post/the-material-culture-of-democratic-deliberation

Norman, D. (2013). The Design of Everyday Things (Revised and expanded ed.). Basic Books.

Oklahoma Commission to Study the Tulsa Race Riot of 1921. (2001). Tulsa Race Riot: A Report by the Oklahoma Commission to Study the Tulsa Race Riot of 1921. https://www.okhistory.org/research/forms/freport.pdf

Orzel, C. (2022). A Brief History of Timekeeping: The Science of Marking Time, From Stonehenge to Atomic Clocks. BenBella Books.

Ostrom, E. (1990). Governing the Commons: The Evolution of Institutions for Collective Action. Cambridge University Press.

Paine, T. (2016). Common Sense. Coventry House Publishing. (Original work published 1776)

Pomerantsev, P. (2019). This Is Not Propaganda: Adventures in the War Against Reality. Faber & Faber.

Randall, D. K. (2019). Black Death at the Golden Gate: The Race to Save America From the Bubonic Plague. W. W. Norton & Company.

Reynolds, N. (2022). Need to Know: World War II and the Rise of American Intelligence. Mariner Books.

Roose, K. (2021). Futureproof: 9 Rules for Humans in the Age of Automation. Random House.

Rosenberg, M. B. (2015). Nonviolent Communication: A Language of Life (3rd ed.). PuddleDancer Press.

Rousseau, J.-J. (2004). The Social Contract (M. Cranston, Trans.). Penguin Books. (Original work published 1762)

Schansberg, D. E. (Host). (2020–present). The Word Diet [Audio podcast]. Spotify. https://open.spotify.com/show/68ZcqIzWbR1uSU9EYnMpQi

Scharf, C. (2021). The Ascent of Information: Books, Bits, Genes, Machines, and Life’s Unending Algorithm. Riverhead Books.

Scholz, T. (2016). Platform Cooperativism: Challenging the Corporate Sharing Economy. Rosa Luxemburg Stiftung.

Scott, J. C. (1998). Seeing Like a State: How Certain Schemes to Improve the Human Condition Have Failed. Yale University Press.

Seo, B. (2022). Good Arguments: How Debate Teaches Us to Listen and Be Heard. Penguin Press.

Shapiro, S. J. (2023). Fancy Bear Goes Phishing: The Dark History of the Information Age, in Five Extraordinary Hacks. Farrar, Straus and Giroux.

Small, S. A. (2021). Forgetting: The Benefits of Not Remembering. Crown.

Smith, J. E. H. (2022). The Internet Is Not What You Think It Is: A History, a Philosophy, a Warning. Princeton University Press.

Srinivasan, B. (2022). The Network State: How to Start a New Country. https://thenetworkstate.com

Tau, B. (2024). Means of Control: How the Hidden Alliance of Tech and Government Is Creating a New American Surveillance State. Crown.

Thomas, D., & Hunt, A. (2019). The Pragmatic Programmer: Your Journey to Mastery (20th anniversary ed.). Addison-Wesley.

Toffler, A. (1980). The Third Wave. William Morrow.

Vernadsky, V. I. (1998). The Biosphere (D. B. Langmuir, Trans.). Copernicus. (Original work published 1926)

Zaitchik, A. (2022). Owning the Sun: A People’s History of Monopoly Medicine From Aspirin to COVID-19 Vaccines. Counterpoint.

### Websites

Abarim Publications. (n.d.). Weird Patterns in History and Movies. https://www.abarim-publications.com/patternsMovies.html

All Crypto Whitepapers. (n.d.). The crypto whitepaper database. https://www.allcryptowhitepapers.com/whitepaper-overview/

Andrewism. (n.d.). Home [YouTube channel]. YouTube. https://www.youtube.com/@Andrewism

The Collective Intelligence Project. (n.d.). The Collective Intelligence Project. https://www.cip.org/

Investopedia. (n.d.). Investopedia. https://www.investopedia.com/

Network Theory Applied Research Institute, Inc. — 501(c)(3) — EIN 92-3047136 — info@ntari.org
