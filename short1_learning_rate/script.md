# Short 1: Why My Error Exploded (learning rate)

Length about 114 seconds (preview estimate).

> ROBOT: "Help! My error went from nine to a hundred and forty seven thousand. In seven steps!"

> TEACHER: "Your learning rate is too big. Come, let's fix it on the board."

Here's a tiny model with one number to learn, called w. Its error is w minus three, squared. The best w is three, where the error is zero. The bottom of this valley.

> TEACHER: "To learn, you check the slope, and step downhill. The learning rate decides how big each step is."

> TEACHER: "Start at w equals zero. What's the slope?"

> ROBOT: "Two times, zero minus three. Minus six."

> TEACHER: "Now a small step. Learning rate zero point one. New w is w, minus learning rate times slope."

> ROBOT: "Zero, minus zero point one times minus six. Zero point six! And the error drops from nine to five point seven six."

Repeat, and w creeps toward three. The error shrinks every single step.

> TEACHER: "Now a giant learning rate. One point five."

> ROBOT: "Zero, minus one point five times minus six. Nine?! I jumped right over the valley!"

> TEACHER: "And at nine, the slope is twelve. So your next step is eighteen, backwards."

> ROBOT: "Minus nine. Error one hundred and forty four. I'm bouncing higher and higher!"

Every jump overshoots further. That's the explosion. In code, it's the same loop. Only the learning rate changes.

Too small, and learning crawls. Too big, and it explodes. So try a few values, like zero point one, zero point zero one, and zero point zero zero one. Keep the one where the error falls steadily.

> ROBOT: "Bigger steps are not always faster. Noted."

> TEACHER: "Follow for more, and watch the full lesson on The Code Artist!"

## Post text
Title: My AI's error went from 9 to 147,456 in 7 steps

Caption: The learning rate is the step size of learning. Too small crawls, too big explodes. Worked by hand, then in Python. Full lesson on The Code Artist.

Hashtags: #machinelearning #python #ai #learnpython #datascience #coding #shorts