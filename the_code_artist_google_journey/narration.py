"""Full narration script for "What Happens When You Type Google.com?"

Each chapter is a list of voiceover segments. One segment = one
`with self.voiceover(...)` block in the matching scene, so the script and the
animation stay in lockstep. Bookmarks (<bookmark mark='x'/>) are stripped
before synthesis and used by the scenes to fire animations on exact words.

Run `python tools/script_report.py` to see word counts and estimated runtime.
"""

OPENING = [
    "Every single day, billions of people open their browsers, type a website address, "
    "press <bookmark mark='enter'/>Enter, and expect something almost magical to happen.",

    "Within seconds, a webpage appears. But have you ever wondered what actually happens "
    "between the moment you press Enter <bookmark mark='freeze'/>and the moment Google appears on your screen?",

    "Here's the thing. Your computer doesn't magically know where Google lives. "
    "It has to <bookmark mark='discover'/>discover an address, "
    "<bookmark mark='communicate'/>communicate across networks, "
    "<bookmark mark='secure'/>establish a secure connection, "
    "<bookmark mark='request'/>request information, "
    "<bookmark mark='receive'/>receive a response, "
    "and <bookmark mark='transform'/>transform that response into the webpage you see.",

    "And all of this happens incredibly fast. Today, we're going to follow that journey, "
    "step by step. <bookmark mark='timeline'/>User, browser, DNS, the internet, a server, a response, "
    "and finally, a webpage.",

    "And to understand just how fascinating it is, <bookmark mark='dive'/>we're going to travel "
    "through the internet itself.",
]

BROWSER = [
    "The instant you press Enter, your browser starts thinking. First it has to decide what you "
    "typed. Is it a search phrase, or an address? <bookmark mark='decide'/>Something like google dot com "
    "looks like an address, so the browser treats it as one.",

    "Let's break down a full address, because every part has a job. "
    "<bookmark mark='split'/>Take this one. "
    "<bookmark mark='scheme'/>HTTPS is the protocol, the set of rules the browser will speak. "
    "<bookmark mark='host'/>www dot google dot com is the hostname, the name of the machine we want. "
    "<bookmark mark='path'/>Slash search is the path, the specific resource on that machine. "
    "<bookmark mark='query'/>And question mark q equals technology is a query parameter, extra "
    "information handed to the server.",

    "If you only type google dot com, the browser fills in the missing pieces. And for sites on "
    "the browser's built in HSTS list, which includes Google, it goes straight to secure "
    "HTTPS without ever trying plain HTTP.",

    "Now here's what most people never think about. <bookmark mark='vault'/>Before touching the network, "
    "the browser checks what it already knows. <bookmark mark='conn'/>Is there an open connection to this "
    "server it can reuse? <bookmark mark='dns'/>Has it recently looked up this name? "
    "<bookmark mark='files'/>Are parts of the page already cached?",

    "If the answers are yes, entire steps of this journey can be skipped. That's a big reason pages "
    "you visit often feel instant. But let's assume the browser knows nothing. "
    "<bookmark mark='zoom'/>It has a name. It needs an address.",
]

DNS = [
    "<bookmark mark='ask'/>I know Google's name, but where is it? That's the problem your computer "
    "has right now.",

    "Think about your phone's contact list. <bookmark mark='book'/>You remember people by name, "
    "but your phone needs the number to actually call them. "
    "<bookmark mark='missing'/>Computers work the same way. On a network, machines find each other "
    "using numeric IP addresses, not names.",

    "The system that turns names into addresses is called DNS, the Domain Name System. "
    "<bookmark mark='directory'/>Think of it as the internet's address discovery service, "
    "a giant directory spread across thousands of servers.",

    "Here's a simplified version of the journey. <bookmark mark='local'/>First, your browser and operating "
    "system check their own caches. If the answer isn't there, "
    "<bookmark mark='resolver'/>your computer asks a DNS resolver. Usually that's run by your "
    "internet provider, or a public service you chose.",

    "The resolver may already know the answer, because someone else asked recently. "
    "If not, it goes looking. <bookmark mark='root'/>It starts at a root server. The root doesn't know "
    "Google's address, but it knows who handles every dot com name, so it points the resolver "
    "<bookmark mark='tld'/>to the dot com top level domain servers.",

    "The dot com servers don't have the final answer either. <bookmark mark='auth'/>But they know which "
    "nameservers are authoritative for google dot com, the servers that hold Google's official records. "
    "<bookmark mark='record'/>Those authoritative servers return the record the resolver asked for.",

    "That record comes in two common flavors. <bookmark mark='a'/>An A record holds an IP version four "
    "address, something shaped like one forty two dot two fifty dot x dot x. "
    "<bookmark mark='aaaa'/>A quad A record holds a longer IP version six address. "
    "And to be clear, that number is just an illustrative pattern. "
    "Google's addresses vary by location and change over time.",

    "<bookmark mark='return'/>The answer travels back to the resolver, and then to your computer. "
    "<bookmark mark='cache'/>Along the way it gets cached, but not forever. Every record carries a "
    "<bookmark mark='ttl'/>time to live, or TTL, which says how many seconds it may be reused "
    "before someone has to ask again.",

    "So in real life, most lookups never touch every server on this chart. Caches answer most "
    "questions in a few milliseconds. But finding Google's address is only the beginning. "
    "<bookmark mark='destination'/>Now we actually have to get there.",
]

NETWORK = [
    "That IP address is really a destination somewhere on Earth. "
    "<bookmark mark='globe'/>And between you and that destination sits the largest machine humanity "
    "has ever built. The internet.",

    "But the internet isn't one network. <bookmark mark='networks'/>It's tens of thousands of "
    "independent networks, run by internet providers, universities, cloud companies and governments, "
    "all agreeing to pass traffic to one another.",

    "Your data doesn't travel as one big block. <bookmark mark='split'/>It gets broken into small "
    "chunks called packets. Imagine shipping a big delivery as many smaller parcels, each labeled "
    "and each free to take its own route.",

    "Every packet carries a header. <bookmark mark='header'/>Think of it as a shipping label: "
    "where it came from, where it's going, and enough information to put everything back in order "
    "at the other end.",

    "<bookmark mark='home'/>The first stop is your home router, which hands the packets to your "
    "internet service provider. From there, <bookmark mark='hop'/>each router along the way reads the "
    "destination address and forwards the packet one step closer.",

    "Routers don't know the whole path. They only know the best next hop, using routing tables built "
    "from information they constantly share with their neighbors. Between big networks, a routing "
    "protocol called BGP handles that conversation.",

    "<bookmark mark='diverge'/>So the path isn't a straight line, and packets from the same request "
    "can take different routes. Large services also run in many locations, so you're usually routed "
    "to infrastructure fairly close to you, not one single building. "
    "<bookmark mark='arrive'/>Packets that arrive out of order are put back together at the destination.",
]

SECURITY = [
    "Before your browser asks for a webpage, it has to open a conversation. "
    "Browsers and servers talk using HTTP, the Hypertext Transfer Protocol. "
    "<bookmark mark='plain'/>Plain HTTP sends everything as readable text, and anyone on the path "
    "could read or change it. HTTPS wraps that conversation in a protective layer called "
    "<bookmark mark='tls'/>TLS.",

    "The traditional setup starts with TCP, which creates a reliable connection using a "
    "three way handshake. <bookmark mark='syn'/>The client says SYN, I'd like to talk. "
    "<bookmark mark='synack'/>The server replies SYN ACK, I hear you, let's talk. "
    "<bookmark mark='ack'/>And the client confirms with ACK. Now the connection is open.",

    "Next comes the TLS handshake. <bookmark mark='hello'/>The browser and server agree on which "
    "security settings they both support. But how does your computer know it can trust the server? "
    "<bookmark mark='cert'/>The server presents a digital certificate.",

    "<bookmark mark='zoomcert'/>The certificate states which domain it belongs to, "
    "<bookmark mark='issuer'/>who issued it, a trusted certificate authority, "
    "<bookmark mark='validity'/>and the dates it's valid for. "
    "<bookmark mark='verify'/>The browser checks the authority's signature, the domain name and the "
    "dates. The server also proves it holds the private key that matches the certificate.",

    "Now something even more interesting happens. <bookmark mark='keys'/>Using public key cryptography, "
    "the two sides each contribute a piece of a calculation and arrive at the same shared secret, "
    "without ever sending that secret across the network. From it they derive session keys.",

    "And those session keys use fast symmetric encryption for everything that follows. "
    "<bookmark mark='encrypt'/>A readable message becomes scrambled ciphertext. "
    "<bookmark mark='decrypt'/>Only the other end, holding the same session key, can turn it back. "
    "If anyone tampers with it along the way, the change is detected.",

    "One more thing. <bookmark mark='quic'/>Modern browsers often skip TCP entirely and use "
    "HTTP three over a protocol called QUIC, which runs on UDP and folds the security handshake "
    "into connection setup. Which path you get depends on what the browser and server support, "
    "and if a connection is already open, none of this has to happen again.",

    "<bookmark mark='tunnel'/>Either way, the result is the same. A secure tunnel between you and the "
    "server. Now we can finally ask for something.",
]

HTTP = [
    "Through that secure tunnel, your browser sends an HTTP request. Here's an illustrative "
    "version of what it says.",

    "<bookmark mark='method'/>The first line holds the method. GET means give me something. It "
    "normally retrieves information without changing anything. "
    "<bookmark mark='path'/>Next is the path, just a slash, which means the homepage. "
    "<bookmark mark='version'/>Then the protocol version.",

    "Below that come headers, labeled pieces of extra information. "
    "<bookmark mark='host'/>Host says which website we want, since one server can host many sites. "
    "<bookmark mark='accept'/>Accept says what kind of content the browser can handle. "
    "<bookmark mark='agent'/>User Agent describes the browser itself.",

    "Real browsers send more than this. <bookmark mark='cookies'/>They add language preferences, "
    "compression support, and often cookies, small pieces of data that help a site remember you. "
    "Some requests, like submitting a form, also carry a body with data inside. A simple GET doesn't.",

    "One honest caveat. This text layout is how HTTP one point one looks. Versions two and three "
    "pack the same ideas into a compact binary format, so treat this as a readable picture, "
    "not the literal bytes.",

    "<bookmark mark='seal'/>Our request gets sealed up, encrypted, <bookmark mark='send'/>and sent "
    "through the tunnel. <bookmark mark='arrive'/>A few milliseconds later, it arrives.",
]

SERVERS = [
    "And here's where things get massive. <bookmark mark='hall'/>Services the size of Google don't run "
    "on one computer. They run on enormous fleets of machines spread across data centers around "
    "the world.",

    "What you're about to see is a conceptual picture of how large web services can work, not a map "
    "of Google's private systems. <bookmark mark='gateway'/>Your request first reaches an entry point "
    "at the edge of the network.",

    "<bookmark mark='lb'/>A load balancer decides which machine should handle it. Its job is to "
    "spread millions of requests across many servers, so no single machine gets overwhelmed, and "
    "<bookmark mark='fail'/>if one server fails, traffic simply flows to the others.",

    "<bookmark mark='app'/>The chosen application service figures out what you asked for. Building a "
    "response might mean calling several other internal services, <bookmark mark='data'/>reading "
    "from databases, or grabbing ready made results from a cache, which is far faster than computing "
    "them again.",

    "<bookmark mark='parallel'/>All of this happens in parallel across many machines at once. "
    "That's what people mean by a distributed system. Many computers cooperating so they act like "
    "one giant one.",

    "<bookmark mark='package'/>Finally, the pieces come together into a response. The main HTML "
    "document, plus references to the CSS, JavaScript and images the page needs. "
    "<bookmark mark='return'/>And it's time to send it home.",
]

RESPONSE = [
    "The server answers with an HTTP response. <bookmark mark='status'/>The first line holds a "
    "status code, a three digit number that sums up how things went. Two hundred, OK, means success.",

    "<bookmark mark='codes'/>You've probably met some others. Three oh one is a permanent redirect, "
    "and in fact typing plain google dot com often triggers one, sending you to the www address. "
    "Three oh two is a temporary redirect. Four oh four means not found. And five hundred means "
    "something broke on the server.",

    "<bookmark mark='headers'/>Next come response headers, like content type, which tells the browser "
    "it's receiving HTML. <bookmark mark='body'/>And then the body, the actual document.",

    "<bookmark mark='open'/>But the HTML is just the start. As the browser reads it, it discovers "
    "stylesheets, scripts, images and fonts, <bookmark mark='waterfall'/>and fires off more requests "
    "to fetch them, often many at the same time. <bookmark mark='cached'/>Anything already in the "
    "cache can be reused instead of downloaded again.",
]

RENDERING = [
    "Now your browser holds a pile of code. Text, really. So how does that text become the page "
    "you see? <bookmark mark='code'/>Let's zoom into the HTML.",

    "HTML describes structure. <bookmark mark='parse'/>The browser reads it tag by tag, "
    "and builds a tree called the DOM, the Document Object Model. "
    "<bookmark mark='tree'/>The document contains a div, and the div contains a heading and a paragraph. "
    "Every element becomes a node in that tree.",

    "<bookmark mark='css'/>Meanwhile, the browser parses the CSS, the rules that describe how "
    "things should look, and builds a second structure called the CSS O M. "
    "<bookmark mark='attach'/>Each rule attaches to the elements it matches.",

    "<bookmark mark='render'/>The browser combines the two into a render tree, containing only the "
    "things that will actually be visible, along with their final styles.",

    "<bookmark mark='layout'/>Then comes layout. The browser calculates the exact size and position of "
    "every box on the screen. <bookmark mark='positions'/>Where the heading sits, how wide the paragraph "
    "is, where each line wraps.",

    "<bookmark mark='paint'/>Next is paint. The browser fills in pixels. Colors, text, borders, "
    "shadows and images.",

    "<bookmark mark='composite'/>And finally, compositing. The page is drawn in separate layers, and "
    "the graphics hardware stacks those layers together to produce the final frame. "
    "<bookmark mark='merge'/>That's what lets scrolling and animation stay smooth.",

    "Real browsers don't run these steps in one tidy line. They overlap and optimize constantly. "
    "<bookmark mark='js'/>And JavaScript can change the DOM at any moment, fetch more data, "
    "and send parts of this pipeline running again.",

    "<bookmark mark='reveal'/>But when it all comes together, you get this. A search box, waiting "
    "for your question. The end of a journey that crossed the world and back.",
]

RECAP = [
    "<bookmark mark='type'/>So let's watch it one more time, at full speed. "
    "<bookmark mark='run'/>A URL. DNS finds the address. Routers carry the packets. A secure "
    "connection opens. The request goes out, the server gets to work, the response comes back, "
    "and the browser paints the page.",

    "So the next time you type a website address into your browser, remember that you're not "
    "simply opening a webpage. You're triggering an incredible chain of events involving distributed "
    "networks, naming systems, cryptography, servers, software protocols, and rendering engines.",

    "All working together in milliseconds to turn a simple address into an experience on your "
    "screen. And that's the fascinating thing about technology. What looks simple on the surface "
    "often hides an extraordinary amount of engineering underneath.",

    "<bookmark mark='logo'/>If you enjoyed this journey, subscribe to The Code Artist, where we break "
    "down the technology behind the world around us. Because understanding how things work changes "
    "the way you see them.",
]

CHAPTERS = {
    "01 Opening": OPENING,
    "02 Browser": BROWSER,
    "03 DNS": DNS,
    "04 Network": NETWORK,
    "05 Security": SECURITY,
    "06 HTTP Request": HTTP,
    "07 Servers": SERVERS,
    "08 Response": RESPONSE,
    "09 Rendering": RENDERING,
    "10 Recap": RECAP,
}
