"""MY AI SCORED 84 PERCENT AND CAUGHT NOBODY - The Code Artist. 16:9, code along. Teacher = DEV_O's own voice.
python video.py all | stills | thumb | voice | render | mix | chapters     voice/<line>.flac = your recording, robot lines = Edge TTS"""
from kit import *
V = make_video(__file__, 'My AI Scored 84 Percent And Caught Nobody - Full Beginner ML Project', 'CODE ALONG PROJECT', 'hr_project.ipynb', 1470)
SH, SCENES, SC, stills_times = V['SH'], V['SC'], V['SC'], V['stills']
import cells
SH.description = '''Build a full beginner machine learning project with me, from an empty notebook to a saved model. My robot's AI is right 84% of the time, and it catches nobody. We find out why, and we fix it: cleaning, class balancing, the confusion matrix, precision and recall, the ROC curve, and which clue matters most.

No machine learning needed. If you can add and multiply, you're ready.

EMPTY NOTEBOOK (type along): https://colab.research.google.com/github/Olokor/python_animation/blob/main/hr-attrition-project/code_along/hr_project_empty.ipynb
FINISHED NOTEBOOK: https://colab.research.google.com/github/Olokor/python_animation/blob/main/hr-attrition-project/code_along/hr_project_finished.ipynb

LOADING CODE (paste this in your notebook first, and run it)
''' + cells.SNIPPET + '''
TIMELINE
{timeline}

DATA
IBM HR Analytics Employee Attrition & Performance (Open Database licence)
https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset
IBM made this data up. These are not real workers.

YOUR TURN: send the forest through the same steps. Does it catch more than 31? Write your answer in the comments.

#machinelearning #python #datascience #scikitlearn #codealong #classification #ai #codingforbeginners #thecodeartist'''
if __name__ == '__main__': V['main']()
