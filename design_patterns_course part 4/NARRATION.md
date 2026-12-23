# Episode 4 - Scene-by-scene narration

Generated from the `self.say(...)` calls in `observer_strategy_command_video.py`, in playback order.
Voice: en-US-GuyNeural, rate +5%, volume +0%. Each numbered line is one voiceover beat; the
animations inside that beat are timed to the real audio duration (tracker).

## Opening hook (0:00 - 0:40 and reveal)

1. How does your phone notify several apps when something changes?
2. How can a navigation app switch between different routes without rewriting everything?
3. And what if you could turn an action into an object that you can save, queue, or undo?
4. Meet Observer, Strategy, and Command.
5. These three patterns help your software react to events, change behavior flexibly, and manage actions cleanly. For each one, we start with an everyday picture, then look at the problem it solves, and finally read working code in both Python and Java.
6. This is Episode 4 of The Art of Writing Better Code. In earlier episodes we looked at ways to create objects and ways to structure them. Today we focus on behavior.

## Pattern 1: Observer

1. Pattern one: Observer.
2. Imagine a group chat. When someone sends a message, every member of the group gets a notification.
3. The sender does not message each person one by one, and does not need to know what each person does with the message. The message is sent once, and everyone who subscribed hears about it.
4. That is the Observer pattern. It defines a one-to-many relationship. When one object changes state, all of its registered observers are notified.
5. Let us see why this pattern exists. Here is a weather station. Whenever the temperature changes, it must update a phone display, a desktop display, and a TV display.
6. The simple approach is for the station to call each display directly. It has to know every display, and it has to call each one by name.
7. That works, until a new device shows up. Now the station must be edited to know about a fourth display. Every new display means changing the station again. The station is tangled up with every single display. Too many direct dependencies.
8. Observer fixes this by flipping the relationship. The weather station keeps a list of subscribers, and it does not care who they are.
9. Each display subscribes itself to the station. From now on, the station only needs to know that it has some observers.
10. Now the temperature changes from twenty-four to twenty-nine degrees Celsius. The station sends one notification, and every subscribed display updates.
11. Suppose the TV display unsubscribes. When the temperature changes again, only the phone and the desktop display update. The TV stays quiet, and still shows twenty-nine.
12. The whole idea fits in three words: subscribe, notify, update.
13. Here is the pattern in Python. The station keeps a private list of observers, which starts out empty.
14. The subscribe method adds an observer to that list. The unsubscribe method removes one.
15. The set temperature method changes the station's state. Then it loops over every registered observer and calls update on each one. The station never checks what kind of display it is talking to.
16. Each display is a tiny class with an update method. As long as it has update, the station can notify it.
17. Now we put it together. Create a station and two displays, subscribe both, and set the temperature to twenty-nine.
18. The output shows one change, and two notifications: the phone and the TV both show twenty-nine degrees.
19. In Java, we make the contract explicit with an interface. Observer has a single method called update. Phone display and TV display both implement it.
20. The weather station only knows about the Observer interface. So it can notify any display without knowing which concrete type it is.
21. Here is the interface. It declares one method, update, that takes the new temperature.
22. And here are the two displays that implement it. Each one prints what it received.
23. The weather station holds a list of observers. Subscribe adds to the list, and unsubscribe removes from it.
24. And set temperature stores the new value, prints it, and calls update on every observer in the list.
25. Usage looks the same as in Python. Subscribe a phone display and a TV display, then set the temperature. The output is identical.
26. You will meet Observer in graphical interfaces as event listeners, in notification systems, in live dashboards, in event-driven applications, and in model-view designs.
27. A few cautions. Subscriptions must be managed, or forgotten observers can leak memory. Observers that cause further changes can create unexpected notification loops. And in real systems, direct method calls are often replaced by asynchronous messaging or event queues, but the idea stays the same.

## Pattern 2: Strategy

1. Pattern two: Strategy.
2. Imagine a navigation app. Sometimes you want the fastest route. Sometimes the shortest route. Sometimes a route that avoids toll roads.
3. The destination stays the same, but the strategy for reaching it changes.
4. That is the Strategy pattern. It encapsulates interchangeable algorithms behind a common interface, so the client can switch between them.
5. Here is the problem. Suppose the navigation app handles every route type inside one large method, with a branch for each one.
6. Then someone asks for a scenic route. Then a route without highways. Then a walking mode. The method keeps growing, every change risks breaking an older branch, and it becomes hard to read and hard to test.
7. Strategy gives each algorithm its own class. Here we have three strategies: fastest, shortest, and toll free. The navigation app is connected to them through one shared interface.
8. The destination is the airport. First, the app selects the fastest route strategy, and asks it to calculate.
9. Now the app switches to the toll free strategy. The destination is the same, and the app itself is untouched. Only the strategy it holds has changed, so the result changes.
10. In Python, each strategy is a small class with the same method name: calculate. They take a destination and return a description of the route.
11. The navigation app receives a strategy when it is created, and keeps it. The navigate method does not contain any route logic. It simply delegates to whichever strategy it currently holds.
12. The set strategy method lets us change the behavior at runtime. The app never needs to know the internal details of any algorithm.
13. In the usage, we start with the fastest strategy and navigate to the airport. Then we switch to the shortest strategy, and navigate again.
14. One honest note. This example illustrates the design structure. It does not calculate actual road routes.
15. In Java, the shared interface is explicit. Route strategy declares a calculate method. Fastest route and shortest route both implement it.
16. The navigation app stores a route strategy, not a specific class. Because the field is typed as the interface, any implementation can be plugged in, now or later.
17. Usage looks the same. Create the app with the fastest strategy and navigate. Then call set strategy with a shortest route, and navigate again.
18. Here is the comparison. Without Strategy, one method contains every branch, and it grows each time a new algorithm is added.
19. With Strategy, each algorithm lives in its own class, and the client talks to a shared interface.
20. That said, a few simple conditionals are not automatically a problem. Strategy pays off when the algorithms are interchangeable, have genuinely different implementations, or need to be chosen independently.
21. Strategy shows up in pricing algorithms, payment methods, sorting and filtering approaches, compression algorithms, validation rules, and even machine learning, where different prediction models can be swapped behind the same interface.

## Pattern 3: Command

1. Pattern three: Command.
2. Think about a remote control. You press a button, and something happens. The button does not understand how the television works inside.
3. The button simply triggers a command, and the command knows exactly what action to perform.
4. That is the Command pattern. It encapsulates a request as an object, separating the object that asks for an action from the object that performs it.
5. Now imagine a remote control wired directly to a light, a fan, and a television.
6. The remote now contains special-case logic for every device: which button turns on which light, which button starts which fan.
7. Add a speaker, and the remote must be rewritten again. The more devices we add, the more complicated the remote becomes. The remote knows too much.
8. The Command pattern puts a command object between the remote and the device. Meet the light on command and the light off command. Each one stores a reference to the light.
9. When the user presses a button, the remote hands the request to its current command. The command then calls the light, and the light turns on.
10. Now give the same remote a different command. Press the button again, and the light turns off. The remote never needed to know anything about lights. It only knows how to execute a command.
11. In Python, we start with the receiver, the object that does the real work. The light can turn on and turn off.
12. Each command stores a reference to the light, and has an execute method. The light on command calls turn on. The light off command calls turn off.
13. The remote control holds a current command. Set command passes one in. Press button checks that a command exists, and calls its execute method.
14. Notice that the remote never mentions the light. It invokes the command, and the command calls the light.
15. Here is the usage. We create a light and a remote. We give the remote a light on command and press the button. Then we give it a light off command and press again.
16. In Java, the same structure uses an interface. Command declares one method: execute. The remote control holds a Command, not a specific one. Light on command implements the interface, and calls the light.
17. The interface has just execute. And the light is the receiver, with turn on and turn off methods that print their state.
18. Light on command implements Command. It receives a light in its constructor, and execute calls turn on.
19. Light off command has the same shape, except that execute calls turn off.
20. The remote control stores a Command. When the button is pressed, it executes the command, if there is one.
21. Usage is the same idea. Set a light on command, press the button, then set a light off command, and press again. The output matches the Python version.
22. Here is why this pattern is so powerful. Because a command is an object, a program can store it, queue it, log it, or pair it with an undo operation. Watch. The light begins off. Executing the light on command turns it on, and the command is saved in a history.
23. Now the user asks to undo. The program takes the last command from the history, and calls its undo method, which does the reverse: it turns the light off.
24. To implement undo in code, we add an explicit undo method to the command. The earlier example only had execute, so it could not undo anything. Here, light on command gets an undo method that does the reverse: it turns the light off.
25. The remote keeps a history list. Press runs the command and saves it. Undo last pops the most recent command and calls its undo method.
26. So pressing light on, and then undoing, prints light is on, and then light is off.
27. Commands show up in job queues, task scheduling, editor actions like undo and redo, and transaction-like workflows, anywhere an action needs to be passed around, delayed, recorded, or reversed.

## Comparison scene

1. Let us put the three patterns side by side. Observer answers: who needs to know when something changes? It notifies subscribed observers.
2. Strategy answers: which behavior or algorithm should be used? It makes algorithms interchangeable.
3. And Command answers: how can a request be represented and executed? It packages an action as an object.
4. Here is a way to remember them. Observer: tell the interested objects.
5. Strategy: choose how to do it.
6. Command: package what to do.
7. Just like the patterns from earlier episodes, from Factory Method to Facade, these solve different problems. Strategy and Command can even look similar in a class diagram, because both use a simple interface. What differs is the intent: choosing an algorithm, versus packaging a request.

## Interactive knowledge check

1. Time for a quick knowledge check. I will describe a situation, and you pick the pattern. Pause the video if you want more time.
2. Question one. A stock price dashboard needs to update several subscribed widgets whenever the price changes. Which pattern fits?
3. That is Observer. The widgets subscribe, and the price source notifies every one of them when the price changes.
4. Question two. An application should let the user switch between different discount calculations. Which pattern fits?
5. That is Strategy. Each discount calculation is an interchangeable algorithm behind one interface.
6. Question three. A text editor needs to represent user actions so they can be queued or potentially undone. Which pattern fits?
7. That is Command. Each user action becomes an object that can be stored, queued, and given an undo operation.

## Closing scene

1. Today, you learned three ways to organize behavior. Observer lets objects react to changes. Strategy lets you switch algorithms without rewriting the client.
2. Command turns an action into an object that can be executed, and potentially stored, queued, or reversed.
3. The secret is not to use every pattern everywhere. It is to recognize the problem, and choose the simplest design that solves it.
4. Which pattern did you find easiest to understand? Tell me in the comments.
5. In the next episode, we will explore State, Template Method, and Chain of Responsibility.
6. Thanks for watching. If this helped you, subscribe, so you do not miss the rest of the playlist. See you in the next episode.

