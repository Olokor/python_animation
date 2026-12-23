"""check_script.py - every number that is spoken, against the notebook. Also writes SCRIPT.md."""
import json, re, math, os
HERE = os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE)
import cells as C, script as S
N = json.load(open('nb.json')); T = {k: '\n'.join(v['text'] or [' '.join(r) for r in v['table'] or []]) for k, v in N.items() if isinstance(v, dict)}
rows = [l for l in S.TEXT.strip().split('\n') if l]; L = {}
for l in rows:
    if l[0] not in '=>':
        i, sp, t = l.split(' ', 2); assert i not in L, i; assert sp in 'DR'; L[i] = t.rstrip('~')
tn, fp, fn, tp = range(4); P, F, B, E = (N['cm_' + k] for k in ('plain', 'fair', 'best', 'final'))
import csv
W = list(csv.DictReader(open('code_along/hr.csv', encoding='utf-8-sig')))
SAT = tuple(round(100 * sum(w['Attrition'] == 'Yes' for w in W if w['JobSatisfaction'] == s) / sum(w['JobSatisfaction'] == s for w in W)) for s in '14')
sig = lambda x: 1 / (1 + math.exp(-x)); acc = lambda m: (m[tn] + m[tp]) / sum(m)
def has(k, *xs): return all(x in T[k] for x in xs)
chk = [  # (line, words that must be spoken, fact that must be true)
('a1','eighty four percent',has('lazy','0.84','caught 0')),('b6','One thousand, four hundred and seventy workers, and thirty five',has('shape','(1470, 35)')),
('b10','one thousand, two hundred and thirty three people stayed, and two hundred and thirty seven',has('count','1233','237')),('d12','Twenty three percent of the least happy people left. And eleven',SAT==(23,11)),('c3','Zero',T['missing']=='0'),
('c6','Employee count, over eighteen, and standard hours',has('same','EmployeeCount','Over18','StandardHours')),('c11','thirty one columns',has('drop','31)')),
('d9','ten percent left. With overtime, thirty one percent',has('overtime','0.10','0.31')),('e10','forty four',has('switch',', 44)')),
('f6','One thousand, one hundred and seventy six to learn from. And two hundred and ninety four in the envelope. With forty seven',has('split','1176','294','47 leavers')),
('h5','eighty eight',round(100*sig(2))==88),('h6','twelve',round(100*sig(-2))==12),('h12','eight eight',has('first','0.88')),
('i18','eighty two. And we missed one hundred and eight',P[tp]==82 and P[fn]==108),('i19','more than half',P[fn]>P[tp]),
('i20','zero point eight eight. The precision, zero point seven one. And the recall, only zero point four three',has('report','0.88','0.71','0.43')),
('j12','nine hundred and eighty six who stayed, and one hundred and ninety who left',P[tn]+P[fp]==986 and P[fn]+P[tp]==190 and round(986/190)==5),
('j14','zero point seven four',has('balance','recall    0.74')),('j16','Zero point seven four',has('balance','accuracy  0.74')),
('j18','One hundred and forty one! But there are also two hundred and fifty one',F[tp]==141 and F[fp]==251),
('k12','Eighty six percent. And we caught eleven, out of thirty eight',has('trap2','0.86','11 of 38')),
('l13','zero point eight three',round(5/6,2)==.83),('l18','Zero point eight three, and zero point eight two',has('auc','0.83','0.82')),
('m5','zero point six one. The forest, zero point eight one. And logistic regression, zero point eight two',has('race','tree 0.61','forest 0.81','logistic 0.82')),
('m10','zero point one. And the score is... zero point eight two',has('tune','C\': 0.1}','0.82')),
('n3','twenty seven. But we need five hundred and ninety',has('line','0.3 chats 590 missed 27')),('n5','one hundred and eighty six chats. But we miss eighty three',has('line','0.7 chats 186 missed 83')),
('n7','Three hundred and eighty six chats, and we miss fifty two',has('line','0.5 chats 386 missed 52')),('o4','zero point eight.',has('final','AUC 0.8')),
('o6','thirty one, out of forty seven! We missed sixteen. And there are fifty three',E==[194,53,16,31]),('o7','seventy seven',round(100*acc(E))==77),
('p7','one point eight points of accuracy, and four point two',bool(re.search(r'OverTime\s+1\.8\s+4\.2',T['remove']))),('p8b','zero point two, and one point two',bool(re.search(r'JobRole\s+0\.2\s+1\.2',T['remove']))),
('p10','zero point three',bool(re.search(r'BusinessTravel\s+-0\.3',T['remove']))),('p12','fall at all',bool(re.search(r'MonthlyIncome\s+\S+\s+-0\.\d',T['income']))),
('q2','zero point two eight. With overtime, zero point five four',has('whatif','0 0.28','1 0.54')),('r2','Zero point nine nine',has('save','0.99')),
('r5','thirty one',E[tp]==31)]
m = re.search(r'wrong: (\S+)\ncaught (\d+) of (\d+)', T['trap']); chk.append(('k1', 'Ninety seven percent! I caught two hundred and forty five leavers, out of two hundred and forty seven', m[1] == '0.97' and (m[2], m[3]) == ('245', '247')))
bad = [(i, w, ok) for i, w, ok in chk if w not in L[i] or not ok]; print('checked', len(chk), 'number lines, problems:', bad)
print('final accuracy', acc(E), '| trap', m[0].replace('\n', ' '))
used = [l[7:] for l in rows if l.startswith('> CODE ')]; assert used == [k for k, *_ in C.CELLS], set(used) ^ {k for k, *_ in C.CELLS}
words = lambda s: sum(len(L[l.split()[0]].split()) for l in rows if l[0] not in '=>' and l.split()[1] in s)
print('words D', words('D'), 'R', words('R'), 'lines', len(L), 'speech min', round((words('DR') / 2.6 + len(L) * .35) / 60, 1))
code = {k: s.strip('\n') for k, _, s, _ in C.CELLS}; o = ['# My AI Scored 84% And Caught Nobody', '', 'Code along with DEV_O and the robot. **DEV_O** lines are yours to record. The robot is a computer voice.', '',
 '## How to record', '', '1. One recording per chapter. Say the chapter number first, then leave two seconds of silence.', '2. Read only the **DEV_O** lines. Leave about one second between lines.', '3. Made a mistake? Stay quiet for two seconds and say the whole line again. The last take is used.',
 '4. Same room, same microphone, same distance for every chapter. Turn off the fan.', '5. Small changes of words are fine. Do not change a number.', '6. Save as wav or m4a: chapter01, chapter02 and so on.', '']
n = 0
for l in rows:
    if l[0] == '=': n += 1; o += ['---', '', '## Chapter %d: %s' % (n, l[2:]), '']
    elif l.startswith('> CODE'):
        k = l[7:]; o += ['*We type:*', '', '```python', code[k], '```', '']; out = N[k]['error'] or T[k]
        if out: o += ['*It prints:*', '', '```', out, '```', '']
        if N[k]['img']: o += ['*It draws:*', '', '![%s](%s)' % (k, N[k]['img']), '']
    elif l[0] == '>': o += ['*%s:* %s' % ((['On the board', 'Scene'][l.startswith('> SCENE')]), l.split(' ', 2)[2]), '']
    else: i, sp, t = l.split(' ', 2); o += ['**%s** `%s` %s' % ({'D': 'DEV_O', 'R': 'Robot'}[sp], i, t.rstrip('~')), '']
open('SCRIPT.md', 'w').write('\n'.join(o))
