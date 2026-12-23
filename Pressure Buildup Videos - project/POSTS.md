# LinkedIn posts - pressure buildup pair

Posting order: 1) "Why Engineers Shut a Good Oil Well on Purpose", 2) "The Horner Plot". The first one's end card points to the second.

---

## 1. Why Engineers Shut a Good Oil Well on Purpose

A well is making 500 barrels a day, and the engineer closes it.

On purpose.

It's called a pressure buildup test. Once nothing is flowing, oil from deeper in the rock keeps pushing toward the well, and the pressure at the bottom climbs back up. A gauge down the hole records that climb.

How fast it climbs tells you how easily oil moves through the rock. The jump right after shut-in tells you whether the area around the hole is clogged with drilling mud and fines. Engineers call that clog skin.

The idea didn't start in oil. Charles Theis worked it out for water wells in 1935. Miller, Dyes and Hutchinson brought it to oil in 1950, and Horner followed in 1951.

The catch is that every hour the well is shut in, you're not selling oil. So tests are kept short.

Would you shut a good well for a day just to read it?
A) Yes, test it  B) Keep it flowing  C) Only when it's already down

Sources: Ramey and Cobb (JPT, 1971); Miller, Dyes and Hutchinson (AIME, 1950); SLB Oilfield Review (2024); Southwestern Petroleum Short Course (1994). The "almost twice" figure comes from my own worked example.

#PetroleumEngineering #WellTesting #ReservoirEngineering #OilAndGas #Nigeria

---

## 2. The Horner Plot: One Straight Line Reads an Oil Well

From one straight line you get three answers: permeability, skin, and reservoir pressure.

Here's a worked example (my numbers, not a real well). The well flows 500 b/d for 480 hours, then it's shut in.

Plot the shut-in pressure against log((tp + dt)/dt). Ignore the early points that bend away, because that's afterflow. Then fit the straight part.

- Slope m = 100 psi/cycle, so k = 162.6 qBmu / (mh) = 32.5 md
- Extend the line to a ratio of 1 and you get p* of about 3,500 psi
- Use p1hr = 3,232 and pwf = 2,059 psi to get skin = +8

The skin costs 0.87 x m x s, which is about 700 psi of a 1,441 psi drawdown. That's a flow efficiency of about 52%. In the ideal case, removing the damage would take the same drawdown from 500 to about 970 b/d.

The method is 75 years old. Since 1983 it has had a partner, the pressure derivative: the straight line is only real where the derivative runs flat.

Skin is +8. What would you do?
A) Acid job  B) New perforations  C) Test again, longer

Sources: Horner (1951) via G. B. Thomas (AIME, 1953); Ramey and Cobb (JPT, 1971); Gringarten (SPE 102079, 2008).

#WellTesting #PressureTransientAnalysis #PetroleumEngineering #DataScience #OilAndGas
