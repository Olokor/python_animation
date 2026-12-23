# Deep Learning Project for Beginners - Build a Dog Breed Predictor

**Robot:** I am sixty six percent sure that this is a Chihuahua.  
**Teacher:** That's a flower.  
**Robot:** A very calm Chihuahua.  
**Narrator:** This robot has just learned to recognise dog breeds from photos. On its exam, it got ninety percent right. And it still called a flower a Chihuahua. By the end of this video, you'll know how to build it. And you'll know exactly why it did that.  
**Teacher:** We start from zero. First, what deep learning is. Then we open a Jupyter notebook, and build the whole project together. You type every cell with us. And I'll explain every class, every method, and every parameter that we use.  
**Robot:** And we show the bad results, too. Especially the bad ones.  
**Narrator:** Every chapter is in the timeline under this video, so you can jump to any part. And the link to the dog photos is in the description, so you can code along.  

## What Is Deep Learning?

**Teacher:** Here's a dog. How do you know it's a dog?  
**Robot:** Four legs. And something hanging down at the side.  
**Teacher:** Like this table with a towel on it?  
**Robot:** Okay. It needs fur. Lots of fur!  
**Teacher:** Now it's a carpet. You see the problem. You know a dog when you see one. But you can't write down the rules.  
**Narrator:** For a long time, this was how computers worked. A person wrote the rules, and the machine followed them. That's fine for adding up a bill. But it fails for things we can't explain ourselves. A face. A voice. A dog.  
**Teacher:** Machine learning turns it around. We don't give rules. We give examples. A thousand photos, each one with the right answer written on it. And the machine finds the rules by itself.  
**Robot:** So I'm not following orders. I'm working things out!  
**Teacher:** Deep learning is one way of doing that. It uses many tiny workers, called neurons. Let's meet one.  
**Teacher:** This neuron has one job. It decides how much you want to go for a walk. It looks at two clues. Is the sun shining? And is it raining?  
**Teacher:** Every clue has an importance. Sun is good news, so it counts plus three. Rain is bad news, so it counts minus four. And you like walks anyway, so you always start with plus one.  
**Teacher:** It's a sunny day, with no rain. One means yes, and zero means no. Work it out.  
**Robot:** Sun is one, times three. Three. Rain is zero, times minus four. Zero. Plus my one at the start. That makes four!  
**Teacher:** Four is a strong yes. Now a rainy day, with no sun.  
**Robot:** Sun gives zero. Rain is one, times minus four. Minus four. Plus my one. Minus three.  
**Teacher:** And here's the important part. When the answer is below zero, this neuron stays silent. It says zero.  
**Robot:** So on a sunny day I shout four. And on a rainy day, I say nothing.  
**Narrator:** And that's a whole neuron. Multiply each clue by its importance. Add everything up. Stay silent if it's below zero. The importances have a name. They're called weights.  
**Teacher:** One neuron is not clever. But put several next to each other, all looking at the same clues, and you have a layer. Then a second layer looks at the answers of the first one. And a third layer looks at the second.  
**Robot:** Like a company. The workers report to a manager, and the manager reports to a bigger manager.  
**Teacher:** Good picture. With a photo, the first layer might notice small edges. The next one puts edges together, and notices an ear, or an eye. And the last one says, I think that's a pug.  
**Narrator:** The word deep means only this. There are many layers, one after another. So deep learning is learning with many layers.  

## How a Network Learns

**Robot:** Who chooses the weights? Is there a weight person?  
**Teacher:** Nobody chooses them. They start as random numbers, and then the network learns. Here's the smallest example there is. One neuron, with one weight. It guesses how many cups of food a dog needs.  
**Teacher:** This dog is size three, and it needs six cups a day. The guess is the weight, times the size. And our weight starts at one.  
**Robot:** One times three. I guess three cups. But the dog needs six. I'm three cups short!  
**Teacher:** So the weight is too small. Nudge it up. Try three.  
**Robot:** Three times three is nine. Now it's three cups too many. That is one happy dog.  
**Teacher:** Too far. Come back a little. Try two.  
**Robot:** Two times three. Six! The dog is fed, and nothing is left over!  
**Narrator:** Guess. Measure the miss. Nudge the weight. That's all learning is. In a real network it's the same thing, with a million weights. And every one of them gets a tiny nudge, at the same time.  
**Teacher:** The size of the miss has a name. The loss. A big loss means very wrong. A small loss means nearly right. And which way should each weight be nudged? The computer works that out for us.  
**Robot:** So I have to be wrong, over and over, until I'm not.  
**Teacher:** That's called school.  

## The Project: Name That Breed

**Teacher:** Now, our project. You give the computer a photo of a dog. And it tells you the breed.  
**Narrator:** We use a famous collection, called Stanford Dogs. It has twenty thousand, five hundred and eighty photos, of one hundred and twenty breeds. You can download it, and the link is in the description.  
**Narrator:** We begin with ten breeds, so that it trains in a few minutes on a normal laptop. Chihuahua. Pug. Beagle. Golden retriever. Labrador. German shepherd. Husky. Malamute. Rottweiler. And Samoyed.  
**Robot:** Wait. The husky and the malamute are the same dog.  
**Teacher:** They're not. But remember that you said that. It's going to come back.  
**Narrator:** Here's the plan. One, get the photos. Two, split them into three piles. Three, build a small network from zero, and see how it does. Four, borrow a network that already knows how to see. Five, look at the mistakes. And six, try it in the real world. If it survives that, we turn it into an app.  
**Teacher:** But first. What does the computer see, when it opens a photo?  
**Robot:** A dog?  
**Teacher:** Numbers. Let's zoom in. A photo is a grid of little squares, called pixels. And every pixel is a number, from zero for black, up to two hundred and fifty five for the brightest.  
**Teacher:** A colour photo has three of these grids. One for red, one for green, and one for blue. And we'll use photos that are one hundred and sixty pixels wide, and one hundred and sixty high.  
**Robot:** One sixty, times one sixty, times three. That's seventy six thousand, eight hundred numbers! For one dog!  
**Teacher:** So that's our real question. How do you get from seventy six thousand, eight hundred numbers, to one word?  

## Pause: Why Deep Learning?

**Teacher:** Let's pause the project here. There are many ways to teach a machine. So why pick deep learning? Always ask that question, because sometimes it's the wrong choice.  
**Robot:** Fine. We do it my way first. I'll write the rules by hand. Watch me.  
**Robot:** Rule number one. Pointy ears means husky. You there! Husky!  
**Teacher:** That's a cat.  
**Robot:** Rule number two. Pointy ears, and it's not a cat!  
**Teacher:** And how does the computer know that it's not a cat?  
**Robot:** I need a rule for cats.  
**Narrator:** That road never ends. The dog turns its head. It lies down. It stands in the shade. And every photo needs a new rule. So writing rules by hand is out.  
**Teacher:** Second idea. Machine learning, but the simple kind. We give all the pixel numbers straight to a classic model, and let it find the pattern.  
**Teacher:** Here's why that's hard. This is a row of six pixels. They're all bright, except for one dark one. That's the nose. And now the dog moves one step to the right.  
**Robot:** The nose is in another box! But it's still the same nose!  
**Teacher:** To you, it is. But a simple model has learned that box three is the important one. The dog moves, and the model is lost.  
**Narrator:** So we tested it. Same ten breeds, same photos. First, somebody lazy, who always says pug. Twelve percent right. Then, nearest neighbours. Seventeen. Logistic regression. Twenty five. And a random forest, with four hundred trees. Twenty eight percent.  
**Robot:** So the best one is still wrong about seven dogs out of ten.  
**Teacher:** And what was missing? Nobody told those models what to look for. Edges. Ears. A nose. For many years, people wrote clever programs by hand, just to find things like that in a photo.  
**Narrator:** That's what makes deep learning different. The layers learn what to look for. They find their own edges, and their own ears, straight from the examples. And what a network has learned to see, can be used again for another job. Remember that second part. It's going to save our project.  
**Teacher:** But let's be fair. When is deep learning the wrong choice? If your data is a table, with things like age and price, a forest is often just as good, and much faster. If you only have a few examples, a big network will just memorise them. And if you must explain every decision, a simple model is easier.  
**Robot:** So deep learning is for pictures, sound and language. Things where nobody can write the rules.  
**Teacher:** Exactly. And photos of dogs are a perfect job for it. So let's get our tools ready.  

## Open Your Notebook

**Teacher:** From here on, we write code together. And we do it in a Jupyter notebook. So open one now, and type along with us.  
**Narrator:** If you have Python on your computer, open a terminal, and type, pip install notebook. Then type, jupyter notebook. It opens in your browser. Or go to Google Colab, and make a new notebook there. Then there's nothing to install, and you can start for free.  

```python
print('Hello, robot!')
```

**Teacher:** A notebook is made of boxes, called cells. You write a little code in a cell, and you run only that cell. Here's our first one.  
**Teacher:** print is a function. A function does a job for you. And what you put between the brackets, is what it works with.  
**Teacher:** Now hold shift, and press enter. That runs the cell.  
**Robot:** It said hello to me!  
**Teacher:** Do you see the number in front of the cell? It tells you in which order the cells were run. And that's important. A notebook remembers everything you ran before. If you skip a cell, the next one may not work.  

```python
2 + 3
```

**Narrator:** One more thing. The last line of a cell shows its answer by itself, even without print. Two plus three. Shift, enter. Five.  
**Robot:** And if I break something?  
**Teacher:** Then look in the menu for, restart, and run all. It starts fresh, and runs every cell from the top. That repairs a lot of notebook problems.  

## Class, Object, Method, Parameter

**Teacher:** Four words will come up all the time today. Class. Object. Method. Parameter. Let's learn them now, with a dog.  

```python
class Dog:
    def __init__(self, name):
        self.name = name

    def bark(self, times):
        return self.name + ': ' + 'woof ' * times
```

**Teacher:** A class is a plan. This one is the plan for a dog. It says what every dog has, and what every dog can do.  
**Teacher:** The part called __init__ runs when a new dog is made. Our dog needs one thing. A name. And self.name means, this dog keeps its own name.  
**Teacher:** Then comes bark. A function that lives inside a class is called a method. So bark is a method of the dog. And times is its parameter. A parameter is a question that the method asks you. Here, the question is, how many times?  
**Narrator:** Run the cell. Nothing happens. We only wrote the plan. There's no dog yet.  

```python
rex = Dog('Rex')
rex.bark(times=3)
```

**Teacher:** Now we use the plan. Dog, and the name in brackets. That makes one real dog, and we call it rex. A thing that's made from a class is called an object.  
**Teacher:** And now we use the method. rex, dot, bark. And we answer its question. Times equals three.  
**Robot:** Run it! Woof, woof, woof!  
**Robot:** So a class is a plan. An object is a thing made from that plan. A method is what it can do. And a parameter is a question that I have to answer.  
**Teacher:** Perfect. And Keras works exactly like this. A layer is a class. You make one, you answer its questions, and you put it in your network.  

## The Circle Experiment

**Teacher:** Before the dogs, we warm up with something we can draw. Scikit-learn has a small dataset built in, called make_circles. First, our tools.  

```python
import matplotlib.pyplot as plt
import keras
from keras import layers
from sklearn.datasets import make_circles
```

**Narrator:** import means, bring me a toolbox. matplotlib draws charts, and we call it plt, to save typing. keras builds networks. And layers is the box with all the kinds of layers. The last line brings only one function, make_circles.  

```python
X, y = make_circles(n_samples=300, noise=0.1,
                    factor=0.45, random_state=3)
print(X.shape, y.shape)
print(X[0], y[0])
```

**Teacher:** make_circles is a function, and it asks us four questions. n_samples is how many dots we want. Three hundred. noise is how messy the circles are. Zero would be two perfect circles.  
**Teacher:** factor is the size of the inner circle, compared with the outer one. Ours is a bit less than half. And random_state is the starting number for the random dots. With the same number, you get the same dots as we do.  
**Teacher:** It gives us two things back. Big X holds the places of the dots. Small y holds the colours, as a zero or a one.  
**Narrator:** Run it. The shape is three hundred, two. So, three hundred dots, with two numbers each. How far to the right, and how far up. And y has three hundred answers. The first dot is at minus zero point nine four, and minus zero point three five. Its colour is zero.  

```python
plt.scatter(X[:, 0], X[:, 1], c=y, cmap='coolwarm')
plt.show()
```

**Narrator:** Now we draw them. plt.scatter puts down one dot for every row. The colon means, all rows. The zero means, the first column, so left and right. And the one is the second column, up and down.  
**Narrator:** c is the colour of each dot, so we give it y. And cmap is the set of colours to paint with. Then plt.show puts it on the screen.  
**Robot:** Two circles! One inside the other!  
**Teacher:** On my board, I'll use orange for the middle, and blue for the outside. And the job is simple. I show you a place on the board, and you tell me the colour.  
**Robot:** Easy. The middle is orange, and the outside is blue.  
**Teacher:** Easy for you. But a network without hidden layers can only do one thing. It draws one straight line. Orange on this side, blue on that side. Go on, try it.  
**Robot:** Like this? No. Like that? No! Wherever I put it, there are blue dots on both sides!  

```python
X_train, X_test = X[:210], X[210:]
y_train, y_test = y[:210], y[210:]
```

**Teacher:** Let's train that straight line, in the notebook. But first we hide some dots, for an honest test. The colon cuts a list in two. Up to two hundred and ten, is for learning. From two hundred and ten on, is for the test. That's ninety dots.  

```python
keras.utils.set_random_seed(1)

model = keras.Sequential([
    keras.Input(shape=(2,)),
    layers.Dense(units=1, activation='sigmoid')])
```

**Teacher:** Now the model. The first line fixes the random start, so your numbers come out close to ours. Then comes Sequential. That's a class. It takes a list of layers, and the data goes through them in order, one after another.  
**Narrator:** Input says what one example looks like. shape is two, because a dot has two numbers. Then one Dense layer. Dense means that every neuron looks at every clue. And units is how many neurons it has. Here, just one.  
**Teacher:** activation is what happens to the sum at the end. sigmoid squeezes any number in between zero and one. So we can read the answer as, how sure are you that it's orange?  

```python
model.compile(optimizer=keras.optimizers.Adam(learning_rate=0.02),
              loss='binary_crossentropy',
              metrics=['accuracy'])
```

**Teacher:** compile is a method of the model. It gets the model ready for learning, and it has three questions. The optimizer is the one who does the nudging. We take Adam. And learning_rate is the size of his nudges.  
**Narrator:** loss is how we measure the miss. binary_crossentropy is the one for questions with two answers, yes or no. And metrics is what we humans want to read. accuracy, so how many are right.  

```python
model.fit(X_train, y_train, epochs=300, batch_size=32, verbose=0)
model.evaluate(X_test, y_test, verbose=0)
```

**Teacher:** fit is the method that learns. It gets the dots, and their right colours. epochs is how many times it goes through all of them. batch_size is how many dots it looks at, before each nudge. And verbose zero means, be quiet while you work.  
**Teacher:** And evaluate is the exam. It gives two numbers back. First the loss, and then the accuracy.  
**Narrator:** Run it. Zero point four seven. So forty seven percent of the hidden dots are right. With two colours, you get about fifty by tossing a coin.  
**Robot:** I lost against a coin.  
**Teacher:** So let's add layers. Two layers, with sixteen neurons each. But I'll change one thing. These neurons never stay silent. They only multiply and add.  
**Narrator:** Now we have three hundred and thirty seven weights. Before, we had three. And the result is forty eight percent.  
**Robot:** All that work, for one percent?  
**Teacher:** Let's see why, with small numbers. The first layer multiplies by two. The second layer multiplies by three. I put in a one. What comes out?  
**Robot:** One times two is two. And two times three is six.  
**Teacher:** Now I put in a five.  
**Robot:** Ten. And then thirty. Hey. That's just times six!  
**Teacher:** There it is. Times two, and then times three, is the same as times six. Two straight layers make one straight layer. You can stack a hundred of them, and you still only have one straight line.  
**Teacher:** So we need something that isn't straight. And you've seen it already. It's the neuron that stays silent below zero.  
**Narrator:** That little rule is called ReLU. Below zero, the answer is zero. Above zero, the number comes out unchanged. On a chart it's flat, and then it goes up. It's a line, with one bend in it.  

## How a Layer Bends Space

**Teacher:** Let's use that bend, by hand. Here are three dots in a row. Blue at minus two. Orange at zero. And blue at plus two. Find one cut that puts orange on one side, and blue on the other.  
**Robot:** Here? There's a blue on the wrong side. Here? The same problem. It can't be done!  
**Teacher:** Not with one cut. So let's use two neurons. The first one just repeats the number. But it stays silent below zero.  
**Robot:** Minus two. Silent, so zero. Then zero stays zero. And plus two gives two.  
**Teacher:** The second neuron flips the sign first. Minus becomes plus, and plus becomes minus. Then it does the same thing.  
**Robot:** Minus two becomes two. Zero is still zero. And plus two becomes minus two. Silent. Zero.  
**Teacher:** Now add the two neurons together, for every dot.  
**Robot:** Blue gives two. Orange gives zero. And blue gives two.  
**Teacher:** So where's your cut now?  
**Robot:** At one! Everything above one is blue, and everything below is orange! It works!  
**Narrator:** Look at what happened. The cut is still straight. But the layer folded the line in the middle, like a strip of paper. And after the fold, one straight cut was enough. That's what layers do. They bend the space.  
**Teacher:** Now back to the circles, with real training. One ReLU neuron. One bend.  
**Robot:** Sixty six percent! I beat the coin!  
**Teacher:** Two neurons.  
**Robot:** Seventy two! It looks like a slice of pizza.  
**Teacher:** Three neurons.  
**Robot:** It's a box! It closed the shape! Ninety nine percent!  
**Narrator:** One line can't go around anything. But three neurons, working together, can fold a fence around the orange dots. That's only thirteen weights. And before, three hundred and thirty seven weights without a bend couldn't do it.  
**Teacher:** And with two layers of sixteen neurons, the corners become round.  
**Robot:** That's the same size as the one that got forty eight percent!  
**Teacher:** The same neurons. The same number of weights. The only difference is the bend.  
**Narrator:** Here's that network again, as a landscape. Where you stand is the place of the dot. And the height is how sure the network is, that it's orange.  
**Robot:** I'm standing on a hill that I learned!  
**Narrator:** It pushed the middle up, and kept the outside down. Now one flat cut through the hill separates the two colours. And that hill is built from nothing but small bends.  

## Build It: Circles in the Notebook

**Teacher:** Now we build the one that worked, back in our notebook.  

```python
keras.utils.set_random_seed(1)

model = keras.Sequential([
    keras.Input(shape=(2,)),
    layers.Dense(units=16, activation='relu'),
    layers.Dense(units=16, activation='relu'),
    layers.Dense(units=1, activation='sigmoid')])
model.summary()
```

**Teacher:** It starts like before. Then come two Dense layers, with sixteen units each. And this time, activation is relu. That's the bend. The last layer has one neuron with sigmoid, as before.  
**Narrator:** And summary is a method that prints a table of the whole network. Run it.  
**Teacher:** Look at the column called Param. Those are the weights. The first number is forty eight. Can you check that?  
**Robot:** Every neuron looks at two clues. So two weights, plus one start number. That's three. And there are sixteen neurons. Three times sixteen. Forty eight!  
**Teacher:** Next row. Now sixteen answers come in, plus one start number. Seventeen. Times sixteen neurons is two hundred and seventy two. And the last neuron has sixteen, plus one. Together, that's three hundred and thirty seven.  
**Robot:** And what does None mean, in the other column?  
**Teacher:** None means, any number. Send it one dot, or send it a thousand. The network doesn't mind.  

```python
model.compile(optimizer=keras.optimizers.Adam(learning_rate=0.02),
              loss='binary_crossentropy',
              metrics=['accuracy'])
model.fit(X_train, y_train, epochs=300, batch_size=32, verbose=0)
model.evaluate(X_test, y_test, verbose=0)
```

**Narrator:** Compile, fit and evaluate are exactly the same as before. So copy that cell, and run it.  
**Robot:** Zero point nine nine! Ninety nine percent!  
**Teacher:** And now play with it. Take the word activation out of the two middle layers, and run it all again. You'll fall back to about forty eight percent. One small word makes all the difference.  

```python
import numpy as np

new_dots = np.array([[0.0, 0.0], [1.0, 1.0]])
model.predict(new_dots, verbose=0)
```

**Teacher:** And this is how we use it. predict is the method for new examples. It wants a whole table of them, so we make one, with np.array. One dot is right in the middle. The other one is far outside.  
**Narrator:** Run it. The first answer is nearly one. So it's sure that this dot is orange. The second one ends with e minus twenty three. That's a short way to write a tiny number. It's almost exactly zero. So this dot is blue.  
**Robot:** Summary, compile, fit, evaluate, predict. Is that everything?  
**Teacher:** Those five methods are the whole kit. In the dog project, we use the same five again.  
**Teacher:** And here's why we did all this. Huskies and pugs are also dots. Only not on a flat board, but in a space with seventy six thousand directions. And there, the breeds are all tangled up. So the layers keep bending that space, until simple cuts can separate them.  

## Eyes Made of Numbers

**Teacher:** Back to the dogs. We know that layers bend. But a photo needs one more trick. Remember the nose that moved one step?  
**Robot:** It broke everything.  
**Teacher:** So we don't give every pixel its own weight. We take a small window, only three numbers wide, and slide it over the photo. The same window, everywhere.  
**Teacher:** Here's a row of pixels. Three dark ones, and then three bright ones. Zeros and nines. And here's my window. Minus one, zero, and plus one.  
**Teacher:** Put it at the start. Multiply each pair, and add them up.  
**Robot:** Everything is dark. Zero, zero, zero. I get zero.  
**Teacher:** Slide it one step.  
**Robot:** Minus one times zero is zero. Zero times zero is zero. One times nine is nine. Nine!  
**Teacher:** One more step.  
**Robot:** Zero, zero, and nine. It's nine again!  
**Teacher:** And at the end, where everything is bright?  
**Robot:** Minus nine, plus zero, plus nine. That's zero!  
**Teacher:** So you get zero in the dark part, and zero in the bright part. But you get nine exactly where dark meets bright. What did you build?  
**Robot:** It finds edges! My window is an edge detector!  
**Narrator:** This is called a convolution. It's a big word for, slide a small window, multiply, and add. Most windows are three by three. And here's a cartoon dog, after windows like ours went over the whole picture. Only the outlines light up.  
**Teacher:** And if the dog moves to the right, its edges move with it. The window still finds them, because the same window looks everywhere.  
**Robot:** So the nose problem is solved!  
**Teacher:** Then we make the picture smaller. We take four neighbours, and keep only the biggest. One, nine, three and two. What do you keep?  
**Robot:** Nine. I always listen to the loudest.  
**Narrator:** That's called pooling. The picture becomes half as wide, and half as high. But the strongest signals survive. So the next window sees a bigger part of the dog.  
**Narrator:** And then we repeat. Windows, pooling, windows, pooling. The first windows find edges. The next ones find corners, and fur. And later ones can find an eye, a snout, or an ear. Nobody writes those windows by hand. The network learns them, the same way it learned to feed the dog. Guess, measure, nudge.  
**Teacher:** A network like this is called a convolutional neural network. C N N, for short.  

## Step 1: Get the Photos

**Teacher:** Time for the real project. Make a new notebook, and call it dog breeds.  

```python
!pip install tensorflow scikit-learn matplotlib gradio
```

**Narrator:** First cell. The exclamation mark means, this is not Python. It's a command for the computer. pip install fetches the libraries we need. You only do this once. And in Colab, most of them are already there.  

```python
import os
import random
import shutil
import numpy as np
import matplotlib.pyplot as plt
import keras
from keras import layers
```

**Teacher:** Then we import our tools. os works with files and folders. random is for shuffling. shutil copies files. And numpy, or np for short, is for tables of numbers. The last three, you already know.  

```python
url = 'http://vision.stanford.edu/aditya86/ImageNetDogs/images.tar'
!curl -L -O {url}
!tar -xf images.tar
```

**Narrator:** Now the photos. The address is in the description, too. curl downloads a file. Big L means, follow it if the page has moved. Big O means, keep the original name. It's seven hundred and fifty seven megabytes, so this takes a while.  
**Narrator:** And tar unpacks it. The x is for extract, and the f means, from this file.  

```python
folders = sorted(os.listdir('Images'))
print(len(folders))
folders[:5]
```

**Teacher:** Let's see what we got. os.listdir gives the names of everything in a folder. sorted puts them in order. len counts them. And colon five, in square brackets, means only the first five.  
**Narrator:** Run it. One hundred and twenty folders. One for every breed. The long number in front is only a catalogue number.  
**Robot:** So the name of the folder is the answer!  
**Teacher:** Exactly. Many photo projects are organised like that. One folder for each answer.  

```python
BREEDS = ['n02085620-Chihuahua', 'n02110958-pug',
          'n02088364-beagle', 'n02099601-golden_retriever',
          'n02099712-Labrador_retriever',
          'n02106662-German_shepherd', 'n02110185-Siberian_husky',
          'n02110063-malamute', 'n02106550-Rottweiler',
          'n02111889-Samoyed']
```

**Narrator:** Now we write a list of the ten breeds we want. Square brackets make a list. The names must be exactly the same as the folders. So pause the video here, and copy them carefully.  

```python
total = 0
for breed in BREEDS:
    photos = os.listdir(os.path.join('Images', breed))
    total = total + len(photos)
    print(breed, len(photos))
print('total', total)
```

**Teacher:** How many photos do we have? A for loop does the same job for every item in a list. So here, it takes one breed after another. os.path.join builds the way to the folder, and it puts in the right slash on every computer.  
**Narrator:** We count the photos, and add them to the total. Run it. One thousand, four hundred and ninety six. Your download may have a few more, so your results will be a little different from ours. That's normal.  

```python
plt.figure(figsize=(9, 6))
for i, breed in enumerate(BREEDS[:6]):
    folder = os.path.join('Images', breed)
    first = sorted(os.listdir(folder))[0]
    photo = keras.utils.load_img(os.path.join(folder, first))
    plt.subplot(2, 3, i + 1)
    plt.imshow(photo)
    plt.title(breed.split('-')[1])
    plt.axis('off')
plt.show()
```

**Teacher:** And always look at your photos before you train. plt.figure opens an empty picture, and figsize is its width and height. enumerate walks through the list, and counts at the same time. So i is the number, and breed is the name.  
**Teacher:** load_img opens one photo. subplot makes a grid. Two rows, three columns, and then the place in the grid. imshow paints the photo. title writes the breed above it. And axis off hides the ruler around it.  
**Narrator:** Run it. We drew ours as cartoons for this video. You'll see the real ones. Gardens, sofas, people, and some dogs in costumes.  
**Robot:** I found one with a crown. I respect that.  

## Step 2: Three Piles

**Robot:** I have the photos. Can we train now?  
**Teacher:** Not yet. Imagine I give you the exam questions today, and the exam is tomorrow. What does your score tell me?  
**Robot:** That I have a good memory?  
**Teacher:** And nothing else. So we cut the photos into three piles. The big one is for training. Seventy percent. The network learns from these.  
**Teacher:** The second one is the practice exam. It's called validation. Fifteen percent. We look at it while we work, to see how it's going.  
**Teacher:** And the third one is the real exam. The test pile. It stays in the safe. We only take it out to give a finished model its mark.  
**Robot:** One thousand and forty three to learn from. Two hundred and twenty three to practise. And two hundred and thirty for the exam.  

```python
def make_piles(breed):
    photos = sorted(os.listdir(os.path.join('Images', breed)))
    random.shuffle(photos)
    a = int(0.70 * len(photos))
    b = int(0.85 * len(photos))
    piles = {'train': photos[:a],
             'val':   photos[a:b],
             'test':  photos[b:]}
    name = breed.split('-', 1)[1]
    for pile, files in piles.items():
        folder = os.path.join('dogs', pile, name)
        os.makedirs(folder, exist_ok=True)
        for f in files:
            shutil.copy(os.path.join('Images', breed, f), folder)
```

**Teacher:** Now we write a function of our own. def means, define. We call it make_piles, and its parameter is one breed. First it gets the names of the photos, in order. Then random.shuffle mixes them, because photos that sit next to each other can look alike.  
**Teacher:** Then we find the two places to cut. len counts the photos. Seventy percent of that is the first cut. Eighty five percent is the second. And int makes it a whole number, because there's no such thing as half a photo.  
**Narrator:** Next, a dictionary. That's what the curly brackets make. It connects a name with something else. train gets the photos up to the first cut. val is short for validation, and gets the ones in the middle. And test gets the rest.  
**Teacher:** split cuts the folder name at the dash. The one means, cut only once. And we keep the second part, the breed. Python starts counting at zero, so the second part has the number one.  
**Narrator:** And then, we go through the piles. items gives us both things, the name of the pile, and its photos. For every pile, we make a folder. os.makedirs creates it. exist_ok means, don't complain if it's already there. And shutil.copy puts each photo in its new place.  
**Teacher:** Run the cell. There's no output, because we only wrote the plan. Check your spaces, too. In Python, the spaces at the start of a line say what belongs together.  

```python
random.seed(42)
for breed in BREEDS:
    make_piles(breed)
os.listdir('dogs')
```

**Narrator:** Now we use it. random.seed fixes the shuffle. With the same number, you get the same piles every time. Then we call our function, once for every breed. Run it.  
**Robot:** Test, train, val. Three piles, on my own disk!  

## Loading Photos With Keras


```python
keras.utils.set_random_seed(42)
SIZE = (160, 160)

train = keras.utils.image_dataset_from_directory(
    'dogs/train', image_size=SIZE, batch_size=32,
    shuffle=True, seed=42)
```

**Teacher:** Keras has one function that loads a whole folder of photos. It has a long name. image_dataset_from_directory. Let's go through its questions, one by one.  
**Teacher:** First, the folder. Then image_size. Every photo is made one hundred and sixty by one hundred and sixty, because the network needs them all in the same size.  
**Teacher:** batch_size is how many photos it hands over at once. Thirty two. And the network makes one nudge after every batch.  
**Robot:** Why not one photo at a time?  
**Teacher:** One photo is a noisy teacher. Thirty two together are a better one. But if you took all of them at once, they might not fit in your memory.  
**Teacher:** shuffle true means, mix the photos again in every round. So it can't learn the order by heart. And seed fixes the random numbers, like before.  
**Narrator:** Run it. One thousand and forty three files, in ten classes. It made the classes from the folder names, all by itself.  

```python
val = keras.utils.image_dataset_from_directory(
    'dogs/val', image_size=SIZE, batch_size=32, shuffle=False)
test = keras.utils.image_dataset_from_directory(
    'dogs/test', image_size=SIZE, batch_size=32, shuffle=False)
```

**Narrator:** We do the same for the practice exam, and for the real exam. Only here, shuffle is false. An exam doesn't need mixing. And later, we want to know which photo was which.  

```python
names = train.class_names
names
```

**Teacher:** class_names has no brackets. So it's not a method. It's a piece of information that the dataset carries around. That's called an attribute.  
**Narrator:** Run it. The order is important. Chihuahua is number zero, and pug is number nine. Because the network never says a word. It only says a number.  

```python
photos, labels = next(iter(val))
print(photos.shape)
print(labels[:8])
print(photos.numpy().min(), photos.numpy().max())
```

**Teacher:** Now let's take out one batch, and look inside. iter opens the box, and next takes out the first batch. We get the photos, and their labels. The labels are the right answers.  
**Robot:** Run it! Thirty two photos. One hundred and sixty high. One hundred and sixty wide. Three colours. I can read a shape!  
**Teacher:** The labels are all zero, because the first ones are all Chihuahuas. And in the last line, min finds the smallest number, and max finds the biggest. Zero, and two hundred and fifty five. Remember that. We have to deal with it.  

## Step 3: Our First Network

**Teacher:** Now we build a C N N from zero. And you already know all the pieces.  
**Narrator:** The photo comes in. One hundred and sixty by one hundred and sixty pixels, in three colours. First we divide by two hundred and fifty five, so that every number is between zero and one. Small numbers are easier to learn from.  
**Narrator:** Then sixteen windows slide over the photo, and pooling makes it half the size. Then thirty two windows, and half the size again. Then sixty four windows, and half again.  
**Robot:** So the picture gets smaller, but there are more and more windows.  
**Teacher:** Most networks like this do the same. Less and less about where it is. More and more about what it is.  
**Narrator:** At the end, there are eighteen by eighteen squares, with sixty four answers each. We put them all in one long row. Then come sixty four neurons with ReLU. And then the last layer. Ten neurons, one for every breed.  
**Teacher:** The last layer is special. Each neuron gives a score to its own breed. And then something called softmax turns the ten scores into percentages. They always add up to one hundred.  
**Robot:** Always? What if I show it something that isn't a dog?  
**Teacher:** Then they still add up to one hundred. Remember that one, too.  

```python
small = keras.Sequential([
    keras.Input(shape=(160, 160, 3)),
    layers.Rescaling(scale=1/255),
    layers.Conv2D(filters=16, kernel_size=3, activation='relu'),
    layers.MaxPooling2D(pool_size=2),
    layers.Conv2D(filters=32, kernel_size=3, activation='relu'),
    layers.MaxPooling2D(pool_size=2),
    layers.Conv2D(filters=64, kernel_size=3, activation='relu'),
    layers.MaxPooling2D(pool_size=2),
    layers.Flatten(),
    layers.Dense(units=64, activation='relu'),
    layers.Dense(units=len(names), activation='softmax')])
```

**Teacher:** Now we write it in the notebook. Sequential, and a list of layers. Input gets the shape of one photo. And Rescaling multiplies every number by scale. One divided by two hundred and fifty five. So the brightest pixel becomes one.  
**Teacher:** Conv2D is the class for our sliding windows. filters is how many different windows we want. Sixteen. kernel_size is how big a window is. Three means, three by three. And relu is the bend.  
**Narrator:** MaxPooling2D listens to the loudest. pool_size two means, out of every two by two squares, it keeps only the biggest number.  
**Robot:** And then the same again, with thirty two windows. And again, with sixty four!  
**Teacher:** Flatten puts everything in one long row. It has no questions at all. Then a Dense layer, with sixty four units. And the last Dense has one unit for every breed. We write len of names, so it counts them by itself. And softmax makes the percentages.  
**Narrator:** That's the longest cell of the day. So pause here, and check your brackets and your commas. Then run it.  

```python
small.summary()
```

**Teacher:** Now, how many weights do you think there are?  
**Robot:** Ten thousand?  
**Narrator:** Run it, and look at the bottom. One million, three hundred and fifty one thousand, four hundred and two.  
**Teacher:** Let's check one row. The first Conv2D has four hundred and forty eight. One window is three by three, and it looks at three colours. That's twenty seven weights, plus one start number. Twenty eight. And we have sixteen windows.  
**Robot:** Twenty eight times sixteen. Four hundred and forty eight! It's right!  
**Teacher:** Now look at the biggest number. The Dense layer has more than one point three million. Nearly all of the weights sit in that one layer. Remember that for later.  
**Robot:** And right now, they're all random. I have a million random opinions.  

```python
small.compile(optimizer='adam',
              loss='sparse_categorical_crossentropy',
              metrics=['accuracy'])
```

**Teacher:** Then we compile. The optimizer is adam. If you write him as a word, you get his normal settings. The loss has a long name. sparse_categorical_crossentropy. Categorical means, there are several breeds. And sparse means, our answers are simple numbers, like zero or nine.  

## Training Day

**Teacher:** Before we train, what does the loss mean here? The network says how sure it is of the right breed. If it says ninety percent, the loss is tiny. Zero point one. If it says ten percent, the loss is two point three. And if it says one percent, it's four point six.  
**Robot:** So being wrong is bad. But being wrong and proud is terrible.  
**Teacher:** Ten percent is what you say when you have no idea, because there are ten breeds. So at the beginning, we expect about two point three.  

```python
history = small.fit(train, validation_data=val,
                    epochs=12, verbose=2)
```

**Teacher:** Now we train. fit gets the training pile. validation_data is the practice exam. After every round, the network is tested on it, but it never learns from it. Twelve epochs. And verbose two means, print one line for each epoch.  
**Narrator:** Run it. One epoch is thirty three batches, so thirty three nudges. In epoch one, the loss is two point three, and ten percent are right. It's only guessing. Now watch.  
**Robot:** Twenty two percent. Thirty two. Forty! Fifty one!  
**Robot:** Sixty five! Seventy eight! Eighty seven! I'm unstoppable!  
**Narrator:** Epoch twelve. Ninety nine percent of the training photos are right.  
**Robot:** Frame it! Put it on the wall! Call my motherboard!  
**Teacher:** Wait. Before we call anybody, read the other number in that line. val_accuracy. That's the practice exam. Those are photos it didn't learn from.  
**Robot:** Thirty percent? Where's the rest of it?  

```python
plt.plot(history.history['accuracy'], label='training photos')
plt.plot(history.history['val_accuracy'], label='practice exam')
plt.xlabel('epoch')
plt.ylabel('accuracy')
plt.legend()
plt.show()
```

**Teacher:** Let's draw it. The fit method gave us a history, and it remembers every epoch. plt.plot draws a line. label gives the line a name. xlabel and ylabel write along the sides. And legend shows the names of the lines in a little box.  
**Narrator:** Run it. One line climbs all the way to the top. The other one stays down, on the floor.  

```python
small.evaluate(test, verbose=0)
```

**Narrator:** And now the real exam, with evaluate. Run it. Thirty percent. That's hardly better than the random forest, which knows nothing about edges.  
**Robot:** But I had ninety nine!  
**Teacher:** You memorised. There are one thousand and forty three photos, and more than a million weights. That's enough room to remember every single sofa. This is called overfitting.  
**Narrator:** Look at the loss on the practice exam, too. First it goes down to two point zero. And then it climbs, up to five point three. Remember, two point three is somebody who has no idea. So this network is worse than that. It's wrong, and very sure about it.  
**Robot:** Wrong and proud.  
**Teacher:** So is deep learning bad? No. It's hungry. To learn good eyes from zero, you need a lot of photos, and about one hundred for each breed isn't enough. So we have two choices. Find a million photos. Or find somebody who has already seen them.  

## Step 4: Borrowed Eyes

**Teacher:** If you can play the guitar, how long does it take to learn the ukulele?  
**Robot:** Not long. I already know what strings do.  
**Teacher:** That's our plan. There's a network called MobileNet. It was trained on more than a million photos, of one thousand kinds of things. Cars, cups, birds, and a lot of animals.  
**Narrator:** Meet the veteran. He has already learned edges, fur, eyes, wheels and leaves. All those lessons are stored in his weights. And anyone can download them.  
**Robot:** Respected sir. May I borrow your eyes?  
**Narrator:** We take off his last layer, the one that names the thousand things. We keep the eyes. And on top, we put a new last layer, for our ten breeds.  
**Teacher:** And then we freeze the eyes. That means nobody is allowed to nudge them. Only our new layer learns.  
**Narrator:** The whole network has more than two million weights. But only twelve thousand, eight hundred and ten of them are learning.  
**Robot:** So it's much harder to memorise the sofas!  
**Teacher:** Right. And this is called transfer learning. A skill moves from one job to another.  

```python
eyes = keras.applications.MobileNetV2(
    input_shape=(160, 160, 3),
    include_top=False,
    weights='imagenet')
eyes.trainable = False
```

**Teacher:** In the notebook, we get the eyes with one function. keras.applications is a shelf full of famous networks, already trained. We take MobileNetV2.  
**Teacher:** input_shape is the size of our photos. include_top is false, so please leave out the last layer, the one that names a thousand things. And weights, imagenet, means, send me everything it learned.  
**Narrator:** trainable is an attribute, and we set it to false. That's the freezing. Run it, and the weights are downloaded for you.  
**Teacher:** And there's one more trick against memorising. Every time the network sees a photo, we change it a little. We flip it, like in a mirror. We turn it a bit. Or we zoom in. A flipped pug is still a pug.  
**Robot:** But to me, it's a photo I've never seen before.  
**Narrator:** That's called data augmentation. It only happens during training. In the exam, the photos stay as they are.  

```python
augment = keras.Sequential([
    layers.RandomFlip(mode='horizontal'),
    layers.RandomRotation(factor=0.1),
    layers.RandomZoom(height_factor=0.1)])
```

**Teacher:** So we make a little Sequential, just for that. RandomFlip has a mode. horizontal means, swap left and right. We don't flip them upside down. Dogs don't often stand on their heads.  
**Narrator:** RandomRotation turns the photo. A factor of zero point one means, up to a tenth of a full circle, in both directions. And RandomZoom goes closer, or further away. Its height_factor says by how much. Up to ten percent.  

```python
model = keras.Sequential([
    keras.Input(shape=(160, 160, 3)),
    augment,
    layers.Rescaling(scale=1/127.5, offset=-1),
    eyes,
    layers.GlobalAveragePooling2D(),
    layers.Dropout(rate=0.2),
    layers.Dense(units=len(names), activation='softmax')])
model.summary()
```

**Teacher:** Now we stack it all. First our augment. Then Rescaling, but this time with two questions. MobileNet wants its numbers between minus one and one. So we divide by one hundred and twenty seven point five. And then offset takes one away.  
**Robot:** Let me check. Zero, take away one, is minus one. And two hundred and fifty five, divided by one hundred and twenty seven point five, is two. Take away one. One! It fits!  
**Teacher:** Then come the eyes. They look at twenty five places in the photo, and give one thousand two hundred and eighty answers for each. GlobalAveragePooling2D takes the average of all those places. So one single row is left.  
**Teacher:** Dropout switches off some of those answers while we train. rate zero point two means, two out of ten, picked at random. So the network can't lean on only a few of them. And at the end, our ten breeds.  
**Narrator:** Run it, and look at the bottom of the table. Trainable, twelve thousand, eight hundred and ten. That's our new layer. Non-trainable, more than two million. Those are the frozen eyes.  

```python
model.compile(optimizer='adam',
              loss='sparse_categorical_crossentropy',
              metrics=['accuracy'])
history = model.fit(train, validation_data=val,
                    epochs=8, verbose=2)
```

**Teacher:** Compile and fit, exactly like before. The same photos. The same three piles. Eight epochs.  
**Narrator:** Run it. After one epoch, the practice exam says eighty six percent.  
**Robot:** After one?!  
**Narrator:** Then ninety. And it stays close to that, until the end.  

```python
model.evaluate(test, verbose=0)
```

**Narrator:** And now the real exam. Our own network got thirty percent. With borrowed eyes, it's... ninety.  
**Robot:** Ninety one! I'm standing on the shoulders of a very small giant!  
**Teacher:** Two hundred and seven right, out of two hundred and thirty. It took us about a minute and a half, without a graphics card.  
**Teacher:** But one honest note. The Stanford photos come from ImageNet. That's the same big collection that MobileNet learned from. So it has probably seen many of these dogs before, and our exam is a bit too easy. We'll fix that soon, with photos from outside.  

## Step 5: The Husky Problem

**Teacher:** Ninety percent. Are we finished?  
**Robot:** Yes. Let's eat.  

```python
probs = model.predict(test, verbose=0)
guess = probs.argmax(axis=1)
truth = np.concatenate([y for x, y in test])
print(probs.shape)
print(guess[:8])
print(truth[:8])
```

**Teacher:** One number can hide a lot. So let's get every single answer. predict gives ten percentages for every photo. argmax finds the place of the biggest one. And axis one means, look along the row. One photo at a time.  
**Teacher:** truth collects the right answers from all the batches. And np.concatenate glues them together, into one long list.  
**Narrator:** Run it. Two hundred and thirty photos, with ten percentages each. Then the first eight guesses. And below them, the first eight right answers.  
**Robot:** Look at number seven! I said two, but it was zero. I called a Chihuahua a Labrador!  

```python
from sklearn.metrics import ConfusionMatrixDisplay

ConfusionMatrixDisplay.from_predictions(
    truth, guess, display_labels=names,
    xticks_rotation='vertical', colorbar=False)
plt.show()
```

**Teacher:** And now, a table of all the mistakes. ConfusionMatrixDisplay is a class from scikit-learn. Its method, from_predictions, gets the truth, and the guesses. display_labels writes the names. xticks_rotation turns them, so that they fit. And colorbar false leaves out the colour scale at the side.  
**Narrator:** Run it. And there's your table.  
**Teacher:** Let me draw it bigger. There's a row for every real breed, and a column for every guess. The diagonal means it was right.  
**Narrator:** German shepherds, nineteen out of nineteen. Labradors, twenty five out of twenty five. Rottweilers and Samoyeds, all of them right.  
**Robot:** I'm brilliant. And what's that red square?  
**Teacher:** Those are the huskies. Twenty seven huskies took the exam. Twelve of them were called husky. And fourteen were called malamute.  
**Robot:** I told you! It's the same dog!  
**Teacher:** Here they are. The malamute is bigger and heavier, and its eyes are brown. The husky is lighter, and it often has blue eyes.  
**Robot:** From over here, it's the same wolf twice.  
**Narrator:** They both come from the snow. They both have a mask on the face, pointy ears, and a bushy tail. And from a photo, it's hard to tell how heavy a dog is. Even people mix them up.  
**Narrator:** So fourteen of our twenty three mistakes are this one mistake. The model isn't a little bad at everything. It's very good at nine breeds. But with huskies, it's wrong more often than it's right.  
**Teacher:** This table is called a confusion matrix. Always make one. It tells you what to work on.  
**Teacher:** So what can we do? The borrowed eyes were trained on everything. Cups, cars, and dogs. We can wake up the last few layers, and let them look a bit closer at our dogs.  

```python
eyes.trainable = True
last = ('block_14', 'block_15', 'block_16', 'Conv_1')

for layer in eyes.layers:
    is_last = layer.name.startswith(last)
    is_norm = isinstance(layer, layers.BatchNormalization)
    layer.trainable = is_last and not is_norm
```

**Teacher:** This is called fine-tuning. First we wake up all the eyes, and then we put most of them back to sleep. The last blocks of MobileNet have names that start with block fourteen, fifteen, sixteen, and Conv one. startswith checks how a name begins.  
**Teacher:** isinstance asks, was this thing made from that class? We leave the BatchNormalization layers asleep. Their job is to keep the numbers steady, and waking them up with so few photos can do harm.  
**Narrator:** So a layer may learn, if it's one of the last ones, and if it's not a normalization layer. Run it.  

```python
model.compile(optimizer=keras.optimizers.Adam(learning_rate=0.00001),
              loss='sparse_categorical_crossentropy',
              metrics=['accuracy'])
history = model.fit(train, validation_data=val,
                    epochs=8, verbose=2)
```

**Teacher:** After a change like this, always compile again. If you don't, the change is ignored. And look at the learning_rate. It's one hundredth of Adam's normal size. Big nudges would destroy what the eyes already know.  
**Narrator:** Run it. Eight more epochs. The training photos get better.  

```python
model.evaluate(test, verbose=0)
```

**Narrator:** And the exam? Ninety percent. Before, it was also ninety percent.  
**Robot:** So we did all that for nothing?  
**Teacher:** This time, yes. And I want you to see that. When we tried this in an earlier run, it went from ninety one to ninety three. The same trick, but another random start. A few photos, up or down, can simply be luck. So fine-tuning is worth a try. But it's not magic. What would really help is more photos, of huskies and malamutes.  
**Robot:** More data. It's always more data.  

## Step 6: The Real World

**Teacher:** Now the test that I trust the most. One hundred and fifty two photos that were not in the Stanford collection. People took them of their own dogs, and shared them online.  
**Robot:** Bring them in. I got ninety!  
**Narrator:** Seventy four percent.  
**Robot:** What happened?  
**Teacher:** Reality. Strange angles. Bad light. Half a dog. And only five of the seventeen huskies were right. These are not pictures that somebody picked for a collection.  
**Narrator:** So remember this. The score on your own test pile is a promise. The score in the real world is the truth. Always collect some photos of your own, and try those too.  
**Teacher:** And now, finally. The flower.  
**Robot:** I've been waiting for this.  
**Teacher:** Softmax gives us ten percentages, and they must add up to one hundred. But there's no box for, this is not a dog. So even for a flower, the network has to share one hundred percent between ten breeds. And the Chihuahua got sixty six.  
**Robot:** It's like an exam where every question is, which dog is this? And somebody put a flower in it.  
**Teacher:** Exactly. And a photo of a temple was a Chihuahua too, with fifty nine percent.  
**Robot:** When in doubt, Chihuahua.  
**Narrator:** Here's a simple repair. If the highest percentage is below eighty, the model says, I'm not sure. The flower is out. The temple is out.  
**Narrator:** In the real world photos, it now answers only one hundred and eight of them. And eighty seven percent of those answers are right. For the others, it asks for another photo.  
**Robot:** So I answer less often, and I'm wrong less often. I feel wise.  
**Teacher:** A better repair is an eleventh folder, called not a dog. Put in flowers, temples, cats and sofas. Because a high percentage doesn't mean that it knows. It only knows the world you showed it.  

```python
def predict(path):
    photo = keras.utils.load_img(path, target_size=SIZE)
    numbers = keras.utils.img_to_array(photo)
    batch = np.expand_dims(numbers, axis=0)
    p = model.predict(batch, verbose=0)[0]
    for i in p.argsort()[::-1][:3]:
        print(names[i], round(100 * float(p[i]), 1), '%')
    if p.max() < 0.8:
        print('I am not sure. Show me another photo.')
```

**Teacher:** Now we write a function for your own photos. Its parameter is path. That's where the photo is. load_img opens it, and target_size gives it the right size. Then img_to_array turns it into numbers.  
**Teacher:** Now a small trap. The network always wants a batch, even when it's only one photo. So np.expand_dims puts our photo in a box of its own. axis zero means, the new box goes around the outside.  
**Narrator:** The answer has one row, and we take row zero. Then argsort sorts the places, from the smallest to the biggest. Minus one turns that around. And colon three takes the best three. round keeps one digit after the point.  
**Narrator:** And if even the best one is below eighty percent, it says, I am not sure. Run the cell.  

```python
folder = 'dogs/test/beagle'
first = sorted(os.listdir(folder))[0]
predict(os.path.join(folder, first))
```

**Narrator:** Let's give it a beagle from the exam. Run it. Ninety nine percent beagle. Correct.  
**Teacher:** And now your own photo. Put it next to the notebook, and write its name in the brackets, in quotes.  

## When Your Code Fights Back

**Teacher:** When you try this yourself, something will go wrong. It always does. So here are five classic mistakes.  
**Robot:** I've made all of them. Some of them today.  
**Teacher:** Number one belongs to notebooks. A red message. NameError. Name, train, is not defined. It means that the notebook has never heard of train. So you skipped a cell, or you restarted. Run all the cells from the top.  
**Teacher:** Number two. There's no error, but the score is bad. First, check the numbers that go in. MobileNet wants them between minus one and one. So we removed our Rescaling line, just to see what happens.  
**Narrator:** No red text. No warning. The program ran to the end. And the exam went from ninety percent, down to thirty one.  
**Robot:** One missing line! And nobody told me!  
**Teacher:** That's the dangerous kind. So when a score looks too low, take one photo, and print its smallest and its biggest number. Are they what the network expects?  
**Teacher:** Number three. Nudges that are too big. Remember the tiny ones, in fine-tuning? We tried it again, with normal nudges, and with all the layers awake.  
**Narrator:** From ninety percent, down to forty. Three epochs were enough to ruin those good eyes.  
**Robot:** You gave the veteran a headache.  
**Teacher:** Number four. Out of memory. Your computer stops in the middle, because the photos don't fit. Make the batch smaller. Sixteen, instead of thirty two. Or make the photos smaller.  
**Teacher:** And number five is the strange one. The score is too good. Ninety nine percent, on the first day.  
**Robot:** And that's bad?  
**Teacher:** It's suspicious. Maybe some training photos have slipped into the exam. The same photo twice, or two photos taken one second apart. So check your piles, before you celebrate.  

## Step 7: Make It an App

**Robot:** My friends don't have Python. How do I show them my brain?  
**Teacher:** We give it a small web page. There's a free library called Gradio, and it does that in a few lines.  

```python
model.save('dog_breeds.keras')
model = keras.models.load_model('dog_breeds.keras')
```

**Teacher:** First we save the model. save is a method, and it writes everything into one file. load_model brings it back. Tomorrow, or on another computer. And nobody has to train it again.  

```python
import gradio as gr

def guess(photo):
    photo = photo.resize((160, 160))
    batch = np.expand_dims(np.array(photo), axis=0)
    p = model.predict(batch, verbose=0)[0]
    if p.max() < 0.8:
        return {'I am not sure': 1.0}
    return {names[i]: float(p[i]) for i in range(len(names))}
```

**Teacher:** Then one function. Gradio hands us the photo. resize gives it the right size. np.array makes numbers out of it, and expand_dims puts it in its box. You know these.  
**Narrator:** If the best percentage is below eighty, we return, I am not sure. Otherwise, we return a dictionary, with every name, and its percentage.  

```python
page = gr.Interface(fn=guess,
                    inputs=gr.Image(type='pil'),
                    outputs=gr.Label(num_top_classes=3))
page.launch()
```

**Teacher:** And now the page. Interface is a class. fn is the function to use. We write it without brackets, because we hand it over. We don't call it ourselves.  
**Narrator:** inputs is what people put in. An image. type, pil, means, give it to us as a picture that Python can resize. And outputs is what they get back. A label, with the best three answers. Then launch starts the page, and gives you an address for your browser.  
**Teacher:** Now drop in a beagle.  
**Robot:** Ninety eight percent beagle! With buttons and everything!  
**Teacher:** And the flower?  
**Robot:** I am not sure.  
**Teacher:** I'm so proud of you.  

## All 120 Breeds

**Robot:** Ten breeds is cute. Give me all of them.  
**Teacher:** All right. You only change one thing. The list of folders. The code stays the same, because the last layer counts the breeds by itself.  
**Narrator:** We tried it. One hundred and twenty breeds, and more than seventeen thousand photos. We kept the eyes frozen, and skipped the flipping and turning, to save time. Seventy nine percent right. With a blind guess, you'd get less than one.  
**Narrator:** And if it may name five breeds, the right one is among them ninety seven percent of the time.  
**Robot:** Some of those terriers are only different by one eyebrow!  
**Teacher:** And now you know what to do next. Look at the mistakes.  

## The Whole Story

**Narrator:** Let's put it all together. A neuron multiplies, adds, and stays silent below zero. That silence is a bend. Layers stack the bends, until tangled things can be separated.  
**Narrator:** For photos, small windows slide over the picture. They find edges, then ears, then dogs. From zero, our network memorised, and got thirty percent. With borrowed eyes, ninety. And in the real world, seventy four.  
**Teacher:** And you know how to read Keras now. A layer is a class. Its parameters are questions. And five methods do all the work. Summary, compile, fit, evaluate, predict.  
**Teacher:** And the habits matter more than the code. Make three piles. Look at the mistakes. And test it in the real world.  
**Teacher:** Now it's your turn. Choose three things that you can photograph. Three shoes, three fruits, or three leaves. Take fifty photos of each, put them in three folders, and change the list. Then tell us in the comments what you chose, and how many percent you got.  
**Robot:** And tell us which animal we should do next. Anything but huskies.  
**Narrator:** If you want to see something again, the timeline under the video takes you straight to it. Thank you for watching.  
**Robot:** Am I conscious yet?  
**Teacher:** Robot. What's this?  
**Robot:** I am not sure. But it's very calm.  
