"""Makes index.html from the list below.

    python build.py            every instrument with all its links: for looking at privately
    python build.py --public   asks GitHub which repositories are public. The rest say "Not released yet" and have no links
"""
import html, json, subprocess, sys
from pathlib import Path
here, user = Path(__file__).parent, 'https://github.com/SJHOne/'

studio = dict(repo='Radiophonic-Studio', name='Radiophonic Studio', image='studio', sound='The eight-track starter piece, mixed on the console', manual='manual/Radiophonic%20Studio%20Manual.pdf')
instruments = [
    dict(repo='Oramics-Machine', name='Oramics Machine', image='oramics', sound='Four drawn lines, played together', size=(1400, 1000), manual='manual/Oramics%20Machine%20Manual.pdf', field='stone',
         line='Draw the sound, then play the drawing.',
         text='Ten strips of film run under a reading bar. Paint the notes, sketch the loudness and vibrato, and draw one cycle of each timbre by hand. You can even print the films, draw on them with a pen, and scan them back in.',
         after='After the machine Daphne Oram developed in the 1960s.', alt='Ten drawn films under a reading bar, with four hand-drawn wave slides below'),
    dict(repo='Sting-Machine', name='Sting Machine', image='sting', sound='Two stings, falling and rising to a note', size=(1400, 1102), manual='manual/Sting%20Machine%20Manual.pdf', field='tape',
         line='Screams, rises and howls from a scrap of tape.',
         text='Two tape loops, each with a frequency shifter in it. At every turn the sound moves a little, so one falls and the other climbs until they meet on the note you play. Feed them with the loops on the shelf, or with sounds of your own.',
         after='After the tape feedback effects of the early 1970s.', alt='Spools of tape on a shelf above two loop machines, and a picture of a falling and a rising sound'),
    dict(repo='Piano-Scrape', name='Piano Scrape', image='piano', sound='A coin drawn slowly along the strings', size=(1400, 1005), manual='manual/Piano%20Scrape%20Manual.pdf', field='egg',
         line='Open the piano. Take out a coin.',
         text='Draw the coin along a bass string and it groans at the speed of your hand. Sweep across them all for a thump. Slow it down on tape and add echo, and you have the raw material for wheezing, groaning machinery.',
         after='After Brian Hodgson’s scraped piano strings of 1963.', alt='The copper-wound bass strings of an open piano, with a coin resting on them'),
    dict(repo='Plucked-Sound', name='Plucked Sound', image='plucked', sound='The steel wire, with tape echo and plate', size=(1400, 1005), manual='manual/Plucked%20Sound%20Manual.pdf', field='stone',
         line='A steel wire, a tea chest and a rubber band.',
         text='Pull the string and let go. Play it from a keyboard as one pluck copied at different tape speeds, or pluck each note afresh. Then treat it with a ring modulator, filter, echo, plate and razor blade.',
         after='After the plucked strings of Delia Derbyshire and Dick Mills.', alt='A steel wire stretched along a folded metal plate, with panels of knobs below'),
    dict(repo='1022_Oscillator_VST3', name='1022 Oscillator', image='1022', sound='The motor, the wobble, then the keys', size=(1400, 1167), manual='manual/1022%20Oscillator%20Manual.pdf', field='tape',
         line='One pure tone, and a very large dial.',
         text='A beat frequency oscillator of the kind found on laboratory benches, and in the Radiophonic Workshop. Sweep it, wobble it, or play it from the keyboard. A second version works as an effect on other sounds.',
         after='After the Brüel & Kjær Type 1022, from its instruction manual.', alt='An aluminium panel with a large round frequency dial, a meter and black knobs'),
    dict(repo='Crystal-Palace', name='Crystal Palace', image='palace', sound='Sixteen tones, slow, then fast, then slow', size=(980, 720), manual=None, field='egg',
         line='Sixteen sounds, and a motor to stir them.',
         text='A pickup turns past sixteen inputs and hears each in passing. Slowly, chords melt into one another. Quickly, they flutter and blur. It has the weight of a real motor, so it takes time to gather speed.',
         after='After the machine built by Dave Young.', alt='A ring of sixteen numbered inputs with a turning pickup in the middle'),
]

public = None
if '--public' in sys.argv:
    gh = r'C:\Program Files\GitHub CLI\gh.exe'
    public = {r['name'] for r in json.loads(subprocess.run([gh, 'repo', 'list', 'SJHOne', '--limit', '200', '--visibility', 'public', '--json', 'name'], capture_output=True, text=True, check=True).stdout)}
is_open = lambda p: public is None or p['repo'] in public

def links(p):
    if not is_open(p): return '<p class="wait">Not released yet</p>'
    n, at = html.escape(p['name']), user + p['repo']
    out = [f'<a class="key" href="{at}/releases/latest">Download<span class="hide"> for {n}</span></a>']
    if p['manual']: out.append(f'<a href="{at}/blob/main/{p["manual"]}">Manual<span class="hide"> for {n}</span></a>')
    return '<p class="links">' + ''.join(out + [f'<a href="{at}">Source code<span class="hide"> for {n}</span></a>', f'<a href="{at}/releases">All releases<span class="hide"> of {n}</span></a>']) + '</p>'

def player(p):
    return f'''<p class="hear"><button type="button" data-sound="sounds/{p['image']}.mp3"><svg viewBox="0 0 20 20" aria-hidden="true"><path class="go" d="M5 2.5v15L17 10z"/><path class="halt" d="M4 4h12v12H4z"/></svg><span>Play</span><span class="hide"> {html.escape(p['name'])}</span></button><span class="cap">{html.escape(p['sound'])}<progress max="1" value="0" aria-hidden="true"></progress></span></p>'''

def show(p):
    w, h = p['size']; e = html.escape
    return f'''<section class="band {p['field']}" id="{p['image']}"><div class="pair">
<img src="images/{p['image']}.jpg" width="{w}" height="{h}" loading="lazy" alt="{e(p['alt'])}">
<div><h2>{e(p['name'])}</h2><p class="line">{e(p['line'])}</p><p>{e(p['text'])}</p><p class="after">{e(p['after'])}</p>{player(p)}{links(p)}</div>
</div></section>'''

page = (here / 'template.html').read_text(encoding='utf8')
page = page.replace('{{studio}}', player(studio) + links(studio)).replace('{{instruments}}', '\n'.join(map(show, instruments))).replace('{{index}}', ''.join(f'<a href="#{p["image"]}">{html.escape(p["name"])}</a>' for p in instruments))
(here / 'index.html').write_text(page, encoding='utf8', newline='\n')
print('index.html made:', 'every link shown' if public is None else 'links only for ' + ', '.join(p['name'] for p in [studio] + instruments if is_open(p)))
