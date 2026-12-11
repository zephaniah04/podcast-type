"""Per-reel edit plans. Each PL[cid](T) -> dict(accent, cap, ov, fx, sfx). T('phrase') = clip time of a spoken phrase."""
from plans_lib import *

PL = {}


def R01(T):
    a = T('cramps on my calves', end=True); g = T('glutes'); m = T('Maybe your calf')
    return dict(accent='red', cap=T('I get pretty'), ov=[
        lay(0, T('I get pretty'), 'z1', 'N', push=.10, shake=[T('cramps')]),
        lay(T('I get pretty'), T('Calf cramps can'), 'low', 'N'),
        lay(T('Calf cramps can'), m, 'low', 'C'),
        br(m, 99, **RUN[1])],
        fx=[big(0, T('I get pretty'), L('MY 6TH RUN', 112, 0, fit=980, maxH=260, anim='left'), L('AFTER LUNGES', 345, T('after'), fit=760, maxH=150, c='red', anim='rise'),
                L('CALF CRAMPS', 1225, T('cramps'), fit=1000, maxH=250, c='cream', box='red', anim='slam')),
            big(T('I get pretty'), T('Calf cramps can'), L("CAN'T RUN", 130, T('let me'), fit=900, maxH=260, anim='slam'), L('THE LAST RUN', 380, T('last run'), fit=820, maxH=200, c='red', anim='rise')),
            fx('rows', T('Calf cramps can'), g - .05, y=118, title='Calf cramps?', tfs=96, rh=140, fs=70, rows=[
                dict(t='Electrolytes', at=T('electrolyte'), c='mute'), dict(t='Pacing', at=T('pacing'), c='mute'), dict(t='Something else', v='?', at=T('The calves cramp'), c='red', vfs=110)]),
            fx('muscle', g, m, y=110, h=780, title='The real chain', hi=[dict(m='glute', at=g, label='Glutes', sub='not engaging', c='blue'),
                                                                      dict(m='calf', at=T('working too hard'), label='Calf', sub='working too hard', c='red')]),
            big(m, 99, L('YOUR CALF', 150, m, fit=760, maxH=170, anim='rise'), L('+20%', 320, T('20%'), fit=760, maxH=360, c='red', count=[0, 20, 0, .7, '%'], pulse=[T('more')]),
                L('HIPS OFF', 1150, T('hips'), fit=700, maxH=210, c='cream', box='blue', anim='stamp', rot=-3))],
        sfx=[('whoosh', 0), ('whoosh', T('after')), ('boom', T('cramps')), ('hit', T('let me')), ('pop', T('electrolyte')), ('pop', T('pacing')), ('hit', T('The calves cramp')),
             ('whoosh', g - .05), ('ding', g), ('hit', T('working too hard')), ('whoosh', m), ('count', T('20%'), .7), ('boom', T('20%') + .7), ('hit', T('hips'))])


PL['R01'] = R01
