"""
Code shown on screen in Episode 4. Every chunk is plain ASCII.

Chunks are joined in order by verify_examples.py, which runs the Python
samples and compiles/runs the Java samples. If you edit a chunk, run:

    python verify_examples.py
"""

# ---------------------------------------------------------------- OBSERVER --

OBS_PY_STATION = '''
class WeatherStation:
    def __init__(self):
        self._observers = []

    def subscribe(self, observer):
        self._observers.append(observer)

    def unsubscribe(self, observer):
        self._observers.remove(observer)

    def set_temperature(self, temperature):
        print(f"Temperature: {temperature} C")
        for observer in self._observers:
            observer.update(temperature)
'''

OBS_PY_DISPLAYS = '''
class PhoneDisplay:
    def update(self, temperature):
        print(f"Phone shows {temperature} C")


class TVDisplay:
    def update(self, temperature):
        print(f"TV shows {temperature} C")
'''

OBS_PY_USAGE = '''
station = WeatherStation()
phone = PhoneDisplay()
tv = TVDisplay()

station.subscribe(phone)
station.subscribe(tv)

station.set_temperature(29)
'''

OBS_PY_OUTPUT = '''Temperature: 29 C
Phone shows 29 C
TV shows 29 C'''

OBS_JAVA_IFACE = '''
import java.util.ArrayList;
import java.util.List;

interface Observer {
    void update(int temperature);
}
'''

OBS_JAVA_DISPLAYS = '''
class PhoneDisplay implements Observer {
    public void update(int temperature) {
        System.out.println("Phone shows " + temperature + " C");
    }
}

class TVDisplay implements Observer {
    public void update(int temperature) {
        System.out.println("TV shows " + temperature + " C");
    }
}
'''

OBS_JAVA_STATION_A = '''
class WeatherStation {
    private final List<Observer> observers = new ArrayList<>();
    private int temperature;

    public void subscribe(Observer observer) {
        observers.add(observer);
    }

    public void unsubscribe(Observer observer) {
        observers.remove(observer);
    }

    // setTemperature() is on the next screen
'''

OBS_JAVA_STATION_B = '''
    // WeatherStation, continued
    public void setTemperature(int temperature) {
        this.temperature = temperature;
        System.out.println("Temperature: " + temperature + " C");

        for (Observer observer : observers) {
            observer.update(this.temperature);
        }
    }
}
'''

OBS_JAVA_USAGE = '''
WeatherStation station = new WeatherStation();

station.subscribe(new PhoneDisplay());
station.subscribe(new TVDisplay());

station.setTemperature(29);
'''

# ---------------------------------------------------------------- STRATEGY --

STR_PY_STRATEGIES = '''
class FastestRoute:
    def calculate(self, destination):
        return f"Fastest route to {destination}"


class ShortestRoute:
    def calculate(self, destination):
        return f"Shortest route to {destination}"
'''

STR_PY_APP = '''
class NavigationApp:
    def __init__(self, strategy):
        self.strategy = strategy

    def set_strategy(self, strategy):
        self.strategy = strategy

    def navigate(self, destination):
        print(self.strategy.calculate(destination))
'''

STR_PY_USAGE = '''
app = NavigationApp(FastestRoute())
app.navigate("Airport")

app.set_strategy(ShortestRoute())
app.navigate("Airport")
'''

STR_PY_OUTPUT = '''Fastest route to Airport
Shortest route to Airport'''

STR_JAVA_STRATEGIES = '''
interface RouteStrategy {
    String calculate(String destination);
}

class FastestRoute implements RouteStrategy {
    public String calculate(String destination) {
        return "Fastest route to " + destination;
    }
}

class ShortestRoute implements RouteStrategy {
    public String calculate(String destination) {
        return "Shortest route to " + destination;
    }
}
'''

STR_JAVA_APP = '''
class NavigationApp {
    private RouteStrategy strategy;

    NavigationApp(RouteStrategy strategy) {
        this.strategy = strategy;
    }

    public void setStrategy(RouteStrategy strategy) {
        this.strategy = strategy;
    }

    public void navigate(String destination) {
        System.out.println(strategy.calculate(destination));
    }
}
'''

STR_JAVA_USAGE = '''
NavigationApp app = new NavigationApp(new FastestRoute());
app.navigate("Airport");

app.setStrategy(new ShortestRoute());
app.navigate("Airport");
'''

# Used only in the "Strategy versus a large conditional" scene.
STR_WITHOUT = '''
def navigate(mode, dest):
    if mode == "fastest":
        return fastest(dest)
    elif mode == "shortest":
        return shortest(dest)
    elif mode == "no_tolls":
        return no_tolls(dest)
    # ...one more branch for
    # every new kind of route
'''

STR_WITH = '''
class NavigationApp:
    def navigate(self, dest):
        print(self.strategy.calculate(dest))

# FastestRoute, ShortestRoute,
# TollFreeRoute: one class each
'''

# ----------------------------------------------------------------- COMMAND --

CMD_PY_LIGHT = '''
class Light:
    def turn_on(self):
        print("Light is ON")

    def turn_off(self):
        print("Light is OFF")
'''

CMD_PY_COMMANDS = '''
class LightOnCommand:
    def __init__(self, light):
        self.light = light

    def execute(self):
        self.light.turn_on()


class LightOffCommand:
    def __init__(self, light):
        self.light = light

    def execute(self):
        self.light.turn_off()
'''

CMD_PY_REMOTE = '''
class RemoteControl:
    def __init__(self):
        self.command = None

    def set_command(self, command):
        self.command = command

    def press_button(self):
        if self.command is not None:
            self.command.execute()
'''

CMD_PY_USAGE = '''
light = Light()
remote = RemoteControl()

remote.set_command(LightOnCommand(light))
remote.press_button()

remote.set_command(LightOffCommand(light))
remote.press_button()
'''

CMD_PY_OUTPUT = '''Light is ON
Light is OFF'''

CMD_JAVA_IFACE = '''
interface Command {
    void execute();
}

class Light {
    void turnOn() {
        System.out.println("Light is ON");
    }

    void turnOff() {
        System.out.println("Light is OFF");
    }
}
'''

CMD_JAVA_ON = '''
class LightOnCommand implements Command {
    private final Light light;

    LightOnCommand(Light light) {
        this.light = light;
    }

    public void execute() {
        light.turnOn();
    }
}
'''

CMD_JAVA_OFF = '''
class LightOffCommand implements Command {
    private final Light light;

    LightOffCommand(Light light) {
        this.light = light;
    }

    public void execute() {
        light.turnOff();
    }
}
'''

CMD_JAVA_REMOTE = '''
class RemoteControl {
    private Command command;

    void setCommand(Command command) {
        this.command = command;
    }

    void pressButton() {
        if (command != null) {
            command.execute();
        }
    }
}
'''

CMD_JAVA_USAGE = '''
Light light = new Light();
RemoteControl remote = new RemoteControl();

remote.setCommand(new LightOnCommand(light));
remote.pressButton();

remote.setCommand(new LightOffCommand(light));
remote.pressButton();
'''

# Undo: an explicit undo() method on every command, plus a history stack.
CMD_PY_UNDO_CMD = '''
class LightOnCommand:
    def __init__(self, light):
        self.light = light

    def execute(self):
        self.light.turn_on()

    def undo(self):
        self.light.turn_off()
'''

CMD_PY_UNDO_REMOTE = '''
class RemoteControl:
    def __init__(self):
        self.history = []

    def press(self, command):
        command.execute()
        self.history.append(command)

    def undo_last(self):
        if self.history:
            self.history.pop().undo()
'''

CMD_PY_UNDO_USAGE = '''
light = Light()
remote = RemoteControl()

remote.press(LightOnCommand(light))
remote.undo_last()
'''

CMD_PY_UNDO_OUTPUT = '''Light is ON
Light is OFF'''
