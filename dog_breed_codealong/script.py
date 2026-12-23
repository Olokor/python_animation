"""
script.py - every word of the lesson, and everything that happens in the notebook.  ASCII only.
  id SPEAKER text      N = narrator, T = teacher, R = robot.   ~ at the end = a longer pause.   "= title" starts a chapter (and a line in the YouTube timeline)
  >nb cell [n]         the notebook opens at this cell (cells.py). n = type only the first n lines for now.   >board = back to the classroom
  + n|cue              type on, up to line n, when the cue words of the line above are spoken
  @ cue|code|NAME|what it means      the code is marked, and a line appears on the explanation card.  out:text marks something in the output
  ! cue[|n]            run the cell (or show its output up to line n)
Every number in here is checked by data.py.
"""
SAY = {'Scikit-learn': 'Sigh kit learn', 'scikit-learn': 'sigh kit learn', 'A I': 'A.I.', 'ReLU': 'ray loo', 'relu': 'ray loo', 'Keras': 'Kerras', 'keras.applications': 'kerras dot applications', 'keras': 'kerras', 'Colab': 'Co-lab', 'C N N': 'C.N.N.', 'softmax': 'soft max',
       'MobileNetV2': 'Mobile Net vee two', 'MobileNet': 'Mobile Net', 'imagenet': 'image net', 'ImageNet': 'Image Net', 'TensorFlow': 'Tensor Flow', 'Jupyter': 'Jupiter', 'jupyter': 'jupiter', 'matplotlib': 'mat plot lib', 'NumPy': 'num pie', 'numpy': 'num pie',
       'np.expand_dims': 'N P dot expand dims', 'np.concatenate': 'N P dot concatenate', 'np.array': 'N P dot array', 'np for': 'N P for', 'expand_dims': 'expand dims', 'plt.': 'P L T dot ', 'plt': 'P L T', '__init__': 'in it', 'self.name': 'self dot name',
       'image_dataset_from_directory': 'image dataset from directory', 'sparse_categorical_crossentropy': 'sparse categorical cross entropy', 'binary_crossentropy': 'binary cross entropy', 'GlobalAveragePooling2D': 'Global average pooling two D', 'MaxPooling2D': 'Max pooling two D', 'Conv2D': 'Conv two D',
       'ConfusionMatrixDisplay': 'Confusion matrix display', 'BatchNormalization': 'batch normalization', 'RandomFlip': 'Random flip', 'RandomRotation': 'Random rotation', 'RandomZoom': 'Random zoom', 'make_circles': 'make circles', 'make_piles': 'make piles', 'n_samples': 'n samples', 'random_state': 'random state',
       'learning_rate': 'learning rate', 'batch_size': 'batch size', 'image_size': 'image size', 'kernel_size': 'kernel size', 'pool_size': 'pool size', 'validation_data': 'validation data', 'val_accuracy': 'val accuracy', 'class_names': 'class names', 'input_shape': 'input shape', 'include_top': 'include top',
       'height_factor': 'height factor', 'from_predictions': 'from predictions', 'display_labels': 'display labels', 'xticks_rotation': 'x ticks rotation', 'load_img': 'load image', 'img_to_array': 'image to array', 'target_size': 'target size', 'load_model': 'load model', 'exist_ok': 'exist okay',
       'os.makedirs': 'O S dot make dirs', 'os.path.join': 'O S dot path dot join', 'os.listdir': 'O S dot list dir', 'os works': 'O S works', 'shutil': 'shoe till', 'random.shuffle': 'random dot shuffle', 'random.seed': 'random dot seed', 'argmax': 'arg max', 'argsort': 'arg sort', 'isinstance': 'is instance', 'startswith': 'starts with',
       'cmap': 'C map', 'imshow': 'im show', 'subplot': 'sub plot', 'figsize': 'fig size', 'Gradio': 'Gradd ee oh', 'NameError': 'Name error', 'shoe till.copy': 'shoe till dot copy', 'fn is': 'F N is', 'tar unpacks': 'tarr unpacks', 'dot tar': 'dot tarr', 'len of': 'lenn of', 'len counts': 'lenn counts', 'metrics': 'metrics'}
TEXT = """
h1 R I am sixty six percent sure that this is a Chihuahua.
h2 T That's a flower.
h3 R A very calm Chihuahua.~
h4 N This robot has just learned to recognise dog breeds from photos. On its exam, it got ninety percent right. And it still called a flower a Chihuahua. By the end of this video, you'll know how to build it. And you'll know exactly why it did that.
h5 T We start from zero. First, what deep learning is. Then we open a Jupyter notebook, and build the whole project together. You type every cell with us. And I'll explain every class, every method, and every parameter that we use.
h6 R And we show the bad results, too. Especially the bad ones.
h7 N Every chapter is in the timeline under this video, so you can jump to any part. And the link to the dog photos is in the description, so you can code along.~
= What Is Deep Learning?
a1 T Here's a dog. How do you know it's a dog?
a2 R Four legs. And something hanging down at the side.
a3 T Like this table with a towel on it?
a4 R Okay. It needs fur. Lots of fur!
a5 T Now it's a carpet. You see the problem. You know a dog when you see one. But you can't write down the rules.~
a6 N For a long time, this was how computers worked. A person wrote the rules, and the machine followed them. That's fine for adding up a bill. But it fails for things we can't explain ourselves. A face. A voice. A dog.
a7 T Machine learning turns it around. We don't give rules. We give examples. A thousand photos, each one with the right answer written on it. And the machine finds the rules by itself.
a8 R So I'm not following orders. I'm working things out!
a9 T Deep learning is one way of doing that. It uses many tiny workers, called neurons. Let's meet one.~
b1 T This neuron has one job. It decides how much you want to go for a walk. It looks at two clues. Is the sun shining? And is it raining?
b2 T Every clue has an importance. Sun is good news, so it counts plus three. Rain is bad news, so it counts minus four. And you like walks anyway, so you always start with plus one.
b3 T It's a sunny day, with no rain. One means yes, and zero means no. Work it out.
b4 R Sun is one, times three. Three. Rain is zero, times minus four. Zero. Plus my one at the start. That makes four!
b5 T Four is a strong yes. Now a rainy day, with no sun.
b6 R Sun gives zero. Rain is one, times minus four. Minus four. Plus my one. Minus three.
b7 T And here's the important part. When the answer is below zero, this neuron stays silent. It says zero.
b8 R So on a sunny day I shout four. And on a rainy day, I say nothing.~
b9 N And that's a whole neuron. Multiply each clue by its importance. Add everything up. Stay silent if it's below zero. The importances have a name. They're called weights.~
b10 T One neuron is not clever. But put several next to each other, all looking at the same clues, and you have a layer. Then a second layer looks at the answers of the first one. And a third layer looks at the second.
b11 R Like a company. The workers report to a manager, and the manager reports to a bigger manager.
b12 T Good picture. With a photo, the first layer might notice small edges. The next one puts edges together, and notices an ear, or an eye. And the last one says, I think that's a pug.
b13 N The word deep means only this. There are many layers, one after another. So deep learning is learning with many layers.~
= How a Network Learns
c1 R Who chooses the weights? Is there a weight person?
c2 T Nobody chooses them. They start as random numbers, and then the network learns. Here's the smallest example there is. One neuron, with one weight. It guesses how many cups of food a dog needs.
c3 T This dog is size three, and it needs six cups a day. The guess is the weight, times the size. And our weight starts at one.
c4 R One times three. I guess three cups. But the dog needs six. I'm three cups short!
c5 T So the weight is too small. Nudge it up. Try three.
c6 R Three times three is nine. Now it's three cups too many. That is one happy dog.
c7 T Too far. Come back a little. Try two.
c8 R Two times three. Six! The dog is fed, and nothing is left over!~
c9 N Guess. Measure the miss. Nudge the weight. That's all learning is. In a real network it's the same thing, with a million weights. And every one of them gets a tiny nudge, at the same time.
c10 T The size of the miss has a name. The loss. A big loss means very wrong. A small loss means nearly right. And which way should each weight be nudged? The computer works that out for us.
c11 R So I have to be wrong, over and over, until I'm not.
c12 T That's called school.~
= The Project: Name That Breed
d1 T Now, our project. You give the computer a photo of a dog. And it tells you the breed.
d2 N We use a famous collection, called Stanford Dogs. It has twenty thousand, five hundred and eighty photos, of one hundred and twenty breeds. You can download it, and the link is in the description.
d3 N We begin with ten breeds, so that it trains in a few minutes on a normal laptop. Chihuahua. Pug. Beagle. Golden retriever. Labrador. German shepherd. Husky. Malamute. Rottweiler. And Samoyed.
d4 R Wait. The husky and the malamute are the same dog.
d5 T They're not. But remember that you said that. It's going to come back.~
d6 N Here's the plan. One, get the photos. Two, split them into three piles. Three, build a small network from zero, and see how it does. Four, borrow a network that already knows how to see. Five, look at the mistakes. And six, try it in the real world. If it survives that, we turn it into an app.
d7 T But first. What does the computer see, when it opens a photo?
d8 R A dog?
d9 T Numbers. Let's zoom in. A photo is a grid of little squares, called pixels. And every pixel is a number, from zero for black, up to two hundred and fifty five for the brightest.
d10 T A colour photo has three of these grids. One for red, one for green, and one for blue. And we'll use photos that are one hundred and sixty pixels wide, and one hundred and sixty high.
d11 R One sixty, times one sixty, times three. That's seventy six thousand, eight hundred numbers! For one dog!
d12 T So that's our real question. How do you get from seventy six thousand, eight hundred numbers, to one word?~
= Pause: Why Deep Learning?
e1 T Let's pause the project here. There are many ways to teach a machine. So why pick deep learning? Always ask that question, because sometimes it's the wrong choice.
e2 R Fine. We do it my way first. I'll write the rules by hand. Watch me.
k1 R Rule number one. Pointy ears means husky. You there! Husky!
k2 T That's a cat.
k3 R Rule number two. Pointy ears, and it's not a cat!
k4 T And how does the computer know that it's not a cat?
k5 R I need a rule for cats.~
e3 N That road never ends. The dog turns its head. It lies down. It stands in the shade. And every photo needs a new rule. So writing rules by hand is out.
e4 T Second idea. Machine learning, but the simple kind. We give all the pixel numbers straight to a classic model, and let it find the pattern.
e5 T Here's why that's hard. This is a row of six pixels. They're all bright, except for one dark one. That's the nose. And now the dog moves one step to the right.
e6 R The nose is in another box! But it's still the same nose!
e7 T To you, it is. But a simple model has learned that box three is the important one. The dog moves, and the model is lost.~
e8 N So we tested it. Same ten breeds, same photos. First, somebody lazy, who always says pug. Twelve percent right. Then, nearest neighbours. Seventeen. Logistic regression. Twenty five. And a random forest, with four hundred trees. Twenty eight percent.
e9 R So the best one is still wrong about seven dogs out of ten.
e10 T And what was missing? Nobody told those models what to look for. Edges. Ears. A nose. For many years, people wrote clever programs by hand, just to find things like that in a photo.
e11 N That's what makes deep learning different. The layers learn what to look for. They find their own edges, and their own ears, straight from the examples. And what a network has learned to see, can be used again for another job. Remember that second part. It's going to save our project.~
e12 T But let's be fair. When is deep learning the wrong choice? If your data is a table, with things like age and price, a forest is often just as good, and much faster. If you only have a few examples, a big network will just memorise them. And if you must explain every decision, a simple model is easier.
e13 R So deep learning is for pictures, sound and language. Things where nobody can write the rules.
e14 T Exactly. And photos of dogs are a perfect job for it. So let's get our tools ready.~
= Open Your Notebook
na1 T From here on, we write code together. And we do it in a Jupyter notebook. So open one now, and type along with us.
na2 N If you have Python on your computer, open a terminal, and type, pip install notebook. Then type, jupyter notebook. It opens in your browser. Or go to Google Colab, and make a new notebook there. Then there's nothing to install, and you can start for free.
>nb hello
na3 T A notebook is made of boxes, called cells. You write a little code in a cell, and you run only that cell. Here's our first one.
na4 T print is a function. A function does a job for you. And what you put between the brackets, is what it works with.
@print is|print|FUNCTION print( )|shows something on the screen
@between the|'Hello, robot!'|'Hello, robot!'|what it should show
na5 T Now hold shift, and press enter. That runs the cell.
!press enter
na6 R It said hello to me!
na7 T Do you see the number in front of the cell? It tells you in which order the cells were run. And that's important. A notebook remembers everything you ran before. If you skip a cell, the next one may not work.
>nb sum
na8 N One more thing. The last line of a cell shows its answer by itself, even without print. Two plus three. Shift, enter. Five.
!five
na9 R And if I break something?
na10 T Then look in the menu for, restart, and run all. It starts fresh, and runs every cell from the top. That repairs a lot of notebook problems.~

= Class, Object, Method, Parameter
nb1 T Four words will come up all the time today. Class. Object. Method. Parameter. Let's learn them now, with a dog.
>nb dog
nb2 T A class is a plan. This one is the plan for a dog. It says what every dog has, and what every dog can do.
@a class is|class Dog|CLASS Dog|a plan for dogs
nb3 T The part called __init__ runs when a new dog is made. Our dog needs one thing. A name. And self.name means, this dog keeps its own name.
@the part called|__init__|__init__|runs when a dog is made
@and self.name|self.name = name|self.name|this dog's own name
nb4 T Then comes bark. A function that lives inside a class is called a method. So bark is a method of the dog. And times is its parameter. A parameter is a question that the method asks you. Here, the question is, how many times?
@then comes|def bark|METHOD bark( )|something a dog can do
@and times is|times|PARAMETER times|a question: how many?
nb5 N Run the cell. Nothing happens. We only wrote the plan. There's no dog yet.
!run the cell
>nb rex
nb6 T Now we use the plan. Dog, and the name in brackets. That makes one real dog, and we call it rex. A thing that's made from a class is called an object.
@dog, and|Dog('Rex')|Dog('Rex')|make one dog from the plan
@we call it|rex|OBJECT rex|one real dog
nb7 T And now we use the method. rex, dot, bark. And we answer its question. Times equals three.
@rex, dot|rex.bark|rex.bark( )|use the method
@times equals|times=3|times=3|our answer to the question
nb8 R Run it! Woof, woof, woof!
!woof
nb9 R So a class is a plan. An object is a thing made from that plan. A method is what it can do. And a parameter is a question that I have to answer.
nb10 T Perfect. And Keras works exactly like this. A layer is a class. You make one, you answer its questions, and you put it in your network.~

= The Circle Experiment
f1 T Before the dogs, we warm up with something we can draw. Scikit-learn has a small dataset built in, called make_circles. First, our tools.
>nb wimp
nf1 N import means, bring me a toolbox. matplotlib draws charts, and we call it plt, to save typing. keras builds networks. And layers is the box with all the kinds of layers. The last line brings only one function, make_circles.
@matplotlib draws|matplotlib.pyplot|matplotlib|draws charts, we say plt
@keras builds|import keras|keras|builds networks
@and layers|layers|layers|all the kinds of layers
@the last line|make_circles|make_circles|only this one function
!only one
>nb circ
nf2 T make_circles is a function, and it asks us four questions. n_samples is how many dots we want. Three hundred. noise is how messy the circles are. Zero would be two perfect circles.
@make_circles is|make_circles|FUNCTION make_circles( )|makes dots to practise with
@n_samples is|n_samples=300|n_samples = 300|how many dots
@noise is|noise=0.1|noise = 0.1|how messy they are
nf3 T factor is the size of the inner circle, compared with the outer one. Ours is a bit less than half. And random_state is the starting number for the random dots. With the same number, you get the same dots as we do.
@factor is|factor=0.45|factor = 0.45|inner circle: 45% of the outer
@and random_state|random_state=3|random_state = 3|same number, same dots
nf4 T It gives us two things back. Big X holds the places of the dots. Small y holds the colours, as a zero or a one.
@big x|X, y|X|where each dot is
@small y|y = |y|its colour: 0 or 1
nf5 N Run it. The shape is three hundred, two. So, three hundred dots, with two numbers each. How far to the right, and how far up. And y has three hundred answers. The first dot is at minus zero point nine four, and minus zero point three five. Its colour is zero.
!run it
@the shape is|out:(300, 2)|(300, 2)|300 dots, 2 numbers each
>nb scat
nf6 N Now we draw them. plt.scatter puts down one dot for every row. The colon means, all rows. The zero means, the first column, so left and right. And the one is the second column, up and down.
@plt.scatter puts|plt.scatter|FUNCTION plt.scatter( )|one dot for every row
@the colon|X[:, 0]|X[:, 0]|all rows, first column
@and the one|X[:, 1]|X[:, 1]|all rows, second column
nf7 N c is the colour of each dot, so we give it y. And cmap is the set of colours to paint with. Then plt.show puts it on the screen.
@c is the|c=y|c = y|colour by the right answer
@and cmap|cmap='coolwarm'|cmap|which colours to paint with
!then plt.show
nf8 R Two circles! One inside the other!
>board
f2 T On my board, I'll use orange for the middle, and blue for the outside. And the job is simple. I show you a place on the board, and you tell me the colour.
f3 R Easy. The middle is orange, and the outside is blue.
f4 T Easy for you. But a network without hidden layers can only do one thing. It draws one straight line. Orange on this side, blue on that side. Go on, try it.
f5 R Like this? No. Like that? No! Wherever I put it, there are blue dots on both sides!
>nb wsplit
nf9 T Let's train that straight line, in the notebook. But first we hide some dots, for an honest test. The colon cuts a list in two. Up to two hundred and ten, is for learning. From two hundred and ten on, is for the test. That's ninety dots.
@up to two|X[:210]|X[:210]|the first 210, to learn
@from two|X[210:]|X[210:]|the other 90, for the test
!that's ninety
>nb line
nf10 T Now the model. The first line fixes the random start, so your numbers come out close to ours. Then comes Sequential. That's a class. It takes a list of layers, and the data goes through them in order, one after another.
@the first line|set_random_seed(1)|set_random_seed(1)|the same random start
@then comes|keras.Sequential|CLASS Sequential|a list of layers, in order
nf11 N Input says what one example looks like. shape is two, because a dot has two numbers. Then one Dense layer. Dense means that every neuron looks at every clue. And units is how many neurons it has. Here, just one.
@input says|keras.Input|Input( )|what one example looks like
@shape is|shape=(2,)|shape = (2,)|2 numbers for one dot
@then one|layers.Dense|CLASS Dense|every neuron sees every clue
@and units|units=1|units = 1|how many neurons
nf12 T activation is what happens to the sum at the end. sigmoid squeezes any number in between zero and one. So we can read the answer as, how sure are you that it's orange?
@activation is|activation='sigmoid'|activation|what happens to the sum
@sigmoid squeezes|'sigmoid'|'sigmoid'|squeezes it between 0 and 1
!so we can
>nb lcomp
nf13 T compile is a method of the model. It gets the model ready for learning, and it has three questions. The optimizer is the one who does the nudging. We take Adam. And learning_rate is the size of his nudges.
@compile is|model.compile|METHOD compile( )|get ready to learn
@the optimizer|optimizer=|optimizer|who does the nudging
@we take|Adam|CLASS Adam|a good first choice
@and learning_rate|learning_rate=0.02|learning_rate = 0.02|the size of his nudges
nf14 N loss is how we measure the miss. binary_crossentropy is the one for questions with two answers, yes or no. And metrics is what we humans want to read. accuracy, so how many are right.
@loss is|loss='binary_crossentropy'|loss|how we measure the miss
@binary_crossentropy is|'binary_crossentropy'|binary_crossentropy|for 2 answers: yes or no
@and metrics|metrics=['accuracy']|metrics|what we want to read
!accuracy, so
>nb lfit
nf15 T fit is the method that learns. It gets the dots, and their right colours. epochs is how many times it goes through all of them. batch_size is how many dots it looks at, before each nudge. And verbose zero means, be quiet while you work.
@fit is|model.fit|METHOD fit( )|learn from examples
@epochs is|epochs=300|epochs = 300|trips through all the dots
@batch_size is|batch_size=32|batch_size = 32|dots before each nudge
@and verbose|verbose=0|verbose = 0|be quiet while you work
nf16 T And evaluate is the exam. It gives two numbers back. First the loss, and then the accuracy.
@and evaluate|model.evaluate|METHOD evaluate( )|the exam: [loss, accuracy]
f6 N Run it. Zero point four seven. So forty seven percent of the hidden dots are right. With two colours, you get about fifty by tossing a coin.
!run it
@zero point|out:0.46666666865348816|0.4667|47% right
f7 R I lost against a coin.~
>board
f8 T So let's add layers. Two layers, with sixteen neurons each. But I'll change one thing. These neurons never stay silent. They only multiply and add.
f9 N Now we have three hundred and thirty seven weights. Before, we had three. And the result is forty eight percent.
f10 R All that work, for one percent?
f11 T Let's see why, with small numbers. The first layer multiplies by two. The second layer multiplies by three. I put in a one. What comes out?
f12 R One times two is two. And two times three is six.
f13 T Now I put in a five.
f14 R Ten. And then thirty. Hey. That's just times six!
f15 T There it is. Times two, and then times three, is the same as times six. Two straight layers make one straight layer. You can stack a hundred of them, and you still only have one straight line.~
f16 T So we need something that isn't straight. And you've seen it already. It's the neuron that stays silent below zero.
f17 N That little rule is called ReLU. Below zero, the answer is zero. Above zero, the number comes out unchanged. On a chart it's flat, and then it goes up. It's a line, with one bend in it.~
= How a Layer Bends Space
g1 T Let's use that bend, by hand. Here are three dots in a row. Blue at minus two. Orange at zero. And blue at plus two. Find one cut that puts orange on one side, and blue on the other.
g2 R Here? There's a blue on the wrong side. Here? The same problem. It can't be done!
g3 T Not with one cut. So let's use two neurons. The first one just repeats the number. But it stays silent below zero.
g4 R Minus two. Silent, so zero. Then zero stays zero. And plus two gives two.
g5 T The second neuron flips the sign first. Minus becomes plus, and plus becomes minus. Then it does the same thing.
g6 R Minus two becomes two. Zero is still zero. And plus two becomes minus two. Silent. Zero.
g7 T Now add the two neurons together, for every dot.
g8 R Blue gives two. Orange gives zero. And blue gives two.
g9 T So where's your cut now?
g10 R At one! Everything above one is blue, and everything below is orange! It works!~
g11 N Look at what happened. The cut is still straight. But the layer folded the line in the middle, like a strip of paper. And after the fold, one straight cut was enough. That's what layers do. They bend the space.~
j1 T Now back to the circles, with real training. One ReLU neuron. One bend.
j2 R Sixty six percent! I beat the coin!
j3 T Two neurons.
j4 R Seventy two! It looks like a slice of pizza.
j5 T Three neurons.
j6 R It's a box! It closed the shape! Ninety nine percent!
j7 N One line can't go around anything. But three neurons, working together, can fold a fence around the orange dots. That's only thirteen weights. And before, three hundred and thirty seven weights without a bend couldn't do it.
j8 T And with two layers of sixteen neurons, the corners become round.
j9 R That's the same size as the one that got forty eight percent!
j10 T The same neurons. The same number of weights. The only difference is the bend.~
l1 N Here's that network again, as a landscape. Where you stand is the place of the dot. And the height is how sure the network is, that it's orange.
l2 R I'm standing on a hill that I learned!
l3 N It pushed the middle up, and kept the outside down. Now one flat cut through the hill separates the two colours. And that hill is built from nothing but small bends.~
= Build It: Circles in the Notebook
nc1 T Now we build the one that worked, back in our notebook.
>nb deep
nc2 T It starts like before. Then come two Dense layers, with sixteen units each. And this time, activation is relu. That's the bend. The last layer has one neuron with sigmoid, as before.
@then come|units=16|units = 16|16 neurons in a layer
@and this time|activation='relu'|activation = 'relu'|the bend!
@the last layer|units=1, activation='sigmoid'|the last layer|one answer, from 0 to 1
nc3 N And summary is a method that prints a table of the whole network. Run it.
@and summary|model.summary|METHOD summary( )|a table of the network
!run it
nc4 T Look at the column called Param. Those are the weights. The first number is forty eight. Can you check that?
@look at|out:48|Param = 48|weights in layer 1
nc5 R Every neuron looks at two clues. So two weights, plus one start number. That's three. And there are sixteen neurons. Three times sixteen. Forty eight!
nc6 T Next row. Now sixteen answers come in, plus one start number. Seventeen. Times sixteen neurons is two hundred and seventy two. And the last neuron has sixteen, plus one. Together, that's three hundred and thirty seven.
@next row|out:272|272|17 x 16 neurons
@together|out:337|337|48 + 272 + 17
nc7 R And what does None mean, in the other column?
nc8 T None means, any number. Send it one dot, or send it a thousand. The network doesn't mind.~
@none means|out:None|None|any number of examples
>nb dfit
nc9 N Compile, fit and evaluate are exactly the same as before. So copy that cell, and run it.
!run it
nc10 R Zero point nine nine! Ninety nine percent!
@zero point|out:0.9888888597488403|0.9889|99% right
nc11 T And now play with it. Take the word activation out of the two middle layers, and run it all again. You'll fall back to about forty eight percent. One small word makes all the difference.~
>nb ask
nc12 T And this is how we use it. predict is the method for new examples. It wants a whole table of them, so we make one, with np.array. One dot is right in the middle. The other one is far outside.
@predict is|model.predict|METHOD predict( )|answers for new examples
@with np.array|np.array|FUNCTION np.array( )|makes a table of numbers
nc13 N Run it. The first answer is nearly one. So it's sure that this dot is orange. The second one ends with e minus twenty three. That's a short way to write a tiny number. It's almost exactly zero. So this dot is blue.
!run it
@the first answer|out:9.9999785e-01|9.99e-01|0.999...: sure it's orange
@the second one|out:3.9855645e-23|3.98e-23|almost 0: sure it's blue
nc14 R Summary, compile, fit, evaluate, predict. Is that everything?
nc15 T Those five methods are the whole kit. In the dog project, we use the same five again.
>board
j15 T And here's why we did all this. Huskies and pugs are also dots. Only not on a flat board, but in a space with seventy six thousand directions. And there, the breeds are all tangled up. So the layers keep bending that space, until simple cuts can separate them.~
= Eyes Made of Numbers
m1 T Back to the dogs. We know that layers bend. But a photo needs one more trick. Remember the nose that moved one step?
m2 R It broke everything.
m3 T So we don't give every pixel its own weight. We take a small window, only three numbers wide, and slide it over the photo. The same window, everywhere.
m4 T Here's a row of pixels. Three dark ones, and then three bright ones. Zeros and nines. And here's my window. Minus one, zero, and plus one.
m5 T Put it at the start. Multiply each pair, and add them up.
m6 R Everything is dark. Zero, zero, zero. I get zero.
m7 T Slide it one step.
m8 R Minus one times zero is zero. Zero times zero is zero. One times nine is nine. Nine!
m9 T One more step.
m10 R Zero, zero, and nine. It's nine again!
m11 T And at the end, where everything is bright?
m12 R Minus nine, plus zero, plus nine. That's zero!
m13 T So you get zero in the dark part, and zero in the bright part. But you get nine exactly where dark meets bright. What did you build?
m14 R It finds edges! My window is an edge detector!~
m15 N This is called a convolution. It's a big word for, slide a small window, multiply, and add. Most windows are three by three. And here's a cartoon dog, after windows like ours went over the whole picture. Only the outlines light up.
m16 T And if the dog moves to the right, its edges move with it. The window still finds them, because the same window looks everywhere.
m17 R So the nose problem is solved!~
m18 T Then we make the picture smaller. We take four neighbours, and keep only the biggest. One, nine, three and two. What do you keep?
m19 R Nine. I always listen to the loudest.
m20 N That's called pooling. The picture becomes half as wide, and half as high. But the strongest signals survive. So the next window sees a bigger part of the dog.
m21 N And then we repeat. Windows, pooling, windows, pooling. The first windows find edges. The next ones find corners, and fur. And later ones can find an eye, a snout, or an ear. Nobody writes those windows by hand. The network learns them, the same way it learned to feed the dog. Guess, measure, nudge.
m22 T A network like this is called a convolutional neural network. C N N, for short.~
= Step 1: Get the Photos
n1 T Time for the real project. Make a new notebook, and call it dog breeds.
>nb pip
n2 N First cell. The exclamation mark means, this is not Python. It's a command for the computer. pip install fetches the libraries we need. You only do this once. And in Colab, most of them are already there.
@the exclamation|!|!|a command for the computer
@pip install|pip install|pip install|fetch libraries, once
!and in colab
>nb imp
n3 T Then we import our tools. os works with files and folders. random is for shuffling. shutil copies files. And numpy, or np for short, is for tables of numbers. The last three, you already know.
@os works|import os|os|files and folders
@random is|import random|random|shuffling
@shutil copies|import shutil|shutil|copies files
@and numpy|numpy as np|numpy (np)|tables of numbers
!the last three
>nb down
n4 N Now the photos. The address is in the description, too. curl downloads a file. Big L means, follow it if the page has moved. Big O means, keep the original name. It's seven hundred and fifty seven megabytes, so this takes a while.
@curl downloads|curl|curl|downloads a file
@big l|-L|-L|follow if the page moved
@big o|-O|-O|keep the original name
n5 N And tar unpacks it. The x is for extract, and the f means, from this file.
@and tar|tar|tar|unpacks the file
@the x|-xf|-xf|extract, from this file
!from this
>nb listd
n6 T Let's see what we got. os.listdir gives the names of everything in a folder. sorted puts them in order. len counts them. And colon five, in square brackets, means only the first five.
@os.listdir gives|os.listdir|FUNCTION os.listdir( )|names in a folder
@sorted puts|sorted|sorted( )|puts them in order
@len counts|len|len( )|counts them
@and colon|[:5]|[:5]|only the first five
n7 N Run it. One hundred and twenty folders. One for every breed. The long number in front is only a catalogue number.
!run it
n8 R So the name of the folder is the answer!
n9 T Exactly. Many photo projects are organised like that. One folder for each answer.
>nb breeds
n10 N Now we write a list of the ten breeds we want. Square brackets make a list. The names must be exactly the same as the folders. So pause the video here, and copy them carefully.~
@square brackets|[|[ ... ]|a list
!so pause
>nb count
n11 T How many photos do we have? A for loop does the same job for every item in a list. So here, it takes one breed after another. os.path.join builds the way to the folder, and it puts in the right slash on every computer.
@a for loop|for breed in BREEDS|for ... in ...|the same job for every item
@os.path.join builds|os.path.join|FUNCTION os.path.join( )|builds the way to a folder
n12 N We count the photos, and add them to the total. Run it. One thousand, four hundred and ninety six. Your download may have a few more, so your results will be a little different from ours. That's normal.
!run it
@one thousand|out:total 1496|total 1496|yours may be a bit higher
>nb look 5
n13 T And always look at your photos before you train. plt.figure opens an empty picture, and figsize is its width and height. enumerate walks through the list, and counts at the same time. So i is the number, and breed is the name.
@plt.figure opens|plt.figure|FUNCTION plt.figure( )|opens an empty picture
@figsize is|figsize=(9, 6)|figsize = (9, 6)|width, height
@enumerate walks|enumerate|enumerate( )|the item, and its number
+10|and figsize
n14 T load_img opens one photo. subplot makes a grid. Two rows, three columns, and then the place in the grid. imshow paints the photo. title writes the breed above it. And axis off hides the ruler around it.
@load_img opens|keras.utils.load_img|FUNCTION load_img( )|opens one photo
@subplot makes|plt.subplot(2, 3, i + 1)|subplot(2, 3, i + 1)|rows, columns, place
@imshow paints|plt.imshow|imshow( )|paints the photo
@title writes|plt.title|title( )|writes above the photo
@and axis|plt.axis('off')|axis('off')|hides the ruler
n15 N Run it. We drew ours as cartoons for this video. You'll see the real ones. Gardens, sofas, people, and some dogs in costumes.
!run it
n16 R I found one with a crown. I respect that.~
= Step 2: Three Piles
o1 R I have the photos. Can we train now?
o2 T Not yet. Imagine I give you the exam questions today, and the exam is tomorrow. What does your score tell me?
o3 R That I have a good memory?
o4 T And nothing else. So we cut the photos into three piles. The big one is for training. Seventy percent. The network learns from these.
o5 T The second one is the practice exam. It's called validation. Fifteen percent. We look at it while we work, to see how it's going.
o6 T And the third one is the real exam. The test pile. It stays in the safe. We only take it out to give a finished model its mark.
o7 R One thousand and forty three to learn from. Two hundred and twenty three to practise. And two hundred and thirty for the exam.~
>nb split 3
o8 T Now we write a function of our own. def means, define. We call it make_piles, and its parameter is one breed. First it gets the names of the photos, in order. Then random.shuffle mixes them, because photos that sit next to each other can look alike.
@def means|def make_piles|def make_piles|our own function
@its parameter|(breed)|PARAMETER breed|which breed to split
@then random.shuffle|random.shuffle|FUNCTION random.shuffle( )|mixes a list
+5|then random.shuffle
o9 T Then we find the two places to cut. len counts the photos. Seventy percent of that is the first cut. Eighty five percent is the second. And int makes it a whole number, because there's no such thing as half a photo.
@seventy percent|0.70 * len(photos)|a|the first cut, at 70%
@eighty five|0.85 * len(photos)|b|the second cut, at 85%
@and int|int|int( )|makes a whole number
o10 N Next, a dictionary. That's what the curly brackets make. It connects a name with something else. train gets the photos up to the first cut. val is short for validation, and gets the ones in the middle. And test gets the rest.
+8|next, a
@next, a|{|{ name: thing }|a dictionary
@train gets|photos[:a]|photos[:a]|up to the first cut
@val is|photos[a:b]|photos[a:b]|the middle
@and test|photos[b:]|photos[b:]|the rest
o11 T split cuts the folder name at the dash. The one means, cut only once. And we keep the second part, the breed. Python starts counting at zero, so the second part has the number one.
+9|split cuts
@split cuts|breed.split|METHOD split( )|cuts a text
@the one means|'-', 1|'-', 1|at the dash, only once
@python starts|[1]|[1]|the second part
o12 N And then, we go through the piles. items gives us both things, the name of the pile, and its photos. For every pile, we make a folder. os.makedirs creates it. exist_ok means, don't complain if it's already there. And shutil.copy puts each photo in its new place.
+14|and then
@items gives|piles.items|METHOD items( )|the name, and the thing
@os.makedirs creates|os.makedirs|FUNCTION os.makedirs( )|creates a folder
@exist_ok means|exist_ok=True|exist_ok = True|fine if it exists already
@and shutil.copy|shutil.copy|FUNCTION shutil.copy( )|copies one file
o13 T Run the cell. There's no output, because we only wrote the plan. Check your spaces, too. In Python, the spaces at the start of a line say what belongs together.~
!run the cell
>nb splitrun
o14 N Now we use it. random.seed fixes the shuffle. With the same number, you get the same piles every time. Then we call our function, once for every breed. Run it.
@random.seed fixes|random.seed(42)|random.seed(42)|the same shuffle every time
@then we call|make_piles(breed)|make_piles(breed)|our function, ten times
!run it
o15 R Test, train, val. Three piles, on my own disk!~

= Loading Photos With Keras
>nb load
nd1 T Keras has one function that loads a whole folder of photos. It has a long name. image_dataset_from_directory. Let's go through its questions, one by one.
@it has a long|image_dataset_from_directory|image_dataset_from_directory|loads a folder of photos
nd2 T First, the folder. Then image_size. Every photo is made one hundred and sixty by one hundred and sixty, because the network needs them all in the same size.
@first, the|'dogs/train'|'dogs/train'|which folder
@then image_size|image_size=SIZE|image_size|every photo: 160 x 160
nd3 T batch_size is how many photos it hands over at once. Thirty two. And the network makes one nudge after every batch.
@batch_size is|batch_size=32|batch_size = 32|photos at once, then 1 nudge
nd4 R Why not one photo at a time?
nd5 T One photo is a noisy teacher. Thirty two together are a better one. But if you took all of them at once, they might not fit in your memory.
nd6 T shuffle true means, mix the photos again in every round. So it can't learn the order by heart. And seed fixes the random numbers, like before.
@shuffle true|shuffle=True|shuffle = True|a new order every round
@and seed|seed=42|seed = 42|the same mixing every time
nd7 N Run it. One thousand and forty three files, in ten classes. It made the classes from the folder names, all by itself.
!run it
>nb load2
nd8 N We do the same for the practice exam, and for the real exam. Only here, shuffle is false. An exam doesn't need mixing. And later, we want to know which photo was which.
@only here|shuffle=False|shuffle = False|keep the order
!and later
>nb names
nd9 T class_names has no brackets. So it's not a method. It's a piece of information that the dataset carries around. That's called an attribute.
@class_names has|train.class_names|ATTRIBUTE class_names|information, no brackets
nd10 N Run it. The order is important. Chihuahua is number zero, and pug is number nine. Because the network never says a word. It only says a number.
!run it
@chihuahua is|out:'Chihuahua'|Chihuahua|is number 0
@and pug|out:'pug'|pug|is number 9
>nb batch
nd11 T Now let's take out one batch, and look inside. iter opens the box, and next takes out the first batch. We get the photos, and their labels. The labels are the right answers.
@iter opens|iter(val)|iter( )|opens the box
@and next|next|next( )|takes out one batch
@the labels|labels|labels|the right answers
nd12 R Run it! Thirty two photos. One hundred and sixty high. One hundred and sixty wide. Three colours. I can read a shape!
!run it
@thirty two|out:(32, 160, 160, 3)|(32, 160, 160, 3)|photos, height, width, colours
nd13 T The labels are all zero, because the first ones are all Chihuahuas. And in the last line, min finds the smallest number, and max finds the biggest. Zero, and two hundred and fifty five. Remember that. We have to deal with it.~
@min finds|photos.numpy().min()|min( ), max( )|the smallest, the biggest
@zero, and|out:0.0 255.0|0.0 to 255.0|smallest, biggest number

= Step 3: Our First Network
p1 T Now we build a C N N from zero. And you already know all the pieces.
p2 N The photo comes in. One hundred and sixty by one hundred and sixty pixels, in three colours. First we divide by two hundred and fifty five, so that every number is between zero and one. Small numbers are easier to learn from.
p3 N Then sixteen windows slide over the photo, and pooling makes it half the size. Then thirty two windows, and half the size again. Then sixty four windows, and half again.
p4 R So the picture gets smaller, but there are more and more windows.
p5 T Most networks like this do the same. Less and less about where it is. More and more about what it is.
p6 N At the end, there are eighteen by eighteen squares, with sixty four answers each. We put them all in one long row. Then come sixty four neurons with ReLU. And then the last layer. Ten neurons, one for every breed.~
p7 T The last layer is special. Each neuron gives a score to its own breed. And then something called softmax turns the ten scores into percentages. They always add up to one hundred.
p8 R Always? What if I show it something that isn't a dog?
p9 T Then they still add up to one hundred. Remember that one, too.~
>nb small 3
p10 T Now we write it in the notebook. Sequential, and a list of layers. Input gets the shape of one photo. And Rescaling multiplies every number by scale. One divided by two hundred and fifty five. So the brightest pixel becomes one.
@input gets|shape=(160, 160, 3)|shape|height, width, colours
@and rescaling|layers.Rescaling|CLASS Rescaling|multiplies every number
@by scale|scale=1/255|scale = 1/255|255 becomes 1
p11 T Conv2D is the class for our sliding windows. filters is how many different windows we want. Sixteen. kernel_size is how big a window is. Three means, three by three. And relu is the bend.
+4|conv2d is
@conv2d is|layers.Conv2D|CLASS Conv2D|the sliding windows
@filters is|filters=16|filters = 16|how many windows
@kernel_size is|kernel_size=3|kernel_size = 3|each one is 3 x 3
@and relu|activation='relu'|activation = 'relu'|the bend
p12 N MaxPooling2D listens to the loudest. pool_size two means, out of every two by two squares, it keeps only the biggest number.
+5|maxpooling2d listens
@maxpooling2d listens|layers.MaxPooling2D|CLASS MaxPooling2D|keeps the loudest
@pool_size two|pool_size=2|pool_size = 2|1 out of every 2 x 2
p13 R And then the same again, with thirty two windows. And again, with sixty four!
+7|thirty two
+9|sixty four
@thirty two|filters=32|filters = 32|more windows
@sixty four|filters=64|filters = 64|even more
p14 T Flatten puts everything in one long row. It has no questions at all. Then a Dense layer, with sixty four units. And the last Dense has one unit for every breed. We write len of names, so it counts them by itself. And softmax makes the percentages.
+10|flatten puts
+11|then a dense
+12|and the last
@flatten puts|layers.Flatten|CLASS Flatten|one long row
@we write|units=len(names)|units = len(names)|one neuron per breed
@and softmax|activation='softmax'|'softmax'|10 scores into percentages
p15 N That's the longest cell of the day. So pause here, and check your brackets and your commas. Then run it.~
!then run
>nb smallsum
p16 T Now, how many weights do you think there are?
p17 R Ten thousand?
p18 N Run it, and look at the bottom. One million, three hundred and fifty one thousand, four hundred and two.
!run it
@one million|out:Total params: 1,351,402|Total params|all the weights
p19 T Let's check one row. The first Conv2D has four hundred and forty eight. One window is three by three, and it looks at three colours. That's twenty seven weights, plus one start number. Twenty eight. And we have sixteen windows.
@the first conv2d|out:448|448|(3 x 3 x 3 + 1) x 16
p20 R Twenty eight times sixteen. Four hundred and forty eight! It's right!
p21 T Now look at the biggest number. The Dense layer has more than one point three million. Nearly all of the weights sit in that one layer. Remember that for later.
@the dense layer|out:1,327,168|1,327,168|nearly all the weights
p22 R And right now, they're all random. I have a million random opinions.~
>nb smallcomp
p23 T Then we compile. The optimizer is adam. If you write him as a word, you get his normal settings. The loss has a long name. sparse_categorical_crossentropy. Categorical means, there are several breeds. And sparse means, our answers are simple numbers, like zero or nine.
@the optimizer|optimizer='adam'|optimizer = 'adam'|Adam, normal settings
@categorical means|categorical|categorical|several answers, not 2
@and sparse|sparse|sparse|answers are plain numbers
!and sparse

= Training Day
q2 T Before we train, what does the loss mean here? The network says how sure it is of the right breed. If it says ninety percent, the loss is tiny. Zero point one. If it says ten percent, the loss is two point three. And if it says one percent, it's four point six.
q3 R So being wrong is bad. But being wrong and proud is terrible.
q4 T Ten percent is what you say when you have no idea, because there are ten breeds. So at the beginning, we expect about two point three.
>nb smallfit
q1 T Now we train. fit gets the training pile. validation_data is the practice exam. After every round, the network is tested on it, but it never learns from it. Twelve epochs. And verbose two means, print one line for each epoch.
@fit gets|small.fit(train|METHOD fit( )|learn from the training pile
@validation_data is|validation_data=val|validation_data|practice exam, every round
@twelve|epochs=12|epochs = 12|12 trips through the pile
@and verbose|verbose=2|verbose = 2|one line per epoch
@now we|history|history|remembers every epoch
q5 N Run it. One epoch is thirty three batches, so thirty three nudges. In epoch one, the loss is two point three, and ten percent are right. It's only guessing. Now watch.~
!run it|0
!in epoch one|2
@one epoch|out:33/33|33/33|33 batches = 33 nudges
q6 R Twenty two percent. Thirty two. Forty! Fifty one!
!twenty two|4
!thirty two|6
!forty|8
!fifty one|10
q7 R Sixty five! Seventy eight! Eighty seven! I'm unstoppable!
!sixty five|12
!seventy eight|14
!eighty seven|16
q8 N Epoch twelve. Ninety nine percent of the training photos are right.
!epoch twelve|24
@ninety nine|out:accuracy: 0.9923|accuracy: 0.9923|99% of the TRAINING photos
q9 R Frame it! Put it on the wall! Call my motherboard!~
q10 T Wait. Before we call anybody, read the other number in that line. val_accuracy. That's the practice exam. Those are photos it didn't learn from.
@val_accuracy|out:val_accuracy: 0.3049|val_accuracy: 0.3049|only 30% on new photos
q11 R Thirty percent? Where's the rest of it?
>nb smallplot
q12 T Let's draw it. The fit method gave us a history, and it remembers every epoch. plt.plot draws a line. label gives the line a name. xlabel and ylabel write along the sides. And legend shows the names of the lines in a little box.
@the fit method|history.history['accuracy']|history.history|a dictionary of scores
@plt.plot draws|plt.plot|FUNCTION plt.plot( )|draws a line
@label gives|label='training photos'|label|the name of the line
@xlabel and|plt.xlabel|xlabel( ), ylabel( )|words along the sides
@and legend|plt.legend|legend( )|shows the names
nq1 N Run it. One line climbs all the way to the top. The other one stays down, on the floor.
!run it
>nb smalltest
q13 N And now the real exam, with evaluate. Run it. Thirty percent. That's hardly better than the random forest, which knows nothing about edges.
!run it
@thirty percent|out:0.30434781312942505|0.3043|30% on the real exam
q14 R But I had ninety nine!~
>board
q15 T You memorised. There are one thousand and forty three photos, and more than a million weights. That's enough room to remember every single sofa. This is called overfitting.
q16 N Look at the loss on the practice exam, too. First it goes down to two point zero. And then it climbs, up to five point three. Remember, two point three is somebody who has no idea. So this network is worse than that. It's wrong, and very sure about it.
q17 R Wrong and proud.
q18 T So is deep learning bad? No. It's hungry. To learn good eyes from zero, you need a lot of photos, and about one hundred for each breed isn't enough. So we have two choices. Find a million photos. Or find somebody who has already seen them.~
= Step 4: Borrowed Eyes
r1 T If you can play the guitar, how long does it take to learn the ukulele?
r2 R Not long. I already know what strings do.
r3 T That's our plan. There's a network called MobileNet. It was trained on more than a million photos, of one thousand kinds of things. Cars, cups, birds, and a lot of animals.
s1 N Meet the veteran. He has already learned edges, fur, eyes, wheels and leaves. All those lessons are stored in his weights. And anyone can download them.
s2 R Respected sir. May I borrow your eyes?
s3 N We take off his last layer, the one that names the thousand things. We keep the eyes. And on top, we put a new last layer, for our ten breeds.~
r4 T And then we freeze the eyes. That means nobody is allowed to nudge them. Only our new layer learns.
r5 N The whole network has more than two million weights. But only twelve thousand, eight hundred and ten of them are learning.
r6 R So it's much harder to memorise the sofas!
r7 T Right. And this is called transfer learning. A skill moves from one job to another.~
>nb eyes
r11 T In the notebook, we get the eyes with one function. keras.applications is a shelf full of famous networks, already trained. We take MobileNetV2.
@keras.applications is|keras.applications|keras.applications|a shelf of trained networks
@we take|MobileNetV2|MobileNetV2( )|small, fast, good eyes
nr1 T input_shape is the size of our photos. include_top is false, so please leave out the last layer, the one that names a thousand things. And weights, imagenet, means, send me everything it learned.
@input_shape is|input_shape=(160, 160, 3)|input_shape|the size of our photos
@include_top is|include_top=False|include_top = False|without the last layer
@and weights|weights='imagenet'|weights = 'imagenet'|send what it has learned
nr2 N trainable is an attribute, and we set it to false. That's the freezing. Run it, and the weights are downloaded for you.
@trainable is|eyes.trainable = False|ATTRIBUTE trainable|False = frozen
!run it
>board
r8 T And there's one more trick against memorising. Every time the network sees a photo, we change it a little. We flip it, like in a mirror. We turn it a bit. Or we zoom in. A flipped pug is still a pug.
r9 R But to me, it's a photo I've never seen before.
r10 N That's called data augmentation. It only happens during training. In the exam, the photos stay as they are.~
>nb aug
nr3 T So we make a little Sequential, just for that. RandomFlip has a mode. horizontal means, swap left and right. We don't flip them upside down. Dogs don't often stand on their heads.
@randomflip has|layers.RandomFlip|CLASS RandomFlip|a mirror, at random
@horizontal means|mode='horizontal'|mode = 'horizontal'|swap left and right
nr4 N RandomRotation turns the photo. A factor of zero point one means, up to a tenth of a full circle, in both directions. And RandomZoom goes closer, or further away. Its height_factor says by how much. Up to ten percent.
@randomrotation turns|layers.RandomRotation|CLASS RandomRotation|turns the photo
@a factor|factor=0.1|factor = 0.1|up to 1/10 of a circle
@and randomzoom|layers.RandomZoom|CLASS RandomZoom|closer or further away
@its height_factor|height_factor=0.1|height_factor = 0.1|by up to 10%
!up to ten
>nb model
r12 T Now we stack it all. First our augment. Then Rescaling, but this time with two questions. MobileNet wants its numbers between minus one and one. So we divide by one hundred and twenty seven point five. And then offset takes one away.
@first our|    augment|augment|flip, turn, zoom
@so we divide|scale=1/127.5|scale = 1/127.5|0..255 becomes 0..2
@and then offset|offset=-1|offset = -1|0..2 becomes -1..1
nr5 R Let me check. Zero, take away one, is minus one. And two hundred and fifty five, divided by one hundred and twenty seven point five, is two. Take away one. One! It fits!
nr6 T Then come the eyes. They look at twenty five places in the photo, and give one thousand two hundred and eighty answers for each. GlobalAveragePooling2D takes the average of all those places. So one single row is left.
@then come|    eyes|eyes|1,280 answers per place
@globalaveragepooling2d takes|layers.GlobalAveragePooling2D|GlobalAveragePooling2D|the average of all places
nr7 T Dropout switches off some of those answers while we train. rate zero point two means, two out of ten, picked at random. So the network can't lean on only a few of them. And at the end, our ten breeds.
@dropout switches|layers.Dropout|CLASS Dropout|switches some answers off
@rate zero|rate=0.2|rate = 0.2|2 out of 10, at random
@and at the end|units=len(names)|units = len(names)|one neuron per breed
nr8 N Run it, and look at the bottom of the table. Trainable, twelve thousand, eight hundred and ten. That's our new layer. Non-trainable, more than two million. Those are the frozen eyes.~
!run it
@trainable, twelve|out:Trainable params: 12,810|Trainable params|only our new layer
@non-trainable|out:Non-trainable params: 2,257,984|Non-trainable params|the frozen eyes
>nb modelfit
r13 T Compile and fit, exactly like before. The same photos. The same three piles. Eight epochs.
r14 N Run it. After one epoch, the practice exam says eighty six percent.
!run it|0
!after one|2
@eighty six|out:val_accuracy: 0.8565|val_accuracy: 0.8565|86% after ONE epoch
r15 R After one?!
r16 N Then ninety. And it stays close to that, until the end.
!then ninety|4
!and it stays|16
>nb modeltest
r17 N And now the real exam. Our own network got thirty percent. With borrowed eyes, it's... ninety.
!it's...
@ninety|out:0.8999999761581421|0.9|90% on the real exam
>board
r18 R Ninety one! I'm standing on the shoulders of a very small giant!
r19 T Two hundred and seven right, out of two hundred and thirty. It took us about a minute and a half, without a graphics card.~
r20 T But one honest note. The Stanford photos come from ImageNet. That's the same big collection that MobileNet learned from. So it has probably seen many of these dogs before, and our exam is a bit too easy. We'll fix that soon, with photos from outside.~
= Step 5: The Husky Problem
t1 T Ninety percent. Are we finished?
t2 R Yes. Let's eat.
>nb probs
nt1 T One number can hide a lot. So let's get every single answer. predict gives ten percentages for every photo. argmax finds the place of the biggest one. And axis one means, look along the row. One photo at a time.
@predict gives|model.predict|METHOD predict( )|10 percentages per photo
@argmax finds|argmax|METHOD argmax( )|the place of the biggest
@and axis|axis=1|axis = 1|along the row: per photo
nt2 T truth collects the right answers from all the batches. And np.concatenate glues them together, into one long list.
@truth collects|y for x, y in test|y for x, y in test|the answers of every batch
@and np.concatenate|np.concatenate|FUNCTION np.concatenate( )|glues lists together
nt3 N Run it. Two hundred and thirty photos, with ten percentages each. Then the first eight guesses. And below them, the first eight right answers.
!run it
@two hundred|out:(230, 10)|(230, 10)|photos, percentages
@then the first|out:[0 0 0 0 0 0 2 0]|guess|the first 8 guesses
@and below|out:[0 0 0 0 0 0 0 0]|truth|the first 8 answers
nt4 R Look at number seven! I said two, but it was zero. I called a Chihuahua a Labrador!
>nb conf
nt5 T And now, a table of all the mistakes. ConfusionMatrixDisplay is a class from scikit-learn. Its method, from_predictions, gets the truth, and the guesses. display_labels writes the names. xticks_rotation turns them, so that they fit. And colorbar false leaves out the colour scale at the side.
@confusionmatrixdisplay is|ConfusionMatrixDisplay|ConfusionMatrixDisplay|a table of the mistakes
@its method|from_predictions|METHOD from_predictions( )|needs truth and guesses
@display_labels writes|display_labels=names|display_labels|names instead of numbers
@xticks_rotation turns|xticks_rotation='vertical'|xticks_rotation|turns the names
@and colorbar|colorbar=False|colorbar = False|no colour scale
nt6 N Run it. And there's your table.
!run it
>board
t3 T Let me draw it bigger. There's a row for every real breed, and a column for every guess. The diagonal means it was right.
t4 N German shepherds, nineteen out of nineteen. Labradors, twenty five out of twenty five. Rottweilers and Samoyeds, all of them right.
t5 R I'm brilliant. And what's that red square?
t6 T Those are the huskies. Twenty seven huskies took the exam. Twelve of them were called husky. And fourteen were called malamute.
t7 R I told you! It's the same dog!~
u1 T Here they are. The malamute is bigger and heavier, and its eyes are brown. The husky is lighter, and it often has blue eyes.
u2 R From over here, it's the same wolf twice.
u3 N They both come from the snow. They both have a mask on the face, pointy ears, and a bushy tail. And from a photo, it's hard to tell how heavy a dog is. Even people mix them up.~
t8 N So fourteen of our twenty three mistakes are this one mistake. The model isn't a little bad at everything. It's very good at nine breeds. But with huskies, it's wrong more often than it's right.
t9 T This table is called a confusion matrix. Always make one. It tells you what to work on.~
t10 T So what can we do? The borrowed eyes were trained on everything. Cups, cars, and dogs. We can wake up the last few layers, and let them look a bit closer at our dogs.
>nb wake
t11 T This is called fine-tuning. First we wake up all the eyes, and then we put most of them back to sleep. The last blocks of MobileNet have names that start with block fourteen, fifteen, sixteen, and Conv one. startswith checks how a name begins.
@first we|eyes.trainable = True|trainable = True|awake
@the last blocks|'block_14'|last|the names of the last part
@startswith checks|startswith|METHOD startswith( )|how does the name begin?
nt7 T isinstance asks, was this thing made from that class? We leave the BatchNormalization layers asleep. Their job is to keep the numbers steady, and waking them up with so few photos can do harm.
@isinstance asks|isinstance|FUNCTION isinstance( )|is it made from this class?
@we leave|layers.BatchNormalization|CLASS BatchNormalization|keeps the numbers steady
nt8 N So a layer may learn, if it's one of the last ones, and if it's not a normalization layer. Run it.
@so a layer|is_last and not is_norm|is_last and not is_norm|last part, but not those
!run it
>nb tune
nt9 T After a change like this, always compile again. If you don't, the change is ignored. And look at the learning_rate. It's one hundredth of Adam's normal size. Big nudges would destroy what the eyes already know.
@after a change|model.compile|compile( ) again|or the change is ignored
@and look at|learning_rate=0.00001|learning_rate = 0.00001|tiny, careful nudges
nt10 N Run it. Eight more epochs. The training photos get better.
!run it|0
!eight more|16
>nb tunetest
t12 N And the exam? Ninety percent. Before, it was also ninety percent.
!ninety percent
t13 R So we did all that for nothing?
>board
t14 T This time, yes. And I want you to see that. When we tried this in an earlier run, it went from ninety one to ninety three. The same trick, but another random start. A few photos, up or down, can simply be luck. So fine-tuning is worth a try. But it's not magic. What would really help is more photos, of huskies and malamutes.
t15 R More data. It's always more data.~
= Step 6: The Real World
v1 T Now the test that I trust the most. One hundred and fifty two photos that were not in the Stanford collection. People took them of their own dogs, and shared them online.
v2 R Bring them in. I got ninety!
v3 N Seventy four percent.
v4 R What happened?
v5 T Reality. Strange angles. Bad light. Half a dog. And only five of the seventeen huskies were right. These are not pictures that somebody picked for a collection.
v6 N So remember this. The score on your own test pile is a promise. The score in the real world is the truth. Always collect some photos of your own, and try those too.~
v7 T And now, finally. The flower.
v8 R I've been waiting for this.
v9 T Softmax gives us ten percentages, and they must add up to one hundred. But there's no box for, this is not a dog. So even for a flower, the network has to share one hundred percent between ten breeds. And the Chihuahua got sixty six.
v10 R It's like an exam where every question is, which dog is this? And somebody put a flower in it.
v11 T Exactly. And a photo of a temple was a Chihuahua too, with fifty nine percent.
v12 R When in doubt, Chihuahua.~
v13 N Here's a simple repair. If the highest percentage is below eighty, the model says, I'm not sure. The flower is out. The temple is out.
v14 N In the real world photos, it now answers only one hundred and eight of them. And eighty seven percent of those answers are right. For the others, it asks for another photo.
v15 R So I answer less often, and I'm wrong less often. I feel wise.
v16 T A better repair is an eleventh folder, called not a dog. Put in flowers, temples, cats and sofas. Because a high percentage doesn't mean that it knows. It only knows the world you showed it.~
>nb pred 5
v17 T Now we write a function for your own photos. Its parameter is path. That's where the photo is. load_img opens it, and target_size gives it the right size. Then img_to_array turns it into numbers.
@its parameter|(path)|PARAMETER path|where the photo is
@target_size gives|target_size=SIZE|target_size|the size it should get
@then img_to_array|img_to_array|FUNCTION img_to_array( )|a photo into numbers
nv1 T Now a small trap. The network always wants a batch, even when it's only one photo. So np.expand_dims puts our photo in a box of its own. axis zero means, the new box goes around the outside.
@so np.expand_dims|np.expand_dims|FUNCTION np.expand_dims( )|a batch with 1 photo
@axis zero|axis=0|axis = 0|around the outside
nv2 N The answer has one row, and we take row zero. Then argsort sorts the places, from the smallest to the biggest. Minus one turns that around. And colon three takes the best three. round keeps one digit after the point.
+7|then argsort
@and we take|[0]|[0]|the first and only row
@then argsort|argsort|METHOD argsort( )|places, small to big
@minus one|[::-1]|[::-1]|turned around
@and colon|[:3]|[:3]|the best three
@round keeps|round|round( )|one digit after the point
nv3 N And if even the best one is below eighty percent, it says, I am not sure. Run the cell.
+9|and if even
@and if even|p.max() < 0.8|p.max() < 0.8|the best is below 80%
!run the cell
>nb predrun
v18 N Let's give it a beagle from the exam. Run it. Ninety nine percent beagle. Correct.
!run it
nv4 T And now your own photo. Put it next to the notebook, and write its name in the brackets, in quotes.~

= When Your Code Fights Back
>board
y1 T When you try this yourself, something will go wrong. It always does. So here are five classic mistakes.
y2 R I've made all of them. Some of them today.
ny1 T Number one belongs to notebooks. A red message. NameError. Name, train, is not defined. It means that the notebook has never heard of train. So you skipped a cell, or you restarted. Run all the cells from the top.~
y3 T Number two. There's no error, but the score is bad. First, check the numbers that go in. MobileNet wants them between minus one and one. So we removed our Rescaling line, just to see what happens.
y4 N No red text. No warning. The program ran to the end. And the exam went from ninety percent, down to thirty one.
y5 R One missing line! And nobody told me!
y6 T That's the dangerous kind. So when a score looks too low, take one photo, and print its smallest and its biggest number. Are they what the network expects?~
y7 T Number three. Nudges that are too big. Remember the tiny ones, in fine-tuning? We tried it again, with normal nudges, and with all the layers awake.
y8 N From ninety percent, down to forty. Three epochs were enough to ruin those good eyes.
y9 R You gave the veteran a headache.~
y10 T Number four. Out of memory. Your computer stops in the middle, because the photos don't fit. Make the batch smaller. Sixteen, instead of thirty two. Or make the photos smaller.
y11 T And number five is the strange one. The score is too good. Ninety nine percent, on the first day.
y12 R And that's bad?
y13 T It's suspicious. Maybe some training photos have slipped into the exam. The same photo twice, or two photos taken one second apart. So check your piles, before you celebrate.~
= Step 7: Make It an App
z1 R My friends don't have Python. How do I show them my brain?
z2 T We give it a small web page. There's a free library called Gradio, and it does that in a few lines.
>nb save
z3 T First we save the model. save is a method, and it writes everything into one file. load_model brings it back. Tomorrow, or on another computer. And nobody has to train it again.
@save is|model.save|METHOD save( )|everything in one file
@load_model brings|keras.models.load_model|FUNCTION load_model( )|brings it back
!and nobody
>nb guess
z4 T Then one function. Gradio hands us the photo. resize gives it the right size. np.array makes numbers out of it, and expand_dims puts it in its box. You know these.
@resize gives|photo.resize|METHOD resize( )|160 x 160
@np.array makes|np.array(photo)|np.array(photo)|numbers
@and expand_dims|np.expand_dims|np.expand_dims( )|a batch with 1 photo
nz1 N If the best percentage is below eighty, we return, I am not sure. Otherwise, we return a dictionary, with every name, and its percentage.
@if the best|p.max() < 0.8|p.max() < 0.8|not sure enough
@otherwise|{names[i]|{ name: percentage }|all ten answers
!and its
>nb page
z5 T And now the page. Interface is a class. fn is the function to use. We write it without brackets, because we hand it over. We don't call it ourselves.
@interface is|gr.Interface|CLASS Interface|a small web page
@fn is|fn=guess|fn = guess|the function to use
nz2 N inputs is what people put in. An image. type, pil, means, give it to us as a picture that Python can resize. And outputs is what they get back. A label, with the best three answers. Then launch starts the page, and gives you an address for your browser.
@inputs is|inputs=gr.Image(type='pil')|inputs|a box for a photo
@type, pil|type='pil'|type = 'pil'|a picture Python can resize
@and outputs|outputs=gr.Label|outputs|a label with the answers
@with the best|num_top_classes=3|num_top_classes = 3|show the best three
@then launch|page.launch|METHOD launch( )|starts the page
!then launch
>board
z6 T Now drop in a beagle.
z7 R Ninety eight percent beagle! With buttons and everything!
z8 T And the flower?
z9 R I am not sure.
z10 T I'm so proud of you.~
= All 120 Breeds
w1 R Ten breeds is cute. Give me all of them.
w2 T All right. You only change one thing. The list of folders. The code stays the same, because the last layer counts the breeds by itself.
w3 N We tried it. One hundred and twenty breeds, and more than seventeen thousand photos. We kept the eyes frozen, and skipped the flipping and turning, to save time. Seventy nine percent right. With a blind guess, you'd get less than one.
w4 N And if it may name five breeds, the right one is among them ninety seven percent of the time.
w5 R Some of those terriers are only different by one eyebrow!
w6 T And now you know what to do next. Look at the mistakes.~
= The Whole Story
x1 N Let's put it all together. A neuron multiplies, adds, and stays silent below zero. That silence is a bend. Layers stack the bends, until tangled things can be separated.
x2 N For photos, small windows slide over the picture. They find edges, then ears, then dogs. From zero, our network memorised, and got thirty percent. With borrowed eyes, ninety. And in the real world, seventy four.
nx1 T And you know how to read Keras now. A layer is a class. Its parameters are questions. And five methods do all the work. Summary, compile, fit, evaluate, predict.
x3 T And the habits matter more than the code. Make three piles. Look at the mistakes. And test it in the real world.~
x4 T Now it's your turn. Choose three things that you can photograph. Three shoes, three fruits, or three leaves. Take fifty photos of each, put them in three folders, and change the list. Then tell us in the comments what you chose, and how many percent you got.
x5 R And tell us which animal we should do next. Anything but huskies.
x6 N If you want to see something again, the timeline under the video takes you straight to it. Thank you for watching.~
x7 R Am I conscious yet?
x8 T Robot. What's this?
x9 R I am not sure. But it's very calm.~~
"""
WHO = dict(N='NAR', T='TEACHER', R='MODEL'); _S = sorted(SAY.items(), key=lambda q: -len(q[0]))
def spoken(t):
    for a, b in _S: t = t.replace(a, b)
    return t
_low = sorted({a.lower(): b.lower() for a, b in SAY.items() if a != 'A I'}.items(), key=lambda q: -len(q[0]))
def cue(t):
    """cue words may be written as in the script; the voice says them differently"""
    for a, b in _low: t = t.replace(a, b)
    return t
def parse(extra=.42):
    """-> lines for Show, notebook events [(kind, line id, ...)]"""
    out, ev, n, pend = [], [], 0, []
    for raw in TEXT.strip().split('\n'):
        raw = raw.rstrip()
        if not raw: continue
        if raw[0] == '=': n += 1; out.append(('ch%d' % n, 'CARD', raw[2:], None, 0)); continue
        if raw.startswith('>'): pend.append(raw[1:].split()); continue
        if raw[0] == '@': c, code, name, what = raw[1:].split('|', 3); ev.append(('card', out[-1][0], cue(c.lower()), code, name, what)); continue
        if raw[0] == '+': k, c = raw[1:].split('|'); ev.append(('type', out[-1][0], cue(c.lower()), int(k))); continue
        if raw[0] == '!' : q = raw[1:].split('|'); ev.append(('run', out[-1][0], cue(q[0].lower()), int(q[1]) if len(q) > 1 else None)); continue
        i, w, t = raw.split(' ', 2); gap = extra                      # a little silence after every line, so it can sink in
        while t.endswith('~'): t = t[:-1]; gap += .6
        for p in pend: ev.append(('cell', i, p[1], int(p[2]) if len(p) > 2 else None) if p[0] == 'nb' else ('board', i))
        pend = []; out.append((i, WHO[w], t, spoken(t) if spoken(t) != t else None, gap))
    ids = [o[0] for o in out]; assert len({i.lower() for i in ids}) == len(ids), 'two lines have the same id'      # Windows: a1.mp3 and A1.mp3 are one file
    return out, ev
def lines(): return parse()[0]
