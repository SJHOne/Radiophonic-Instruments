"""Makes index.html from the list below, and copies in the manuals.

    python build.py          the page for everyone. It asks GitHub which repositories are public; the rest have no links to GitHub
    python build.py --all    every link, private or not, in all.html: only for looking at here
"""
import hashlib, re
import html, json, shutil, subprocess, sys
from urllib.parse import quote
from pathlib import Path
here, user = Path(__file__).parent, 'https://github.com/SJHOne/'

studio = dict(repo='Radiophonic-Studio', name='Radiophonic Studio', image='studio', manual='Radiophonic Studio Manual', tunes=[      # file, title, what it is
    ('studio', 'Eight-track piece', 'Lampshade, string and bottle, from the starter set'),
    ('studio-jingle', 'Nine o’clock jingle', 'Bright and brisk, for a schools programme that never was'),
    ('studio-tide', 'Low tide', 'Wind, clouds of oscillators and a distant signal'),
    ('studio-doctor', 'The Doctor Is Out', 'Rolling strings, reed and sliding oscillator, played by seven of the plugins and mixed in the Studio')])
instruments = [
    dict(repo='Oramics-Machine', name='Oramics Machine', image='oramics', sound='Four drawn lines, played together', size=(1400, 1000), manual='Oramics Machine Manual', field='stone',
         line='Draw the sound, then play the drawing.',
         text='Ten strips of film run under a reading bar. Paint the notes, sketch the loudness and vibrato, and draw one cycle of each timbre by hand. You can even print the films, draw on them with a pen, and scan them back in.',
         after='After the machine Daphne Oram developed in the 1960s.', alt='Ten drawn films under a reading bar, with four hand-drawn wave slides below'),
]
groups = [      # below the Studio and the Oramics Machine
  dict(id='sources', name='Sources of sound', line='Things to hit, pluck, scrape, blow and switch on. Start here, then take what you’ve made into the Studio.', instruments=[
    dict(repo='Piano-Scrape', name='Piano Scrape', image='piano', sound='A coin drawn slowly along the strings', size=(1400, 1005), manual='Piano Scrape Manual', field='egg',
         line='Open the piano. Take out a coin.',
         text='Draw the coin along a bass string and it groans at the speed of your hand. Sweep across them all for a thump. Slow it down on tape and add echo, and you have the raw material for wheezing, groaning machinery.',
         after='After Brian Hodgson’s scraped piano strings of 1963.', alt='The copper-wound bass strings of an open piano, with a coin resting on them'),
    dict(repo='Plucked-Sound', name='Plucked Sound', image='plucked', sound='The steel wire, with tape echo and plate', size=(1400, 1005), manual='Plucked Sound Manual', field='stone',
         line='A steel wire, a tea chest and a rubber band.',
         text='Pull the string and let go. Play it from a keyboard as one pluck copied at different tape speeds, or pluck each note afresh. Then treat it with a ring modulator, filter, echo, plate and razor blade.',
         after='After the plucked strings of Delia Derbyshire and Dick Mills.', alt='A steel wire stretched along a folded metal plate, with panels of knobs below'),
    dict(repo='Lampshade-Oscillator', name='Lampshade Oscillator', image='lampshade', sound='The strike, a tune without strikes, then the oscillators', size=(1400, 1005), manual='Lampshade Oscillator Manual', field='egg',
         line='Hit a lampshade. Then take away the hit.',
         text='Strike an enamel shade and fade up into the ringing. Then rebuild it on twelve oscillators, one for each of its strongest tones, and let them drift. There’s a wine glass, a bell, a gong, an orchestral cymbal and more to strike as well.',
         after='After Delia Derbyshire’s green lampshade, in Blue Veils and Golden Sands.', alt='A green enamel lampshade with a soft beater, beside twelve faders with a lamp above each'),
    dict(repo='The-Knock-Machine', name='The Knock Machine', image='knock', sound='Three knocks, then the barrel, a few pegs at a time', size=(1400, 1005), manual='The Knock Machine Manual', field='stone',
         line='Put in the pegs, and let the barrel do the knocking.',
         text='Drums, claves, temple blocks, a coconut, even a door: eighteen things to strike from the window or a keyboard. Or push pegs into a wooden drum, and it turns in time with your song and plays them for you.',
         after='After the pegged barrels of musical boxes and church carillons.', alt='A bench of drums, blocks and a green door, above a turning wooden barrel with pegs that lift a row of hammers'),
    dict(repo='Blown-Reed', name='Blown Reed', image='reed', sound='Plain, then with the bass filtered away, then over a drone', size=(1400, 899), manual='Blown Reed Manual', field='tape',
         line='Your left hand does the breathing.',
         text='A red button melodica, blown by the modulation wheel. Push it up and the reed gets louder and brighter. Then take the bass away with four filters in a row, set a drone going underneath, and send it all through tape echo and plate.',
         after='After the high, slow, reedy sound Delia Derbyshire filtered from square waves for Blue Veils and Golden Sands.', alt='A red button melodica on a bench, above panels of knobs and switches'),
    dict(repo='1022_Oscillator_VST3', name='1022 Oscillator', image='1022', sound='The motor, the wobble, then the keys', size=(1400, 1167), manual='1022 Oscillator Manual', field='stone',
         line='One pure tone, and a very large dial.',
         text='A beat frequency oscillator of the kind found on laboratory benches, and in the Radiophonic Workshop. Sweep it, wobble it, or play it from the keyboard. A second version works as an effect on other sounds.',
         after='After the Brüel & Kjær Type 1022, from its instruction manual.', alt='An aluminium panel with a large round frequency dial, a meter and black knobs'),
  ]),
  dict(id='shortcuts', name='Short cuts', line='The Studio could do all of this by itself, given time and patience. Each of these gets you through one of its longer treatments in minutes.', instruments=[
    dict(repo='Sting-Machine', name='Sting Machine', image='sting', sound='Two stings, falling and rising to a note', size=(1400, 1102), manual='Sting Machine Manual', field='tape',
         line='Screams, rises and howls from a scrap of tape.',
         text='Two tape loops, each with a frequency shifter in it. At every turn the sound moves a little, so one falls and the other climbs until they meet on the note you play. Feed them with the loops on the shelf, or with sounds of your own.',
         after='After the tape feedback effects of the early 1970s.', alt='Spools of tape on a shelf above two loop machines, and a picture of a falling and a rising sound'),
    dict(repo='The-Spangulator', name='The Spangulator', image='spangulator', sound='One cluster, then four different ways, then in tune', size=(1400, 843), manual='The Spangulator Manual', field='stone',
         line='One key, and a whole cluster climbs.',
         text='Press the red button and a dozen short tones go up like steps, lighting the screen as they sound. Throw them upwards, downwards, there and back, or all over the place. Or draw steps of your own.',
         after='After the electronic spangles Delia Derbyshire laid over the Doctor Who theme in 1967. It doesn’t play the theme.', alt='A dark screen showing clusters of tones as rising and falling steps, beside a big red button'),
    dict(repo='Passing-Clouds', name='Passing Clouds', image='clouds', sound='A swishing loop, a mouth going shu-shu-shu, then one cloud', size=(1400, 1005), manual='Passing Clouds Manual', field='tape',
         line='Cut up some noise, and set it moving.',
         text='Pieces of filtered noise lie on a splicing block. Drag them higher, longer or past each other, then join the ends into a loop or let them run once. Or press Shake and see how they fall. Give a piece a mouth, and three brass spheres swell and shrink as it speaks.',
         after='After the tape loops of filtered noise of the 1960s, and early machines that learned to talk.', alt='Three brass spheres on a bench, above a splicing block with brown pieces of tape marked with the sounds of a mouth'),
    dict(repo='Crystal-Palace', name='Crystal Palace', image='palace', sound='Sixteen tones, slow, then fast, then slow', size=(1400, 831), manual='Crystal Palace Manual', field='egg',
         line='Sixteen sounds, and a motor to stir them.',
         text='A metal vane turns past sixteen inputs and hears each in passing. Slowly, chords melt into one another. Quickly, they flutter and blur. It has the weight of a real motor, so it takes time to gather speed.',
         after='After the machine built by Dave Young.', alt='A clear box seen from above: sixteen sockets wired to a drum of coloured vanes, with a brass vane turning past them and a pen nib resting on its shaft'),
  ]),
]
everything = [studio] + instruments + [p for g in groups for p in g['instruments']]

public = None
if '--all' not in sys.argv:
    gh = r'C:\Program Files\GitHub CLI\gh.exe'
    public = {r['name'] for r in json.loads(subprocess.run([gh, 'repo', 'list', 'SJHOne', '--limit', '200', '--visibility', 'public', '--json', 'name'], capture_output=True, text=True, check=True).stdout)}
is_open = lambda p: public is None or p['repo'] in public

def links(p):
    n, at = html.escape(p['name']), user + p['repo']
    out = [f'<a class="key" href="{at}/releases/latest" data-goatcounter-click="Download: {n}">Download<span class="hide"> {n}</span></a>'] if is_open(p) else ['<span class="wait">Not released yet</span>']
    if p['manual']: out.append(f'<a href="manuals/{quote(p["manual"])}.pdf" data-goatcounter-click="Manual: {n}">Manual<span class="hide"> for {n}</span></a>')
    if is_open(p): out += [f'<a href="{at}" data-goatcounter-click="Source code: {n}">Source code<span class="hide"> for {n}</span></a>', f'<a href="{at}/releases" data-goatcounter-click="All releases: {n}">All releases<span class="hide"> of {n}</span></a>']
    return '<p class="links">' + ''.join(out) + '</p>'

def player(p):
    """A button for its clip, or for each of its tunes."""
    if 'tunes' not in p: return button(p['image'], p['name'], html.escape(p['sound']))
    return '<div class="tunes" role="group" aria-label="Pieces made in it"><p>Choose a piece to hear:</p>' + ''.join(button(file, f"{p['name']}, {title}", f'<b>{html.escape(title)}</b>{html.escape(about)}') for file, title, about in p['tunes']) + '</div>'

def button(file, name, caption):
    return f'''<p class="hear"><button type="button" data-sound="sounds/{file}.mp3" data-name="{html.escape(name)}"><svg viewBox="0 0 20 20" aria-hidden="true"><path class="go" d="M5 2.5v15L17 10z"/><path class="halt" d="M4 4h12v12H4z"/></svg><span>Play</span><span class="hide"> {html.escape(name)}</span></button><span class="cap">{caption}<progress max="1" value="0" aria-hidden="true"></progress></span></p>'''

def show(p, tag='h2'):
    w, h = p['size']; e = html.escape
    return f'''<section class="band {p['field']}" id="{p['image']}" data-seen="{e(p['name'])}"><div class="pair">
<img src="images/{p['image']}.jpg" width="{w}" height="{h}" loading="lazy" alt="{e(p['alt'])}">
<div><{tag}>{e(p['name'])}</{tag}><p class="line">{e(p['line'])}</p><p>{e(p['text'])}</p><p class="after">{e(p['after'])}</p>{player(p)}{links(p)}</div>
</div></section>'''

def group(g):
    return f'''<div class="band group" id="{g['id']}"><div><h2>{html.escape(g['name'])}</h2><p>{html.escape(g['line'])}</p></div></div>\n''' + '\n'.join(show(p, 'h3') for p in g['instruments'])
def index(name, list_): return f'<p><b>{html.escape(name)}</b>' + ''.join(f'<a href="#{p["image"]}">{html.escape(p["name"])}</a>' for p in list_) + '</p>'

page = (here / 'template.html').read_text(encoding='utf8')
page = page.replace('{{studio}}', links(studio)).replace('{{tunes}}', player(studio)).replace('{{instruments}}', '\n'.join([show(p) for p in instruments] + [group(g) for g in groups])).replace('{{index}}', index('The machines', [studio] + instruments) + ''.join(index(g['name'], g['instruments']) for g in groups))
for p in everything:                                   # the newest manuals, where the instruments' own folders are here
    for made in here.parent.glob(f'*/manual/{p["manual"]}.pdf'): shutil.copyfile(made, here / 'manuals' / made.name)
# Each picture's address ends in its checksum, so that a browser never shows an old copy it has kept.
page = re.sub(r'"(images/[\w-]+\.jpg)"', lambda m: f'"{m[1]}?{hashlib.sha256((here / m[1]).read_bytes()).hexdigest()[:8]}"', page)
to = 'index.html' if public is not None else 'all.html'
(here / to).write_text(page, encoding='utf8', newline='\n')
print(to, 'made:', 'every link shown' if public is None else 'links only for ' + ', '.join(p['name'] for p in everything if is_open(p)))
