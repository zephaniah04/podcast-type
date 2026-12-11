"""Edit plans for R02-R21."""
from plans_lib import *
from plans_reels import PL

RUNL = [dict(r, oy=1250, vclamp=False) for r in RUN]
TEST_CALF = dict(src='A', at=1222, cx=1300, cy=1800, s=.75, oy=1100, vclamp=False)
STAND_C = dict(cx=2150, cy=430, zoom=1.4)
BED_C = dict(cx=2000, cy=760, zoom=1.0)
TABLE_B = dict(src='B', at=700, cx=900, cy=2150, s=.6, oy=1500, vclamp=False)
BRIDGE_B = dict(src='B', at=760, cx=900, cy=2000, s=.6, oy=1450, vclamp=False)   # standing calf raises (consult)
BED_A = dict(src='A', at=1450, cx=2050, cy=700, s=.9)


def R02(T):
    c1 = T('Around'); n2 = T('I never ran'); h = T('When I did'); me = T("I don't want"); cv = T("We're going"); tk = T('It does take')
    return dict(accent='blue', cap=c1, ov=[
        lay(0, c1, 'z1', 'N', push=.10, shake=[T('sprinter')]), lay(c1, me, 'low', 'N'), lay(me, cv, 'z2', 'N'),
        lay(cv, tk, 'two', move=.5), lay(tk, 99, 'low', 'C')],
        fx=[big(0, c1, L('I WAS A', 112, 0, fit=520, maxH=150, anim='rise'), L('SPRINTER', 250, T('sprinter'), fit=980, maxH=320, c='blue', anim='slam'),
                L('NEVER A DISTANCE RUNNER', 1225, T('never'), fit=1000, maxH=130, box='red', anim='left')),
            fx('rows', c1, n2, y=118, title='My sprint times', tfs=90, rh=150, fs=72, rows=[dict(t='100 m', v='11 S', at=T('11'), c='blue', vfs=110), dict(t='200 m', v='25 S', at=T('25'), c='blue', vfs=110)]),
            big(n2, h, L('NEVER RAN', 130, n2 + .3, fit=760, maxH=190, anim='rise'), L('PAST 2 KM', 330, T('2k'), fit=940, maxH=300, c='red', anim='slam')),
            fx('rows', h, me, y=110, title='Before my first HYROX', tfs=72, rh=130, fs=66, rows=[
                dict(t='First HYROX', v='DAY 0', at=h + .3, c='red', vfs=96), dict(t='First 10K', v='−10 DAYS', at=T('10k'), c='blue', vfs=96), dict(t='First 5K', v='−15 DAYS', at=T('5k'), c='blue', vfs=96)]),
            big(me, cv, L('"RUNNER"', 130, T('call myself a runner'), fit=760, maxH=260, anim='slam', strike=T('started running'), dim=.5), L('SPRINTER', 380, T('a sprinter'), fit=760, maxH=190, c='cream', box='blue', anim='stamp')),
            big(cv, tk, L('SPRINTER', 120, cv + .1, fit=700, maxH=200, c='blue', anim='left'), L('→ RUNNER', 330, T('to a runner'), fit=800, maxH=230, c='cream', anim='slam')),
            fx('meter', tk + .1, T("When we're"), y=140, title='TAKES', **{'from': .05, 'to': .85}, at=T('many years'), d=2.0, c='blue', endLabel='YEARS', endAt=T('athlete')),
            big(T("When we're"), 99, L('CUT CORNERS', 130, T('cut corners'), fit=980, maxH=260, c='red', anim='slam'), L('IT CATCHES UP', 400, T('catches'), fit=860, maxH=180, anim='rise'))],
        sfx=[('whoosh', 0), ('boom', T('sprinter')), ('whoosh', T('never')), ('pop', T('11')), ('pop', T('25')), ('hit', T('2k')), ('pop', h + .3), ('pop', T('10k')), ('pop', T('5k')),
             ('hit', T('started running')), ('whoosh', cv), ('boom', T('to a runner')), ('ding', T('athlete')), ('boom', T('cut corners'))])


def R03(T):
    p = T('I was running'); s = T('Surprisingly'); c = T('Even though'); r = T("If you're redlining"); e = T('So we need')
    return dict(accent='red', cap=p, ov=[
        lay(0, p, 'z1', 'N', push=.10, shake=[T('14')]), lay(p, c, 'low', 'N'), lay(c, r, 'z1', 'C', push=.08),
        br(r, e, **RUN[0]), br(e, 99, **RUNL[3])],
        fx=[big(0, p, L('FIRST 21K', 112, 0, fit=980, maxH=330, c='red', anim='slam'), L('LONGEST RUN: 14K', 1225, T('14'), fit=1000, maxH=170, box='red', anim='left')),
            fx('rows', p, s, y=118, title='Half Ironman run', tfs=84, rh=150, fs=70, rows=[dict(t='Plan', v='6:00 /KM', at=T('pace of 6'), c='blue', vfs=100), dict(t='Reality', v='7:00 /KM', at=T('7-minute'), c='red', vfs=100)]),
            fx('muscle', s, c, y=110, h=780, title='Cramps, in order', hi=[dict(m='ham', at=T('hamstring'), label='1. Hamstrings', c='red'), dict(m='quad', at=T('quads'), label='2. Quads', c='red'), dict(m='calf', at=T('calves'), label='3. Calves', c='red')]),
            big(c, r, L('RUN FAST', 140, c + .1, fit=760, maxH=230, anim='rise'), L("WON'T LAST", 380, T("won't last"), fit=900, maxH=260, c='red', anim='slam')),
            big(r, e, L('REDLINING?', 150, T('redlining'), fit=900, maxH=260, c='red', anim='glitch'), L('WALKING BY THE END', 1150, T('walking'), fit=900, maxH=150, box='red', anim='stamp')),
            fx('rows', e, 99, y=110, title='Even it out', tfs=84, rh=140, fs=66, rows=[dict(t='First run', v='EASY', at=T('first one'), c='blue', vfs=96), dict(t='Last run', v='STILL RUNNING', at=T('last one'), c='blue', vfs=76), dict(t='Bonus', v='PASSING PEOPLE', at=T('passing'), c='red', vfs=76)])],
        sfx=[('boom', 0), ('hit', T('14')), ('pop', T('pace of 6')), ('hit', T('7-minute')), ('pop', T('hamstring')), ('pop', T('quads')), ('hit', T('calves')), ('boom', T("won't last")),
             ('glitch', T('redlining')), ('hit', T('walking')), ('pop', T('first one')), ('pop', T('last one')), ('ding', T('passing'))])


def R04(T):
    q = T('Last week'); w = T('When I started'); g = T('I felt'); c = T('Sometimes the hip'); e = T('Every time'); f = T('Strengthening')
    return dict(accent='red', cap=q, ov=[
        lay(0, q, 'z1', 'N', push=.10, shake=[T('five-minute')]), lay(q, w, 'z2', 'N', shake=[T('quit')]), lay(w, c, 'low', 'N'), lay(c, e, 'low', 'C'),
        br(e, f, **RUN[2]), lay(f, 99, 'w', 'C')],
        fx=[big(0, q, L('GOAL: 1:25', 112, 0, fit=980, maxH=300, c='blue', anim='slam'), L('5:00 /KM', 1225, T('five-minute'), fit=900, maxH=230, box='blue', anim='left')),
            big(q, w, L('I QUIT', 120, T('quit'), fit=860, maxH=330, c='red', anim='glitch'), L('A WORKOUT', 400, T('workout'), fit=640, maxH=150, anim='rise')),
            fx('rows', w, g, y=118, title='The session', tfs=90, rh=140, fs=70, rows=[dict(t='400 m', v='4:10 /KM', at=T('4:10'), c='red', vfs=96), dict(t='200 m', v='REST', at=T('200 m'), c='blue', vfs=96), dict(t='Sets done', v='3', at=T('three sets'), c='red', vfs=110)]),
            fx('muscle', g, e, y=110, h=780, title='What I felt', hi=[dict(m='glute', at=T('glutes'), label='Glutes', sub='felt weak', c='red'), dict(m='lowback', at=T('lower back'), label='Lower back', sub='started hurting', c='red'),
                                                                 dict(m='hipflex', at=T('hip flexors'), label='Hip flexors', sub='tight, glutes switch off', c='blue')]),
            fx('pill', T('hip goes'), T('lateral motion'), t='HIP DROPS SIDEWAYS', y=1180, c='red'),
            big(T('lateral motion'), f, L('UNCONTROLLED', 140, T('lateral motion'), fit=900, maxH=200, anim='left'), L('→ BACK PAIN', 360, T('your back'), fit=900, maxH=250, c='red', anim='slam')),
            big(f, 99, L('FIX', 120, f, fit=300, maxH=170, c='blue', anim='rise'), L('LATERAL HIP STRENGTH', 300, T('lateral plane'), fit=1000, maxH=170, c='cream', box='blue', anim='stamp'))],
        sfx=[('boom', 0), ('whoosh', T('five-minute')), ('glitch', T('quit')), ('pop', T('4:10')), ('pop', T('200 m')), ('hit', T('three sets')), ('whoosh', g), ('pop', T('glutes')), ('hit', T('lower back')),
             ('pop', T('hip flexors')), ('whoosh', e), ('hit', T('hip goes')), ('boom', T('your back')), ('ding', T('lateral plane'))])


def R05(T):
    w = T('When people'); t = T('That can get'); o = T('As kind')
    return dict(accent='blue', cap=w, ov=[lay(0, w, 'z1', 'N', push=.12), lay(w, t, 'low', 'C'), br(t, o, **RUNL[1]), lay(o, 99, 'low', 'C', **BED_C)],
        fx=[big(0, w + .2, L('9 TO 5', 112, 0, fit=820, maxH=360, c='blue', anim='slam'), L('DESK JOB', 1225, T('five'), fit=800, maxH=220, box='blue', anim='left')),
            fx('ring', w, T('Working on'), y=120, n=7, at=T('seven'), d=.7, unit='HOURS SITTING', size=520, c='red', label='HITS YOUR POSTURE', lat=T('posture'), lc='red'),
            big(T('Working on'), t, L('MOVE BETTER', 160, T('move better'), fit=980, maxH=280, c='blue', anim='letters')),
            fx('muscle', t, o, y=110, h=780, title='Tight hip flexors', hi=[dict(m='hipflex', at=T('sitting job'), label='From sitting', c='red'), dict(m='hipflex', at=T('from training'), label='From training', sub='biking + running', c='blue')]),
            fx('rows', o, 99, y=110, title='Office body', tfs=84, rh=140, fs=64, rows=[dict(t='Tight upper back', at=T('quite tight'), c='red'), dict(t='Arms + legs work opposite', at=T('oppositely'), c='blue', fs=56),
                                                                               dict(t='Shoulder mobility', v='!', at=T('shoulder girdle'), c='red', vfs=110)])],
        sfx=[('boom', 0), ('whoosh', T('five')), ('count', T('seven') - .5, .6), ('boom', T('seven') + .2), ('hit', T('posture')), ('pop', T('move better')), ('whoosh', t), ('pop', T('sitting job')),
             ('pop', T('from training')), ('whoosh', o), ('pop', T('quite tight')), ('pop', T('oppositely')), ('ding', T('shoulder girdle'))])


def R06(T):
    l = T('Lately'); c = T('We push'); th = T('tissues heal'); lb = T('Being limbered'); b = T('Sometimes we just')
    return dict(accent='red', cap=l, ov=[lay(0, l, 'z1', 'N', push=.12, shake=[T('good')]), lay(l, c, 'low', 'N'), lay(c, th, 'low', 'C'), lay(th, lb, 'z1', 'C', push=.06), lay(lb, b, 'low', 'C')],
        fx=[big(0, l, L('MY RECOVERY', 112, 0, fit=980, maxH=260, anim='left'), L('NOT GOOD', 1225, T('been'), fit=800, maxH=230, box='red', anim='stamp')),
            fx('rows', l, c, y=110, title='My recovery', tfs=84, rh=124, fs=64, rows=[dict(t='Massage', v='✗', at=T('massages'), c='red', vfs=96), dict(t='Mobility', v='✗', at=T('proper mobility'), c='red', vfs=96),
                                                                               dict(t='Dynamic stretch', v='✓', at=T('dynamic'), c='blue', vfs=96), dict(t='Cool-down', v='✗', at=T('No cool-down'), c='red', vfs=96)]),
            fx('rows', c, th, y=110, title='What happens', tfs=84, rh=140, fs=66, rows=[dict(t='Training', v='LOOSE', at=T('keep going'), c='blue', vfs=88), dict(t='Sit / sleep', v='HEALING', at=T('go sit'), c='mute', vfs=88)]),
            big(th, lb, L('TISSUES HEAL', 120, th, fit=980, maxH=240, anim='letters'), L('WITH TENSION', 340, T('with tension'), fit=900, maxH=230, c='red', anim='slam'),
                L('TIGHTER → CRAMPS', 1225, T('cramping'), fit=900, maxH=170, box='red', anim='left')),
            fx('rows', lb, b, y=118, title='Stay limbered', tfs=84, rh=140, fs=70, rows=[dict(t='Before bed', v='STRETCH', at=T('before bed'), c='blue', vfs=88), dict(t='After workout', v='STRETCH', at=T('after workout'), c='blue', vfs=88)]),
            fx('pill', b + .2, 99, t='MUSCLE TENSION', y=170, c='red'), big(T('Sometimes that'), 99, L('= CRAMPS', 360, T('cramping too'), fit=700, maxH=250, c='red', anim='slam'))],
        sfx=[('whoosh', 0), ('hit', T('been')), ('pop', T('massages')), ('pop', T('proper mobility')), ('pop', T('dynamic')), ('hit', T('No cool-down')), ('pop', T('keep going')), ('pop', T('go sit')),
             ('whoosh', th), ('boom', T('with tension')), ('hit', T('cramping')), ('pop', T('before bed')), ('pop', T('after workout')), ('hit', b + .2), ('boom', T('cramping too'))])


def R07(T):
    r = T('Runners have'); f = T("Runners aren't"); ty = T('Typical'); th = T('These are')
    return dict(accent='blue', cap=r, ov=[lay(0, r, 'z1', 'C', push=.10), lay(r, f, 'low', 'C'), lay(f, ty, 'z2', 'C'), lay(ty, th, 'low', 'C'), lay(th, 99, 'w', 'C')],
        fx=[big(0, r, L('STIFF', 112, T('stiff'), fit=600, maxH=300, c='red', anim='slam'), L('OR FLEXIBLE?', 1225, T('flexible'), fit=900, maxH=200, box='blue', anim='left')),
            fx('meter', r, f, y=140, title='TIGHTNESS', **{'from': .15, 'to': .65}, at=T('tightness'), d=1.2, c='blue', endLabel='SPRINGY', endAt=T('springy')),
            big(f, ty, L('NOT FLOPPY', 120, T('floppy'), fit=900, maxH=300, anim='slam'), L('STIFFNESS = SPEED', 1225, T('propulsion'), fit=1000, maxH=160, box='blue', anim='left')),
            fx('meter', ty, th, y=140, title='FLEXIBILITY', **{'from': .9, 'to': .5}, at=T('super flexible'), d=1.0, c='blue', endLabel='JUST RIGHT', endAt=T('just-right')),
            big(th, 99, L('SMALL FIXES', 140, T('slightly'), fit=900, maxH=230, anim='rise'), L('MORE EFFICIENT', 360, T('efficiently'), fit=980, maxH=230, c='blue', anim='slam'))],
        sfx=[('boom', T('stiff')), ('whoosh', T('flexible')), ('pop', T('tightness')), ('ding', T('springy')), ('boom', T('floppy')), ('hit', T('propulsion')), ('pop', T('super flexible')), ('ding', T('just-right')), ('boom', T('efficiently'))])


def R08(T):
    f = T('In terms'); c = T("When you're pushing"); cr = T('With cramping')
    return dict(accent='red', cap=f, ov=[lay(0, f, 'z1', 'N', push=.10, shake=[T('lacking')]), lay(f, c, 'low', 'N'), lay(c, cr, 'low', 'C'), lay(cr, 99, 'z1', 'C', push=.06)],
        fx=[big(0, f, L('MY DIET', 112, 0, fit=700, maxH=220, anim='rise'), L('IS LACKING', 320, T('lacking'), fit=900, maxH=240, c='red', anim='slam'), L('2 MEALS, NOT 3', 1225, T('three dense'), fit=900, maxH=200, box='red', anim='stamp')),
            fx('rows', f, c, y=110, title='Me right now', tfs=84, rh=140, fs=64, rows=[dict(t='Water', v='2.5–3 L', at=T('liters'), c='blue', vfs=88), dict(t='Nutrition', v='NOT ENOUGH', at=T('not up'), c='red', vfs=76),
                                                                                dict(t='Training load', v='HIGH', at=T('amount of training'), c='red', vfs=88)]),
            fx('rows', c, cr, y=110, title='Fuel the work', tfs=84, rh=140, fs=64, rows=[dict(t='Carbs', v='ENDURANCE', at=T('carbohydrate'), c='blue', vfs=80), dict(t='Protein', v='REPAIR', at=T('protein'), c='blue', vfs=80),
                                                                                 dict(t='Push hard?', v='FUEL MORE', at=T('fuel your'), c='red', vfs=80)]),
            big(cr, 99, L('CRAMPS?', 120, T('cramping'), fit=700, maxH=230, anim='slam'), L('ELECTROLYTES', 340, T('electrolytes'), fit=900, maxH=200, c='blue', anim='left'), L('HOT RACES', 1225, T('warm places'), fit=700, maxH=200, box='red', anim='stamp'))],
        sfx=[('whoosh', 0), ('boom', T('lacking')), ('hit', T('three dense')), ('pop', T('liters')), ('pop', T('not up')), ('hit', T('amount of training')), ('pop', T('carbohydrate')), ('pop', T('protein')),
             ('hit', T('fuel your')), ('boom', T('cramping')), ('pop', T('electrolytes')), ('hit', T('warm places'))])


def R09(T):
    o = T('This one'); l = T('I want to'); wo = T('The material'); cl = T('A classic')
    return dict(accent='red', cap=o, ov=[lay(0, o, 'two'), lay(l, wo, 'low'), lay(wo, cl, 'z1', 'N', push=.05), lay(cl, 99, 'low', 'C')],
        fx=[big(0, o, L('2 SHOES', 112, 0, fit=760, maxH=330, anim='slam'), L('BOUGHT YESTERDAY', 1225, T('bought'), fit=1000, maxH=170, box='red', anim='left')),
            big(o, l, L('FOR HYROX', 140, T('HYROX'), fit=900, maxH=260, c='red', anim='slam')),
            fx('toggle', l, wo, y=130, h=380, a='LONG<br>RUNS', b='SLED<br>PUSH', flips=[T('long runs'), T('sled')]),
            big(wo, cl, L('WORN OUT', 120, T('worn'), fit=900, maxH=280, c='red', anim='glitch'), L('INWARD TILT', 380, T('inward'), fit=800, maxH=190, anim='left'), L("IT'S TIME", 1225, T("it's time"), fit=700, maxH=220, box='red', anim='stamp')),
            fx('rows', cl, 99, y=118, title='Pick for the job', tfs=84, rh=150, fs=72, rows=[dict(t='Running', v='CUSHION', at=T('classic') + .3, c='blue', vfs=92), dict(t='HYROX', v='STIFFNESS', at=T('stiffness'), c='red', vfs=92)])],
        sfx=[('boom', 0), ('whoosh', T('bought')), ('hit', T('HYROX')), ('whoosh', l), ('click', T('long runs')), ('click', T('sled')), ('glitch', T('worn')), ('whoosh', T('inward')), ('hit', T("it's time")),
             ('pop', T('classic') + .3), ('hit', T('stiffness'))])


def R10(T):
    y = T('You definitely'); hm = T('How many'); e = T('Shoes are'); u = T('I used')
    return dict(accent='red', cap=T('and we see'), ov=[lay(0, y, 'z0', 'C', push=.10), lay(y, hm, 'low', 'C'), lay(hm, u, 'low'), lay(u, 99, 'm', 'N')],
        fx=[big(0, T('and we see'), L('CHECK YOUR', 112, 0, fit=700, maxH=170, anim='rise'), L('SHOE WEAR', 260, T('wear'), fit=980, maxH=300, c='red', anim='slam')),
            fx('rows', y, hm, y=118, title='Replace when', tfs=90, rh=140, fs=70, rows=[dict(t='Material breaks down', at=T('break down'), c='red', fs=60), dict(t='Holes', at=T('holes'), c='red'), dict(t='Worn sole', at=T('bottom'), c='red')]),
            fx('ring', hm, e, y=120, n=700, at=T('six or seven'), d=.9, unit='KM ON THESE', size=520, c='red', label="IT'S TIME", lat=T('probably time'), lc='red'),
            big(e, u, L('SHOES ARE', 140, e, fit=700, maxH=170, anim='rise'), L('EXPENSIVE', 300, T('expensive'), fit=900, maxH=250, c='blue', anim='slam')),
            big(u, 99, L('EVERY 6 MONTHS', 130, T('every six'), fit=980, maxH=240, c='blue', anim='slam'), L('MY TIME NOW', 380, T('my time'), fit=800, maxH=200, c='cream', box='red', anim='stamp'))],
        sfx=[('whoosh', 0), ('boom', T('wear')), ('pop', T('break down')), ('pop', T('holes')), ('hit', T('bottom')), ('count', T('six or seven') - .1, .9), ('boom', T('six or seven') + .8), ('hit', T('probably time')),
             ('pop', T('expensive')), ('boom', T('every six')), ('hit', T('my time'))])


def R11(T):
    o = T('One second'); p = T('You might'); ch = T('The calf'); s3 = T('Three sets'); w = T('When I was')
    return dict(accent='blue', cap=o, ov=[lay(0, s3, 'low', 'C', **STAND_C), br(s3, w, **TEST_CALF), lay(w, 99, 'm', 'N')],
        fx=[big(0, o, L('CAN YOU DO', 112, 0, fit=760, maxH=170, anim='rise')), fx('ring', 0, o, y=300, n=30, at=.2, d=1.4, unit='CALF RAISES', size=520, c='blue', label='IN 1 MINUTE', lat=T('minute')),
            big(o, p, L('1 SEC UP', 130, o, fit=720, maxH=230, c='blue', anim='left'), L('1 SEC DOWN', 380, T('one second', 2), fit=720, maxH=230, c='red', anim='right')),
            fx('toggle', p, ch, y=130, h=380, a='POWER', b='ENDURANCE', flips=[T('endurance yet')]),
            fx('muscle', ch, s3, y=110, h=780, title='One chain', hi=[dict(m='calf', at=ch, label='Calf', c='blue'), dict(m='ham', at=T('hamstring'), label='Hamstring', c='blue'), dict(m='glute', at=T('glutes'), label='Glutes', c='blue')]),
            fx('rows', s3, w, y=110, title='The prescription', tfs=84, rh=140, fs=66, rows=[dict(t='Sets × reps', v='3 × 30', at=s3, c='blue', vfs=96), dict(t='Heavy weight', v='NOT THIS', at=T('heavy'), c='red', vfs=76),
                                                                                    dict(t='Start', v='1 SET', at=T('Start with'), c='blue', vfs=96), dict(t='Build to', v='3 SETS', at=T('build up'), c='blue', vfs=96)]),
            big(w, 99, L('NO WIGGLING', 130, T('wiggling'), fit=980, maxH=260, c='red', anim='glitch'), L('UP. DOWN. PRECISE.', 380, T('precise'), fit=900, maxH=170, c='blue', anim='letters'))],
        sfx=[('count', .2, 1.4), ('boom', 1.6), ('pop', T('minute')), ('whoosh', o), ('whoosh', T('one second', 2)), ('click', T('endurance yet')), ('pop', ch), ('pop', T('hamstring')), ('pop', T('glutes')),
             ('pop', s3), ('hit', T('heavy')), ('pop', T('Start with')), ('ding', T('build up')), ('glitch', T('wiggling')), ('hit', T('precise'))])


def R12(T):
    so = T('So when'); hv = T('Having'); sp = T('For you'); on = T("One thing's")
    return dict(accent='blue', cap=so, ov=[lay(0, so, 'w', 'C', push=.10), lay(so, sp, 'low', 'C'), lay(sp, 99, 'w', 'C')],
        fx=[big(0, so, L('POWER', 112, T('power'), fit=700, maxH=300, c='red', anim='slam'), L('≠ STABILITY', 360, T('stability'), fit=900, maxH=230, c='blue', anim='slam')),
            fx('toggle', so, hv, y=130, h=380, a='POWER', b='STABILITY', flips=[T('stability', 2)]),
            fx('rows', hv, sp, y=118, title='Not the same', tfs=90, rh=150, fs=66, rows=[dict(t='Bridge hold', v='10 SEC', at=T('10 seconds'), c='blue', vfs=96), dict(t='Heavy hip thrust', v='POWER', at=T('hip thruster'), c='red', vfs=96)]),
            big(sp, on, L('SPRINTER?', 130, T('sprinter'), fit=700, maxH=200, anim='rise'), L('1000s OF STEPS', 330, T('thousands'), fit=980, maxH=220, c='blue', anim='slam'), L('NOT ALL POWER', 1225, T('not all about'), fit=900, maxH=170, box='red', anim='stamp')),
            big(on, 99, L('DOING IT', 130, on, fit=700, maxH=230, anim='rise'), L('≠ HOLDING IT', 360, T('hold up'), fit=900, maxH=230, c='blue', anim='slam'))],
        sfx=[('boom', T('power')), ('boom', T('stability')), ('click', T('stability', 2)), ('pop', T('10 seconds')), ('hit', T('hip thruster')), ('whoosh', sp), ('boom', T('thousands')), ('hit', T('not all about')), ('boom', T('hold up'))])


def R13(T):
    st = T("That's the stability"); y = T("You're a strong"); fe = T('Feel this'); fo = T('Focus on')
    return dict(accent='blue', cap=st, ov=[lay(0, st, 'w', 'C', push=.10), lay(st, y, 'low', 'C'), lay(y, fe, 'w', 'C'), lay(fo, 99, 'low', 'C')],
        fx=[big(0, st, L('SMALL MUSCLE', 112, 0, fit=980, maxH=230, anim='left'), L('BIG JOB', 330, T('does a lot'), fit=800, maxH=290, c='blue', anim='slam')),
            fx('muscle', st, y, y=110, h=780, title='Glute medius', hi=[dict(m='gmed', at=st + .2, label='Hip stability', c='blue'), dict(m='itb', at=T('IT band'), label='IT band, knee pain', c='red'),
                                                                     dict(m='calf', at=T('overwork'), label='Calf overworks', c='red')]),
            big(y, fe, L('STRONG PERSON', 130, y, fit=900, maxH=200, anim='rise'), L('COMMON WEAKNESS', 1225, T('common'), fit=980, maxH=170, box='red', anim='stamp')),
            fx('pill', T('glute medius'), fo, t='GLUTE MEDIUS', y=170, c='blue'),
            fx('ring', fo, 99, y=120, n=6, **{'from': 0}, at=T('four to six'), d=.8, unit='WEEKS', size=520, c='blue', label='REBUILD IT', lat=T('rebuild'), lc='blue')],
        sfx=[('whoosh', 0), ('boom', T('does a lot')), ('pop', st + .2), ('hit', T('IT band')), ('hit', T('overwork')), ('whoosh', y), ('hit', T('common')), ('pop', T('glute medius')), ('count', T('four to six'), .8), ('ding', T('rebuild'))])


def R14(T):
    s = T('We want to see'); ft = T('The foot'); ln = T('From the side'); i = T("I don't see")
    return dict(accent='blue', cap=T('because'), ov=[br(0, s, **RUNL[0]), br(s, ft, **RUNL[2]), br(ft, ln, **dict(FEET[0], oy=1250, vclamp=False)), br(ln, i, **RUNL[4]), lay(i, 99, 'w', 'C')],
        fx=[big(0, T('because'), L('WHAT A PHYSIO', 112, 0, fit=980, maxH=200, anim='left'), L('WATCHES', 300, .25, fit=800, maxH=260, c='blue', anim='slam')),
            fx('rows', T('because'), i, y=100, title='Run check', tfs=70, rh=92, fs=54, rows=[dict(t='Hair bounce', v='LOW', at=T('bounce'), c='blue', vfs=70), dict(t='Shoulders', v='LEVEL', at=T('shoulders'), c='blue', vfs=70),
                dict(t='Elbows', v='BACK', at=T('elbow'), c='blue', vfs=70), dict(t='Foot', v='ROLLS IN', at=T('rolls in'), c='red', vfs=70), dict(t='Lean', v='✓', at=T('lean'), c='blue', vfs=80), dict(t='Hands', v='CHEST→HIP', at=T('hands'), c='blue', vfs=64)]),
            big(i, 99, L('NOTHING CRAZY', 130, T('crazy'), fit=980, maxH=230, anim='slam'), L('EFFICIENT STYLE', 360, T('efficient'), fit=980, maxH=210, c='blue', anim='letters'))],
        sfx=[('whoosh', 0), ('boom', .25), ('pop', T('bounce')), ('pop', T('shoulders')), ('pop', T('elbow')), ('hit', T('rolls in')), ('pop', T('lean')), ('pop', T('hands')), ('boom', T('crazy')), ('ding', T('efficient'))])


def R15(T):
    th = T("That's why"); i = T('If your'); n = T('That could')
    return dict(accent='red', cap=0, ov=[br(0, th, **dict(FEET[1], oy=1150, vclamp=False)), lay(th, n, 'low', 'C'), br(n, 99, **RUNL[5])],
        fx=[big(0, th, L('SOFT SHOES', 112, 0, fit=900, maxH=300, anim='slam'), L('COLLAPSE', 380, T('collapsing'), fit=800, maxH=230, c='red', anim='glitch')),
            fx('toggle', th, i, y=130, h=380, a='FEELS<br>NICE', b='NO FORCE<br>BACK', flips=[T('transmitting')]),
            fx('muscle', i, n, y=110, h=780, title='Extra stress', hi=[dict(m='calf', at=T('calf'), label='Calf', c='red'), dict(m='soleus', at=T('ankle'), label='Ankle', c='red')]),
            fx('pill', T('rolling in'), T('calf') - .1, t='FOOT ROLLS IN', y=880, c='red'),
            big(n, 99, L('= CRAMPS?', 130, T('cramping'), fit=700, maxH=240, c='red', anim='slam'), L("IT'S NOT THE SHOE", 380, T('not about'), fit=1000, maxH=180, anim='left', until=T('strengthen') - .1),
                L('STRENGTHEN', 380, T('strengthen'), fit=900, maxH=230, c='cream', box='blue', anim='stamp'))],
        sfx=[('boom', 0), ('glitch', T('collapsing')), ('whoosh', th), ('click', T('transmitting')), ('whoosh', i), ('pop', T('rolling in')), ('hit', T('calf')), ('hit', T('ankle')), ('boom', T('cramping')), ('whoosh', T('not about')), ('boom', T('strengthen'))])


def R16(T):
    t2 = T("There's two"); so = T('So it might'); it = T('It also')
    return dict(accent='red', cap=T('So I never'), ov=[lay(0, t2, 'm', 'N', push=.10, shake=[T('pain')]), lay(t2, so, 'low', 'C'), lay(so, it, 'w', 'C'), lay(it, 99, 'low', 'C')],
        fx=[big(0, T('So I never'), L('RUNNING FASTER', 112, 0, fit=980, maxH=200, anim='left'), L('= SHIN PAIN', 300, T('pain'), fit=900, maxH=260, c='red', anim='slam')),
            fx('muscle', t2, so, y=110, h=780, title='Two calf muscles', hi=[dict(m='calf', at=T('gastrocnemius'), label='Gastrocnemius', sub='power', c='red', fs=52), dict(m='soleus', at=T('soleus'), label='Soleus', sub='stabilizes the ankle', c='blue')]),
            big(so, it, L('BUILD THE SOLEUS', 130, T('that soleus'), fit=980, maxH=220, c='blue', anim='slam'), L('+ CALF ENDURANCE', 360, T('endurance'), fit=900, maxH=170, anim='rise')),
            fx('rows', it, 99, y=118, title='Release it', tfs=90, rh=140, fs=70, rows=[dict(t='Rolling', at=T('Rolling'), c='blue'), dict(t='Massage', at=T('massaging'), c='blue'), dict(t='Cramp risk', v='↓', at=T('cramp'), c='red', vfs=110)])],
        sfx=[('whoosh', 0), ('boom', T('pain')), ('whoosh', t2), ('pop', T('gastrocnemius')), ('ding', T('soleus')), ('boom', T('that soleus')), ('pop', T('Rolling')), ('pop', T('massaging')), ('hit', T('cramp'))])


def R17(T):
    d = T('Do you do'); w = T("What's happening"); e = T("It's endurance"); th = T("That's the"); hy = T('HYROX')
    return dict(accent='blue', cap=T('Absolutely'), ov=[br(0, d, **RUNL[1]), br(d, w, **RUNL[3]), br(w, e, **TABLE_B), br(e, hy, **BRIDGE_B), br(hy, 99, **dict(BED_A, at=1480, oy=1330, vclamp=False))],
        fx=[big(0, T('Absolutely'), L('YOUR CORE', 112, T('core'), fit=900, maxH=280, anim='slam'), L('& YOUR RUN?', 380, T('as well'), fit=800, maxH=200, c='blue', anim='rise')),
            big(d, w, L('PLANKING?', 130, T('planking'), fit=860, maxH=250, anim='slam'), L('NOT REALLY', 380, T('Not really'), fit=700, maxH=200, c='cream', box='red', anim='stamp')),
            fx('muscle', w, e, y=200, h=900, title='Everything moves around it', hi=[dict(m='core', at=T('core', 2), label='Core', c='blue'), dict(m='lowback', at=T('back pain'), label='Weak = back pain', c='red')]),
            fx('ring', e, th, y=230, n=30, at=T('30 second'), d=1.0, unit='SEC PLANK', size=620, c='blue', label='+ SIDE PLANK', lat=T('side plank'), lc='blue'),
            fx('toggle', th, hy, y=300, h=380, a='ENDURANCE', b='POWER', flips=[T('than the'), T('endurance', 3)]),
            big(hy, 99, L('HYROX NEEDS', 120, hy, fit=900, maxH=220, anim='rise'), L('POWER + ENDURANCE', 340, T('also need'), fit=1000, maxH=190, c='blue', anim='slam'))],
        sfx=[('boom', T('core')), ('whoosh', d), ('boom', T('planking')), ('hit', T('Not really')), ('whoosh', w), ('pop', T('core', 2)), ('hit', T('back pain')), ('count', T('30 second'), 1.0), ('ding', T('side plank')),
             ('click', T('than the')), ('click', T('endurance', 3)), ('boom', T('also need'))])


def R18(T):
    b = T('Because you'); t = T("I'm a little"); m = T('Most people'); i = T('If you'); al = T("it's always")
    return dict(accent='red', cap=b, ov=[lay(0, b, 'w', 'N', push=.10), lay(t, m, 'low', 'N'), lay(m, al, 'w', 'C'), br(al, 99, **RUN[4])],
        fx=[big(0, b, L('PHYSIO EXERCISES?', 112, 0, fit=1000, maxH=200, anim='left'), L('I NEVER DO THEM', 330, T('never'), fit=900, maxH=230, c='red', anim='slam')),
            fx('rows', t, m, y=118, title='My excuses', tfs=90, rh=140, fs=66, rows=[dict(t='No time', at=T('time-constrained'), c='red'), dict(t='Tired after training', at=T('tired'), c='red', fs=60), dict(t='Should I even?', v='?', at=T('should'), c='red', vfs=110)]),
            big(m, i, L('MOST START', 130, m, fit=760, maxH=200, anim='rise'), L('AFTER AN INJURY', 340, T('injuries'), fit=980, maxH=210, c='red', anim='slam')),
            big(i, al, L('CRAMPS', 130, T('having cramps'), fit=700, maxH=260, anim='slam'), L('= A WARNING SIGN?', 380, T('sign'), fit=980, maxH=200, c='red', anim='left')),
            big(al, 99, L('ALL THAT TRAINING', 130, al, fit=980, maxH=190, anim='rise'), L('INJURED', 330, T('injured'), fit=800, maxH=300, c='red', anim='glitch'))],
        sfx=[('whoosh', 0), ('boom', T('never')), ('pop', T('time-constrained')), ('pop', T('tired')), ('hit', T('should')), ('boom', T('injuries')), ('boom', T('having cramps')), ('hit', T('sign')), ('whoosh', al), ('glitch', T('injured'))])


def R19(T):
    b = T('The body'); r = T('The resistant'); th = T("They don't"); sx = T("They're six")
    return dict(accent='blue', cap=b, ov=[lay(0, b, 'w', 'C', push=.10), lay(b, th, 'low', 'C'), lay(th, sx, 'w', 'C'), lay(sx, 99, 'm', 'N')],
        fx=[big(0, b, L('TRAINING WHEELS', 112, 0, fit=1000, maxH=230, anim='left'), L('FOR YOUR GLUTES', 320, T('glutes'), fit=900, maxH=200, c='blue', anim='slam')),
            fx('muscle', b, r, y=110, h=780, title='Who does the work?', hi=[dict(m='hipflex', at=T('hip flexors'), label='Hip flexors', sub='take over', c='red'), dict(m='lowback', at=T('your back'), label='Back', sub='takes over', c='red'),
                                                                          dict(m='glute', at=T('glutes are'), label='Glutes', sub='should do it', c='blue')]),
            fx('rows', r, th, y=118, title='Banded bridge', tfs=90, rh=140, fs=70, rows=[dict(t='Hold', v='10 SEC', at=T('10 seconds'), c='blue', vfs=96), dict(t='Reps', v='10', at=T('10 reps'), c='blue', vfs=110),
                                                                                dict(t='Feel', v='GLUTES', at=T('buttock'), c='blue', vfs=96)]),
            big(th, sx, L('WARM-UP', 130, T('warm-up'), fit=760, maxH=240, c='blue', anim='slam'), L('OR COOL-DOWN', 360, T('cool-down'), fit=860, maxH=200, anim='rise')),
            big(sx, 99, L('$6', 110, T('six bucks'), fit=420, maxH=380, c='blue', anim='slam'), L('BLUE BAND', 460, T('blue'), fit=620, maxH=170, c='cream', box='blue', anim='stamp'))],
        sfx=[('whoosh', 0), ('boom', T('glutes')), ('pop', T('hip flexors')), ('pop', T('your back')), ('ding', T('glutes are')), ('pop', T('10 seconds')), ('pop', T('10 reps')), ('hit', T('buttock')),
             ('boom', T('warm-up')), ('whoosh', T('cool-down')), ('boom', T('six bucks')), ('hit', T('blue'))])


def R20(T):
    s = T('These exercises'); so = T('So some'); j = T('I just came'); tr = T('Try these')
    return dict(accent='red', cap=0, ov=[lay(0, s, 'm', 'N', push=.10), lay(s, so, 'w', 'N'), lay(so, j, 'low', 'N'), lay(j, tr, 'm', 'N'), lay(tr, 99, 'low', 'N')],
        fx=[big(0, s, L('2 WEEKS OUT', 112, 0, fit=980, maxH=290, c='red', anim='slam'), L('FROM HYROX', 400, .5, fit=700, maxH=170, anim='rise')),
            big(s, so, L('START NOW', 130, T('start now'), fit=900, maxH=260, c='blue', anim='slam'), L("BUT DON'T EXPECT MIRACLES", 380, T('hard to change'), fit=980, maxH=130, box='red', anim='left')),
            fx('rows', so, j, y=118, title='Race week', tfs=90, rh=140, fs=62, rows=[dict(t='Massage day before', v='✗', at=T('day before'), c='red', vfs=96),
                                                                                  dict(t='Anything new', v='✗', at=T('something different'), c='red', vfs=96), dict(t='Massage', v='DAYS BEFORE', at=T('few days'), c='blue', vfs=70)]),
            big(j, tr, L('REAL GOAL', 130, T('major goal'), fit=760, maxH=200, anim='rise'), L('IRONMAN', 340, T('Ironman'), fit=860, maxH=290, c='blue', anim='slam')),
            fx('ring', tr, T('If you'), y=120, n=2, at=T('two weeks', 2), d=.6, unit='WEEKS', size=520, c='blue', label='THEN FOLLOW UP', lat=T('follow up'), lc='blue'),
            big(T('If you'), 99, L('SKIP IT?', 130, T('If you'), fit=700, maxH=230, anim='rise'), L('PAIN SHOWS UP', 360, T('some pain'), fit=980, maxH=230, c='red', anim='glitch'))],
        sfx=[('boom', 0), ('boom', T('start now')), ('hit', T('hard to change')), ('pop', T('day before')), ('pop', T('something different')), ('ding', T('few days')), ('whoosh', j), ('boom', T('Ironman')),
             ('count', T('two weeks', 2), .6), ('ding', T('follow up')), ('glitch', T('some pain'))])


def R21(T):
    m = T('This muscle'); i = T('If this'); s = T('Sometimes a lot'); f = T('If we can')
    return dict(accent='red', cap=m, ov=[br(0, m, **RUNL[2]), lay(m, i, 'low', 'C'), lay(i, s, 'w', 'C'), lay(s, f, 'low', 'C'), lay(f, 99, 'm', 'N')],
        fx=[big(0, m, L('YOUTH', 112, T('youth'), fit=700, maxH=300, anim='slam'), L('IS CARRYING YOU', 380, T('helping'), fit=900, maxH=200, c='red', anim='left')),
            fx('muscle', m, i, y=110, h=780, title='A team', hi=[dict(m='lowback', at=m + .1, label='Low back', c='blue'), dict(m='gmed', at=T('This muscle', 2), label='Side hip', c='blue'), dict(m='glute', at=T('diagonal'), label='Diagonal pattern', c='blue', fs=52)]),
            big(i, T("it's also"), L('YOUR BODY', 130, i, fit=800, maxH=230, anim='rise'), L('SUBSTITUTES', 360, T('substituting'), fit=980, maxH=250, c='red', anim='slam')),
            big(T("it's also"), s, L('MUSCLES', 130, T('makes muscles'), fit=700, maxH=230, anim='rise'), L('COMPLAIN', 360, T('complain'), fit=900, maxH=280, c='red', anim='glitch')),
            fx('rows', s, f, y=110, title='Why muscles switch off', tfs=80, rh=124, fs=64, rows=[dict(t='Fatigue', at=T('fatigue'), c='red'), dict(t='Tightness', at=T('tight'), c='red'), dict(t='Switched off', at=T('Turn themselves'), c='red'),
                                                                                       dict(t='Fix: tune-ups', v='✓', at=T('tune-up'), c='blue', vfs=96)]),
            big(f, 99, L('STABLE GLUTES', 130, T('stabilize'), fit=980, maxH=240, c='blue', anim='slam'), L('= LESS BACK PAIN', 380, T('back pain'), fit=900, maxH=180, anim='left'))],
        sfx=[('boom', T('youth')), ('whoosh', T('helping')), ('pop', m + .1), ('pop', T('This muscle', 2)), ('pop', T('diagonal')), ('boom', T('substituting')), ('glitch', T('complain')), ('pop', T('fatigue')), ('pop', T('tight')),
             ('hit', T('Turn themselves')), ('ding', T('tune-up')), ('boom', T('stabilize'))])


for _k, _f in list(globals().items()):
    if len(_k) == 3 and _k[0] == 'R' and _k[1:].isdigit() and callable(_f):
        PL[_k] = _f


def R00(T):
    c = T('The calves'); sp = T('I was a sprinter'); lg = T('My longest'); gw = T('I felt'); si = T('When people'); ti = T('Tissues'); fl = T('Runners')
    sh = T('How many'); cr = T('Normally'); sn = T("I'm having"); it = T('That weakness'); pk = T('Can you do'); nv = T('I never'); bd = T('The band'); st = T('If we can')
    return dict(accent='red', cap=T('I generally'), ov=[lay(0, c, 'z1', 'N', push=.10, shake=[T('cramps')]), lay(sp, lg, 'z2', 'N'), lay(lg, si, 'low', 'N'),
                                                        lay(ti, sh, 'z1', 'C', push=.06), br(pk, nv, **RUNL[3])],
        fx=[big(0, T('I generally'), L('1 PHYSIO SESSION', 112, 0, fit=1000, maxH=200, anim='left'), L('EVERY FIX', 320, .5, fit=900, maxH=300, c='red', anim='slam')),
            big(T('I generally'), c, L('CALF CRAMPS', 130, T('cramps'), fit=980, maxH=280, c='red', anim='slam')),
            fx('muscle', c, sp, y=110, h=780, title='The real cause', hi=[dict(m='calf', at=c + .1, label='Calf cramps', c='red'), dict(m='glute', at=T('glutes'), label='Glutes not working', c='blue')]),
            big(sp, lg, L('SPRINTER', 130, T('sprinter'), fit=900, maxH=300, c='blue', anim='slam'), L('NOT A RUNNER', 420, T('never'), fit=800, maxH=170, anim='rise')),
            big(lg, gw, L('LONGEST RUN', 130, lg, fit=800, maxH=190, anim='rise'), L('14 KM', 330, T('14'), fit=700, maxH=330, c='red', anim='slam')),
            fx('muscle', gw, si, y=110, h=780, title='When I sped up', hi=[dict(m='glute', at=T('glutes'), label='Weak glutes', c='red'), dict(m='lowback', at=T('lower back'), label='Back pain', c='red')]),
            fx('ring', si, ti, y=120, n=7, at=T('seven'), d=.6, unit='HOURS SITTING', size=520, c='red', label='HITS POSTURE', lat=T('posture'), lc='red'),
            big(ti, fl, L('TISSUES HEAL', 130, ti, fit=900, maxH=230, anim='letters'), L('TIGHT', 360, T('tension'), fit=700, maxH=300, c='red', anim='slam')),
            big(fl, sh, L('STIFF', 130, T('floppy'), fit=600, maxH=280, c='blue', anim='slam'), L('= FAST', 400, T('people', 2) if False else T('floppy') + .4, fit=600, maxH=220, anim='rise')),
            fx('ring', sh, cr, y=120, n=700, at=T('six or seven'), d=.9, unit='KM ON A SHOE', size=520, c='red', label='REPLACE THEM', lat=T('probably time'), lc='red'),
            fx('ring', cr, sn, y=120, n=30, at=T('30'), d=.8, unit='CALF RAISES', size=520, c='blue', label='IN 1 MINUTE', lat=T('minute')),
            big(sn, it, L('SHIN PAIN', 130, T('pain'), fit=900, maxH=300, c='red', anim='glitch'), L('AT SPEED', 430, T('shins'), fit=600, maxH=170, anim='rise')),
            fx('muscle', it, pk, y=110, h=780, title='Weak glute medius', hi=[dict(m='itb', at=T('IT band'), label='IT band', c='red'), dict(m='knee', at=T('knee'), label='Knee pain', c='red')]),
            fx('ring', pk, nv, y=200, n=30, at=T('30 seconds'), d=.6, unit='SEC SIDE PLANK', size=560, c='blue'),
            big(nv, bd, L('I NEVER', 130, nv, fit=700, maxH=260, anim='slam'), L('DO THEM', 400, T('do them'), fit=700, maxH=240, c='red', anim='slam')),
            big(bd, st, L('$6 BAND', 130, T('band'), fit=800, maxH=280, c='blue', anim='slam'), L('= TRAINING WHEELS', 420, T('training wheel'), fit=980, maxH=170, anim='rise')),
            big(st, 99, L('STABLE GLUTES', 130, T('stabilize'), fit=980, maxH=240, c='blue', anim='slam'), L('LESS BACK PAIN', 380, T('back pain'), fit=900, maxH=200, anim='left'))],
        sfx=[('whoosh', 0), ('boom', .5), ('boom', T('cramps')), ('whoosh', c), ('pop', T('glutes')), ('boom', T('sprinter')), ('boom', T('14')), ('whoosh', gw), ('hit', T('lower back')),
             ('count', T('seven') - .4, .5), ('hit', T('posture')), ('boom', T('tension')), ('boom', T('floppy')), ('count', T('six or seven') - .1, .9), ('hit', T('probably time')), ('count', T('30'), .8),
             ('glitch', T('pain')), ('pop', T('IT band')), ('hit', T('knee')), ('count', T('30 seconds'), .6), ('boom', nv), ('boom', T('do them')), ('boom', T('band')), ('whoosh', st), ('boom', T('stabilize'))])


PL['R00'] = R00
