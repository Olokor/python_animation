# How NVIDIA Built the AI Revolution

MindScope narration master script.

## Cold Open

*[INTRO: silent title card, 6s]*

## Chapter 1: The Company Nobody Expected to Dominate

**CH01_SC01** (28.1667s)

Right now, in a building the size of several football fields, hundreds of thousands of computer chips are running flat out. They never sleep. They drink electricity like a small city. And every one of them is doing the same strange job: multiplying enormous grids of numbers, trillions of times a second. That is what artificial intelligence actually looks like. Not a robot. A warehouse full of arithmetic.

**CH01_SC02** (22.1333s)

When a chatbot answers your question, the answer comes out of chips like these. When a car reads the road, when a lab predicts the shape of a protein, when a video game paints a sunset in real time, it is usually the same family of chip underneath. And for most of the last decade, the great majority of those chips have carried one name. NVIDIA.

**CH01_SC03** (22.2333s)

On October 29th, 2025, NVIDIA became the first company in history to be valued at five trillion dollars. Here's the thing though. Rewind thirty years and you find a tiny startup that nearly nobody outside the industry had heard of, with one product, and that product was failing. The company was months away from running out of money.

**CH01_SC04** (21.4333s)

So this is the question for the next half hour. How did a company that started out making graphics chips for video games end up as the engine of the AI revolution? The answer is not one brilliant invention. It's a near-death experience, a bet that looked foolish for almost ten years, and a stubborn idea about what a computer could be.

## Chapter 2: The Man Behind the Company

*[CH02_TITLE: silent title card, 5s]*

**CH02_SC01** (28.6333s)

Jensen Huang was born in Taiwan in 1963 and spent part of his childhood in Thailand. When he was nine, his parents sent him and his older brother to the United States to live with relatives. The two boys ended up at a boarding school in rural Kentucky, where Jensen, the youngest kid on campus, was given the job of cleaning the bathrooms. His family later settled in Oregon. At fifteen he got a job at a Denny's, washing dishes, then clearing tables.

**CH02_SC02** (30.7333s)

He studied electrical engineering at Oregon State University and graduated in 1984. Then he went straight into the chip business. First at AMD, designing microprocessors. Then at LSI Logic, a company that built custom chips for other companies. On the side he earned a master's degree from Stanford, finishing in 1992. By thirty he understood two things most engineers only learn one of: how chips are built, and how they are sold.

**CH02_SC03** (26.3333s)

At LSI Logic he worked with two engineers from Sun Microsystems, Chris Malachowsky and Curtis Priem. They built graphics hardware for expensive workstations, and they were restless. The three of them started meeting at a Denny's in San Jose, drinking coffee for hours and arguing about one idea. On April 5th, 1993, they made it official. They founded a company and called it NVIDIA.

**CH02_SC04** (29.5s)

The idea was simple to say and very hard to do. Personal computers were about to become powerful enough for real three-dimensional graphics, but the main processor could not handle the math alone. Somebody would have to build a dedicated chip for it. And the founders believed the thing that would pull that chip into millions of homes was not spreadsheets. It was video games. With backing from two venture firms, Sequoia Capital and Sutter Hill Ventures, they got to work.

**CH02_SC04B** (22.8333s)

Even the name was a statement. Early on, the founders labeled their files with the letters N V, for next version. When they needed a company name they went looking for words that contained those letters and landed on invidia, the Latin word for envy. The ambition was not subtle. Build something so good that everyone else in the industry would be green with it.

**CH02_SC05** (32.1667s)

There was one problem. In 1993 the market they were chasing did not exist yet. No games needed their chip, because no chip like it was out there. And they were not alone. Within a few years, dozens of companies were racing to build 3D graphics hardware. Names like 3dfx, ATI, S3, Matrox and Rendition. That is the danger of being early. You spend your money teaching the world to want something, and then you have to survive long enough to sell it.

## Chapter 3: The NV1 Disaster

*[CH03_TITLE: silent title card, 5s]*

**CH03_SC01** (27.4333s)

NVIDIA's first product arrived in 1995. It was called the NV1, and it tried to do everything. Two-D graphics, three-D graphics, sound, even a port for Sega Saturn game controllers, all on a single chip. It was sold on a card called the Diamond Edge 3D. On paper it was a remarkable piece of engineering. In practice it was built on one decision that would almost end the company.

**CH03_SC02** (35.3333s)

Let's break it down. To draw a 3D object, a computer has to describe its surface with simple shapes. Almost everybody was settling on triangles. Flat, simple, easy to calculate. NVIDIA chose something more elegant. The NV1 drew with curved four-sided patches, called quadratic surfaces. One curved patch could do the work of many flat triangles. A sphere looked smoother with far fewer pieces. It was clever. It was also different from what everybody else was doing.

**CH03_SC03** (31.9667s)

And then the market picked a side. Microsoft released Direct3D, its standard way for Windows games to talk to graphics hardware, and Direct3D was built around triangles. Game studios followed the standard. Competing chips followed the standard. Suddenly NVIDIA's elegant chip spoke a language almost no game was written in. Developers did not want to rebuild their games for one unusual card. Sales stalled. The roadmap the founders had drawn came apart.

**CH03_SC04** (25.1333s)

There was one lifeline, and it made things worse before it made them better. Sega had hired NVIDIA to design the graphics chip for its next console, using the same curved surface approach. Partway through, Huang understood that this path was a dead end. If NVIDIA finished the chip, it would be building the wrong thing. If it stopped, Sega would not pay, and NVIDIA would be bankrupt.

**CH03_SC05** (29.7s)

So he went to Sega's Shoichiro Irimajiri and told him the truth. The approach was wrong. Sega should find another partner. And then he asked for something he had no right to ask for. He needed Sega to pay anyway. Irimajiri persuaded Sega to turn the remaining contract money into a five million dollar investment in NVIDIA. Huang has said he warned them the money would probably be lost. It bought about six months.

**CH03_SC06** (26.0667s)

Those six months were brutal. NVIDIA laid off more than half its staff. The engineers who stayed threw out the curved surfaces and started again with triangles, designing a chip to fit the standard the industry had chosen. There was no money for a second attempt. Inside the company a line took hold that Huang repeated for years afterward. Our company is thirty days from going out of business.

## Chapter 4: The Gaming Revolution

*[CH04_TITLE: silent title card, 5s]*

**CH04_SC01** (28.3333s)

The chip that came out of that scramble was the RIVA 128, released in 1997. It drew triangles, it worked with Direct3D, and it was fast. It sold about a million units in its first four months. NVIDIA had gone from nearly dead to a serious contender. In January 1999 the company went public. To see why these chips mattered so much, look at what a graphics card actually has to do.

**CH04_SC02** (26.2333s)

Your screen is a grid of tiny dots called pixels. A modest display has around two million of them. A game has to decide the color of every single one, and then do it again, sixty times a second. The world inside the game is not made of pixels, though. It is made of triangles. Thousands of them, stitched into characters, walls and landscapes, each one wrapped in an image called a texture.

**CH04_SC03** (27.5333s)

So for every frame the hardware runs the same routine. Take each corner of each triangle and work out where it lands on the screen. Figure out which pixels each triangle covers. Then color those pixels using textures and light. What this really means is millions of small calculations that barely depend on each other. This pixel does not need to wait for that pixel. They can all be worked out at the same time.

**CH04_SC04** (28.9333s)

A general purpose processor is the wrong tool for that. It is built to do complicated things one after another. Graphics needs simple things done all at once. In 1999 NVIDIA released the GeForce 256 and marketed it as the world's first GPU, a graphics processing unit. It moved even more of the geometry math onto the chip. Gamers bought them by the millions, and every year the chips got more parallel and more powerful.

**CH04_SC05** (37.4s)

The market that once held dozens of rivals thinned out quickly. In 2000, Microsoft chose NVIDIA to supply the graphics chip for its first Xbox. At the end of that same year, NVIDIA bought the assets of 3dfx, the company that had defined 3D gaming just a few years earlier. Then came one more change, and it turned out to matter more than any deal. Starting in 2001, GeForce chips let game developers write their own small programs, called shaders, that ran directly on the graphics hardware. The chip was no longer a fixed machine. It was becoming a computer you could program.

## Chapter 5: CUDA: The Bet That Changed Everything

*[CH05_TITLE: silent title card, 5s]*

**CH05_SC01** (30.7333s)

By the early two thousands, something odd was sitting inside ordinary gaming PCs. A chip that could do a staggering amount of arithmetic in parallel, sold for a few hundred dollars. Scientists noticed. A few of them started tricking graphics cards into doing physics and chemistry, by disguising their equations as pictures. It worked, but it was painful. One of those researchers, a Stanford graduate student named Ian Buck, built a better way, and then NVIDIA hired him.

**CH05_SC02** (22.5667s)

To see why this mattered, picture two kinds of workplace. A CPU is a small team of brilliant specialists. Hand any one of them a hard, tangled problem and they will work through it, step by step, faster than anyone. But there are only a few of them. Give that team a million simple tasks and they still do them more or less one at a time.

**CH05_SC03** (25.3s)

A GPU is the opposite. It is a factory floor with thousands of workers. No single worker is a genius. Each one can only do simple sums. But they all work at the same moment. Hand that floor a million small tasks and they vanish almost instantly. The catch is that the job has to be the kind you can split into many independent pieces.

**CH05_SC04** (28.3667s)

It turns out a huge amount of science looks exactly like that. Weather models, drug simulations, seismic imaging, financial risk. Underneath, they are giant grids of numbers, matrices, being multiplied and added over and over. Each cell in the answer can be worked out on its own. That is the same shape as coloring pixels. The hardware gamers had paid for was, almost by accident, a scientific instrument.

**CH05_SC05** (28.8333s)

In November 2006, alongside a new chip called the GeForce 8800, NVIDIA announced CUDA. CUDA was a set of software tools that let programmers write ordinary code, in a language close to C, and run it on the graphics card. No more disguising math as pictures. NVIDIA gave the tools away for free. And it made a decision that mattered even more: CUDA would work on every GPU the company shipped, not just an expensive special model.

**CH05_SC06** (31.5333s)

That decision was costly. Making every chip programmable took extra circuitry, which made every chip more expensive to build, including the ones going to gamers who would never write a line of code. Profit margins took the hit. Wall Street did not see the point, and when the financial crisis arrived in 2008, NVIDIA's share price collapsed. But the logic was long term. Hardware can be copied. A whole world of software built on top of your hardware is much harder to copy.

## Chapter 6: The Bet on Researchers

*[CH06_TITLE: silent title card, 5s]*

**CH06_SC01** (21.8s)

The first people to care were researchers. In the mid two thousands, serious computing meant waiting in line for time on a shared supercomputer. A graphics card changed that math. For the price of a gaming PC, a physicist or a biologist could put a small supercomputer under their own desk and run experiments the same afternoon.

**CH06_SC02** (31.5667s)

You will often hear that NVIDIA spent five hundred million dollars on this bet. Treat that number with care. It appears in different forms. Sometimes as the total cost of CUDA, sometimes as a yearly figure, and one detailed history of the company ties a sum of nearly that size to the four years of work on the chip that launched with CUDA. NVIDIA has never published a single audited price tag. What the record does show is a very large investment, sustained for years, with almost no revenue to justify it.

**CH06_SC03** (33.1333s)

And it was not only money. NVIDIA wrote the software libraries scientists needed, so they would not have to. It supported universities that taught parallel programming on its chips. It sent its own engineers to help labs tune their code. In 2009 it started a conference just for these developers. Think of it as planting a seed. One tool, a few hundred users. Then courses, textbooks, libraries, and a generation of students who learned to compute on NVIDIA hardware.

**CH06_SC03B** (31.3667s)

The payoff showed up first in places most people never see. Oil companies used GPUs to map what lies under the sea floor. Hospitals used them to sharpen medical scans. And in 2012, a machine called Titan, at Oak Ridge National Laboratory in Tennessee, became the fastest supercomputer in the world. Inside it, alongside conventional processors, were more than eighteen thousand NVIDIA GPUs. The gaming chip had reached the top of scientific computing.

**CH06_SC04** (33.4667s)

Here is why that matters so much. Code written for CUDA runs on NVIDIA chips and nowhere else. Every new library made the platform more useful, which attracted more developers, who wrote more libraries. A rival could build a chip that was just as fast. It still would not run the software people already depended on. To catch up, a competitor would have to rebuild years of other people's work. That is what a moat looks like in computing. And for a long time, almost nobody noticed it was being dug.

## Chapter 7: The 2012 Breakthrough

*[CH07_TITLE: silent title card, 5s]*

**CH07_SC01** (27.7667s)

While NVIDIA was courting scientists, a different group of researchers was stuck. They wanted computers to recognize what is in a photograph. To push the field, a team led by Fei-Fei Li built ImageNet, a vast collection of labeled pictures, and a yearly contest around it. Over a million training images, a thousand categories. The best systems got the answer wrong roughly a quarter of the time, and progress had slowed to a crawl.

**CH07_SC02** (26.5s)

At the University of Toronto, three people tried an old idea that most of the field had given up on. Alex Krizhevsky, Ilya Sutskever and their advisor Geoffrey Hinton built a neural network. Instead of programmers writing rules for what a cat looks like, the network is shown examples and adjusts itself. The idea was decades old. What it had always lacked was enough data, and enough computing power.

**CH07_SC03** (32.9s)

Here is how it works. An image goes in as a grid of numbers. It passes through layer after layer of simple units, loosely called neurons. Early layers respond to edges and colors. Middle layers combine those into textures and shapes. Later layers respond to whole objects. At first the network guesses at random. Each wrong guess nudges millions of internal settings a tiny bit. Repeat that across a million images, many times over, and the guesses get better.

**CH07_SC04** (28.3s)

All that nudging is matrix arithmetic. The same kind of math a graphics card does all day. Krizhevsky wrote his network in CUDA and trained it on two NVIDIA GeForce GTX 580s. These were not exotic machines. They were gaming cards, the kind you could buy in a shop. Training took about five to six days. On ordinary processors of the time, the same experiment would have been painfully slow.

**CH07_SC05** (34.1333s)

In the 2012 contest, the runner-up had an error rate of 26.2 percent. The Toronto network, later known as AlexNet, scored 15.3. In a field used to fighting over fractions of a point, that was a landslide. It is worth being precise about credit. NVIDIA did not invent deep learning. Researchers did, over decades, and the data came from ImageNet. What the GPU and CUDA did was make the idea practical. Suddenly the experiment fit on a desk.

## Chapter 8: NVIDIA Becomes an AI Powerhouse

*[CH08_TITLE: silent title card, 5s]*

**CH08_SC01** (27.7s)

After 2012, nearly every serious AI lab wanted GPUs, and nearly all of their code was written for CUDA. NVIDIA moved fast. It released software built specifically for neural networks. It began designing chips and whole computers for AI rather than for games. In 2016, Huang personally delivered one of its first AI supercomputers to a small research lab in San Francisco called OpenAI.

**CH08_SC02** (25.5s)

AI work comes in two parts. Training is the learning phase: showing a model enormous amounts of data until its settings are right. It can take thousands of chips running for weeks. Inference is what happens afterward, every time someone actually uses the model. Each request is small, but there are billions of them. Both run on accelerated hardware, and both kept growing.

**CH08_SC03** (26.9s)

At that scale, one chip is not the product anymore. The product is the whole data center. Thousands of GPUs have to behave like a single machine, which means the connections between them matter as much as the chips. So NVIDIA bought a networking company called Mellanox, in a roughly seven billion dollar deal that closed in April 2020. It now sold the processors, the links between them, and the systems they sit in.

**CH08_SC04** (25.6667s)

Stack it all up and you can see what the company had become. Chips at the bottom. Complete systems and networking above them. Then layers of software, and at the top millions of developers who already know how to use it. NVIDIA calls this accelerated computing: stop asking one general purpose processor to do everything, and hand the heavy work to specialized hardware and the software that drives it.

**CH08_SC04B** (26.3333s)

Meanwhile the models kept growing. AlexNet had about sixty million adjustable settings, called parameters. Within a decade, the largest language models had hundreds of billions. Every jump in size demanded more memory, more chips and faster links between them, and each new generation of NVIDIA hardware was designed around exactly those demands. The models and the machines were now growing up together.

**CH08_SC05** (34.7333s)

Then, in late 2022, ChatGPT put generative AI in front of the public, and every large technology company decided it needed far more computing power immediately. Look at the numbers. In the fiscal year that ended in January 2023, NVIDIA's revenue was about 27 billion dollars. Three years later, in fiscal 2026, it was 215.9 billion. Of that, 193.7 billion came from data centers. The gaming company was now an infrastructure company.

**CH08_SC06** (27.6s)

The stock market followed. NVIDIA's value passed one trillion dollars in May 2023. Two trillion in March 2024. Three trillion that June. Four trillion in July 2025. And five trillion on October 29th, 2025. A company that once needed a five million dollar rescue had become, for a time, the most valuable business on Earth.

## Chapter 9: What Happens Next?

*[CH09_TITLE: silent title card, 5s]*

**CH09_SC01** (22.7667s)

None of this is guaranteed to last. AMD sells competing AI chips and is investing heavily in its own software. And NVIDIA's biggest customers are also becoming its rivals. Google, Amazon, Microsoft and Meta all design custom accelerators for their own data centers, chips tuned for their own workloads and free of NVIDIA's prices.

**CH09_SC02** (30.5333s)

Then there is politics. Since 2022 the United States has restricted which advanced AI chips can be sold to China, and the rules keep shifting. As recently as November 16th, 2026, the Commerce Department moved to stop Chinese companies renting restricted computing power from data centers in other countries. And NVIDIA does not manufacture its own chips. Its most advanced processors depend on a small number of suppliers, above all TSMC in Taiwan.

**CH09_SC03** (26.6s)

There is also a physical limit. All this computing runs on electricity. The International Energy Agency estimates that data centers used about 415 terawatt hours in 2024, around one and a half percent of the world's electricity, and projects that figure to more than double, to roughly 945, by 2030. Power, cooling and grid connections are becoming as scarce as the chips themselves.

**CH09_SC03B** (26.4333s)

So the shape of the industry is still being decided. Some of the new capacity will be giant shared facilities that NVIDIA likes to call AI factories. Some will be built by governments that want computing power inside their own borders. And as more of the work shifts from training models to running them, cheaper and more specialized chips get a real opening. The next decade of AI infrastructure will not look like the last one.

**CH09_SC04** (25.9s)

And the company itself has changed. On November 12th, 2026, NVIDIA announced that Jensen Huang had resigned as chief executive after thirty-three years, and named its finance chief, Colette Kress, as interim CEO. By the middle of that month the company's market value had fallen to somewhere under four trillion dollars. For the first time, NVIDIA has to show that what was built can outlast the person who built it.

**CH09_SC05** (28.1333s)

Whatever comes next, the lesson of the story holds. NVIDIA did not win because it built a faster chip. Plenty of companies built fast chips, and most of them are gone. It won because it made a long, expensive bet on a different way of computing, parallel, programmable and open to anyone willing to learn it, and then kept paying for that bet through the years when it looked like a mistake. The chip was the product. The patience was the strategy.

## Outro

**OUTRO** (9s)

This is MindScope. Explore ideas. Understand the world.

---
Total words: 3614. Total scene time: 1466.2995999999998s (24.4 min).