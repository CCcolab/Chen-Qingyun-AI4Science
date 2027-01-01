"""Check nine-line navigation and archive hierarchy; no scientific review or network."""
from __future__ import annotations

import argparse
from html.parser import HTMLParser
import json
from pathlib import Path
import posixpath
import re
from urllib.parse import unquote, urlsplit

from a01_publication_contract import inspect_line_numbering
from public_line_labels import LABEL_PATH, LABELS, display_text

ROOT = Path(__file__).resolve().parents[1]
DIRECTORY = 'topics/index.html'
SET_TITLE = '单电子转移反应与氟烷基化'
SET_DIRECTORY = 'topics/single-electron-transfer/'
SET_LINKS = (
    (SET_TITLE, 'index', 'a07-contributions'),
    ('溶剂与芳环成键位置', 'solvent', 'a07-solvent-chapter'),
    ('图 1', 'solvent', 'a07-solvent-figure'),
    ('自由基的引发与传链', 'initiation', 'a07-initiation-chapter'),
    ('图 2', 'initiation', 'a07-chain-figure'),
    ('C–Cl 活化与两端成键', 'chlorides', 'a07-chlorides-chapter'),
    ('图 3', 'chlorides', 'a07-ccl-figure'),
    ('图 4', 'chlorides', 'a07-ring-figure'),
    ('含氟氯代原料的选择性转化', 'selectivity', 'a07-selectivity-chapter'),
    ('图 5', 'selectivity', 'a07-hcfc-figure'),
    ('合作研究与两次获奖', 'initiation', 'a07-awards'),
    ('参考资料', 'references', 'public-references'),
)
FLUOROMONOMER_TITLE = '含氟单体、氟橡胶与氟溴油'
FLUOROMONOMER_DIRECTORY = 'topics/fluoromonomers/'
FLUOROMONOMER_LINKS = (
    ('六氟丙烯低温分离', 'hfp.html#a02-representative-study'),
    ('单体共聚与氟橡胶', 'fluoroelastomers.html#a02-materials'),
    ('氟溴油与液浮陀螺', 'fluorobromo-oil.html#record-fluorinated-oils'),
    ('偏氟乙烯加成取向', 'vdf-telomerization.html#a02-deep-reading'),
    ('参考资料', 'references.html#public-references'),
)
FLUOROMONOMER_PAGES = tuple(FLUOROMONOMER_DIRECTORY + href.split('#')[0]
                            for _, href in FLUOROMONOMER_LINKS)
PFTB_TITLE = '全氟叔丁基化学'
PFTB_LINKS = (
    (PFTB_TITLE, 'pftb/index.html'),
    ('全氟异丁烯的来源', 'pftb/origins.html#pftb-feedstock'),
    ('卤化物制备与鉴定', 'pftb/halides.html#a03-representative-study'),
    ('三条路线同得烯胺', 'pftb/reactions.html#a03-reaction-evidence'),
    ('从蓝移看诱导效应', 'pftb/spectra.html#a03-deep-reading'),
    ('紫外光谱交互计算', 'pftb/spectra.html#ai-a03'),
    ('合作故事', 'people/stories/index.html#stories-st09'),
    ('参考资料', 'pftb/references.html#public-references'),
)
PFTB_PAGES = tuple(dict.fromkeys(href.partition('#')[0] for _, href in PFTB_LINKS
                                 if href.startswith('pftb/')))
# From v353 the topic cards link to the individual chapters and bibliographies.
DIRECT_LINE_TARGETS = {
    'A01': (
        'topics/early-fluoroketones/carbonyl.html#a01-first-report',
        'topics/early-fluoroketones/bisphenol.html#a01-representative-study',
        'topics/early-fluoroketones/structures.html#topic-early-fluoroketones',
        'topics/early-fluoroketones/materials.html#a01-reception',
        'people/stories/index.html#stories-st17',
        'topics/early-fluoroketones/references.html#public-references',
    ),
    'A04': (
        'topics/f53/design.html#a04-design',
        'topics/f53/application.html#a04-industrial-use',
        'topics/f53/legacy.html#a04-science',
        'topics/f53/perspective.html#a04-perspective',
        'people/stories/index.html#stories-st03',
        'people/stories/index.html#stories-st20',
        'topics/f53/references.html#public-references',
    ),
    'A06': (
        'topics/perfluorosulfonates/index.html#a06-deep-reading',
        'topics/perfluorosulfonates/index.html#a06-difluorocarbene',
        'topics/chen-reagent/trifluoromethylation.html#a06-representative-study',
        'topics/chen-reagent/tfda.html#a06-tfda-cooperation',
        'topics/chen-reagent/applications.html#a06-steroid-application',
        'topics/chen-reagent/mechanism.html#a06-evolution',
        'people/stories/index.html#stories-st24',
        'topics/chen-reagent/references.html#public-references',
    ),
}
REFRIGERANT_TITLE = '制冷剂与配套技术'
REFRIGERANT_LINKS = (
    'topics/refrigerants/index.html',
    'topics/refrigerants/f115-f502.html#topic-refrigerants',
    'topics/refrigerants/hfc134a.html#a05-representative-study',
    'topics/refrigerants/lubricants.html#a05-lubricants-and-equipment',
    'topics/refrigerants/fridge-trials.html#refrigerant-fridge-trial',
    'topics/refrigerants/hfc134a.html#yield-lab',
    'topics/refrigerants/lubricants.html#oil-lab',
    'people/stories/index.html#stories-st10',
    'topics/refrigerants/references.html#public-references',
)
REFRIGERANT_PAGES = tuple(dict.fromkeys(href.partition('#')[0] for href in REFRIGERANT_LINKS
                                        if href.startswith('topics/refrigerants/')))
PORPHYRIN_TITLE = '氟烷基卟啉与晚年拓展'
PORPHYRIN_DIRECTORY = 'topics/fluoroporphyrins/'
PORPHYRIN_LINKS = (
    ('直接氟烷基化与定点取代', 'modification', 'topic-fluoroporphyrins'),
    ('图 1', 'modification', 'a08-sites'),
    ('20π 非芳香异卟啉', 'isophlorin', 'a08-representative-study'),
    ('图 2A', 'isophlorin', 'a08-copper-paths'),
    ('图 2B', 'isophlorin', 'a08-saddle-evidence'),
    ('侧链关环与骨架重构', 'expansion', 'a08-macrocycle-expansion'),
    ('图 3A', 'expansion', 'a08-fusion'),
    ('图 3B', 'expansion', 'a08-inner-bonds'),
    ('物性、催化与学术传承', 'function-and-legacy', 'a08-function-and-legacy-chapter'),
    ('图 4', 'function-and-legacy', 'a08-imine-selectivity'),
    ('旋转晶体骨架', 'isophlorin', 'a08-crystal-view'),
    ('参考资料', 'references', 'public-references'),
)
PORPHYRIN_PAGES = tuple(dict.fromkeys(f'{PORPHYRIN_DIRECTORY}{name}.html'
                                    for _, name, _ in PORPHYRIN_LINKS))
HOMEPAGE_MAJOR_ENTRIES = {
    'A06': ('topics/chen-reagent/index.html', 'a06-contributions'),
    'A08': ('topics/fluoroporphyrins/index.html', 'fluoroalkylporphyrins'),
}
LINES = ['A'+str(n).zfill(2) for n in range(1, 10)]
LEGACY_ARCHIVES = {'case-pftb': 'A03', 'case-f53': 'A04',
    'case-refrigerant': 'A05', 'case-reagent': 'A06',
    'case-activation': 'A07', 'case-porphyrin': 'A08'}
VOID = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input',
        'link', 'meta', 'param', 'source', 'track', 'wbr'}


class Element:
    def __init__(self, tag, attrs=(), parent=None):
        self.tag, self.attrs, self.parent = tag, dict(attrs), parent
        self.children = []

    def text(self):
        return ''.join(x if isinstance(x, str) else x.text() for x in self.children).strip()

    def nodes(self):
        for child in self.children:
            if isinstance(child, Element):
                yield child
                yield from child.nodes()

    def ancestors(self):
        parent = self.parent
        while parent is not None:
            yield parent
            parent = parent.parent


class NavigationPage(HTMLParser):
    def __init__(self, source):
        super().__init__(convert_charrefs=True)
        self.root = self.current = Element('document')
        self.feed(source)
        self.close()

    def handle_starttag(self, tag, attrs):
        node = Element(tag, attrs, self.current)
        self.current.children.append(node)
        if tag not in VOID:
            self.current = node

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID:
            self.handle_endtag(tag)

    def handle_data(self, value):
        self.current.children.append(value)

    def handle_endtag(self, tag):
        for node in [self.current, *self.current.ancestors()]:
            if node.tag == tag and node.parent is not None:
                self.current = node.parent
                break


def one(nodes, label):
    values = list(nodes)
    if len(values) != 1:
        raise ValueError(label+' must occur exactly once')
    return values[0]


def links(node):
    return [x for x in node.nodes() if x.tag == 'a' and x.attrs.get('href') is not None]


def destination(site, source, link):
    parsed = urlsplit(link.attrs['href'])
    if parsed.scheme or parsed.netloc:
        return None, None
    path = unquote(parsed.path)
    target = posixpath.normpath(posixpath.join(posixpath.dirname(source), path)) if path else source
    if (site/target).is_dir():
        target = posixpath.join(target, 'index.html')
    return target, unquote(parsed.fragment)



def inspect_home_line_cards(site, science, registry, use_topic_groups, major_entries, *, label_location='heading'):
    """Validate the homepage cards that combine the directory and achievement summaries."""
    grid = one((n for n in science.nodes() if 'home-lines-grid' in n.attrs.get('class', '').split()),
               'Research line grid')
    cards = [n for n in science.nodes() if n.tag == 'article' and
             'home-line-card' in n.attrs.get('class', '').split()]
    if [n.attrs.get('id') for n in cards] != ['line-'+number.lower() for number in LINES]:
        raise ValueError('Consolidated cards must be ordered A01–A09')
    card_targets = []
    for number, card, line in zip(LINES, cards, registry):
        if card.parent is not grid:
            raise ValueError(number+' must appear in the shared homepage grid')
        if number == 'A09':
            one((n for n in card.nodes() if n.attrs.get('id') == 'group-community'),
                'A09 heritage compatibility anchor')
        heading = one((n for n in card.nodes() if n.tag == 'h3'), number+' card heading')
        entry = one(links(heading), number+' card heading link')
        path, fragment = destination(site, 'index.html', entry)
        card_targets.append((path, fragment))
        routes = {route['path'] for route in line['routes']} - {DIRECTORY}
        if number in major_entries:
            valid = (path, fragment) == major_entries[number]
        elif number in {'A06', 'A08'} and use_topic_groups:
            valid = path == DIRECTORY and fragment == 'topic-line-'+number.lower()
        elif number in {'A06', 'A08'}:
            valid = path == 'achievements/index.html' and fragment == 'line-'+number.lower()
        elif number == 'A09':
            valid = path == 'people/index.html' and fragment == ('' if use_topic_groups else 'a09-discipline')
        elif not use_topic_groups or number in {'A04', 'A07'}:
            valid = path in routes and fragment == number.lower()+'-contributions'
        else:
            valid = path in routes and not fragment
        label = entry.text()
        if not valid or not label or (label_location == 'heading' and not re.match(number+r'\b', label)):
            raise ValueError(number+' card heading must link to its own topic or achievement line')
        for ident, owner in LEGACY_ARCHIVES.items():
            if owner == number:
                one((n for n in card.nodes() if n.attrs.get('id') == ident), ident+' compatibility anchor')
    diagram = one((n for n in science.nodes() if n.attrs.get('id') == 'cq-lines-svg'),
                  'Research line diagram')
    diagram_targets = [destination(site, 'index.html', a) for a in links(diagram)
                       if 'card-link' in a.attrs.get('class', '').split()]
    if diagram_targets != card_targets:
        raise ValueError('Research diagram links must match the nine topic cards in order')
    return {'achievement_preview_lines': LINES[:8], 'heritage_entry': 'A09',
            'compatibility_anchors': ['topic-preview', 'overview', 'group-community', *LEGACY_ARCHIVES],
            'directory_layout': 'consolidated-homepage-cards'}


def inspect_home_diagram(site, science, registry, major_entries, *, set_line=True, porphyrin_line=True,
                         chapter_only=True, porphyrin_chapter_only=True, fluoromonomer_line=True,
                         pftb_line=True, refrigerant_line=True, direct_lines=True):
    """Check the nine SVG links and former directory targets on the diagram-only homepage."""
    panel = one((n for n in science.nodes() if n.attrs.get('id') == 'lines-diagram-panel'),
                'Research diagram panel')
    if 'hidden' in panel.attrs or any(n.tag == 'article' or 'data-achievement-view' in n.attrs
                                     for n in science.nodes()):
        raise ValueError('The homepage must display the diagram without a second directory')
    diagram = one((n for n in panel.nodes() if n.attrs.get('id') == 'cq-lines-svg'), 'Research diagram')
    groups = [n for n in diagram.nodes() if n.attrs.get('class') == 'line-group']
    entries = [one((a for a in links(group) if a.attrs.get('class') == 'card-link'),
                   'Main link in each research line') for group in groups]
    if [n.attrs.get('id') for n in entries] != ['line-'+n.lower() for n in LINES]:
        raise ValueError('The diagram must retain all nine line anchors in order')
    aliases = {**LEGACY_ARCHIVES, 'group-community': 'A09', 'record-publication-index': 'A09',
               'record-fluorinated-ionic-liquids': 'A08'}
    if direct_lines:
        if [len(links(group)) for group in groups] != [7, 7, 8, 8, 9, 9, 7, 15, 17]:
            raise ValueError('Research lines require 70 research links and 17 heritage links')
        connectors = [n for n in diagram.nodes() if n.attrs.get('class') == 'flow-line']
        if [n.attrs.get('marker-end') for n in connectors] != ['url(#cq-lines-arrow)', None,
                                                              'url(#cq-lines-arrow)', 'url(#cq-lines-arrow)']:
            raise ValueError('Only the common precursor link must be undirected')
    titles = []
    materials = {
        '含氟小环': 'topics/fluorinated-small-rings/index.html#record-small-rings',
        '脱氧氟化': 'topics/deoxyfluorination/index.html#a08-deep-reading',
        '氟磺酰化': 'topics/sulfonyl-fluoride/index.html#topic-sulfonyl-fluoride',
        '表面活性剂': 'topics/sulfonyl-fluoride/index.html#a08-surfactants',
        '含氟离子液体': 'achievements/index.html#record-fluorinated-ionic-liquids',
        '内侧碳氟烷基化': ('topics/fluoroporphyrins/expansion.html#a08-inner-carbon' if direct_lines
                         else 'topics/fluoroporphyrins/index.html#a08-inner-carbon'),
    }
    subtopics = {}
    subtopic_count = 0
    for group, entry, line in zip(groups, entries, registry):
        number = line['id']
        title = one((n for n in entry.nodes() if n.attrs.get('class') in
                     {'card-title', 'card-title-lg', 'heritage-title'}), number+' diagram title')
        period = one((n for n in entry.nodes() if n.attrs.get('class') in
                      {'card-kicker', 'heritage-kicker'}), number+' diagram chronology')
        label = entry.attrs.get('aria-label', '')
        if (not title.text() or not period.text() or not label.startswith(title.text())
                or re.search(r'\bA0[1-9]\b', group.text()+' '+label)):
            raise ValueError(number+' must have a named diagram link without visible numbering')
        titles.append(title.text())
        path, fragment = destination(site, 'index.html', entry)
        routes = {route['path'] for route in line['routes']} - {DIRECTORY}
        if number in major_entries:
            valid = (path, fragment) == major_entries[number]
        elif number == 'A09':
            valid = (path, fragment) == ('people/index.html', '')
        else:
            expected = number.lower()+'-contributions' if number in {'A04', 'A07'} else ''
            valid = path in routes and fragment == expected
        if not valid:
            raise ValueError(number+' diagram link must open its own topic')
        for ident, owner in aliases.items():
            if owner == number:
                one((n for n in (group, *group.nodes()) if n.attrs.get('id') == ident), ident+' compatibility anchor')
        children = [a for a in links(group) if a is not entry]
        if not children or any(links(a) for a in links(group)):
            raise ValueError(number+' requires independent, non-nested subtopic links')
        if chapter_only and number in ('A04', 'A07'):
            auxiliary = 3 if number == 'A04' and direct_lines else 2
            if len(children) != 4 + auxiliary or any('figure-link' in a.attrs.get('class', '').split() for a in children):
                raise ValueError(number+' requires four chapters and its auxiliary links')
        if direct_lines and number in DIRECT_LINE_TARGETS:
            expected = DIRECT_LINE_TARGETS[number]
            if tuple(a.attrs['href'] for a in children) != expected:
                raise ValueError(number+' chapter, story and reference links must match the direct destinations')
            routes.update(href.partition('#')[0] for href in expected if href.startswith('topics/'))
        if number == 'A02' and fluoromonomer_line:
            expected = [(caption, FLUOROMONOMER_DIRECTORY + href) for caption, href in FLUOROMONOMER_LINKS]
            expected.insert(4, ('从裂解产物中分出六氟丙烯', 'people/stories/index.html#stories-st09'))
            if (title.text() != FLUOROMONOMER_TITLE or
                    [(a.text(), a.attrs['href']) for a in children] != expected or
                    children[4].attrs.get('id') != 'heritage-story-st09'):
                raise ValueError('A02 must link to its four chapters, cooperation story and references in order')
            routes.update(FLUOROMONOMER_PAGES)
        if number == 'A03' and pftb_line:
            actual = [(title.text(), entry.attrs['href'])]
            for a in children:
                caption = one((n for n in a.nodes() if n.tag == 'text'), 'A03 visible link caption')
                actual.append((caption.text(), a.attrs['href']))
            if (group.attrs.get('id') != 'case-pftb' or links(group)[0] is not entry
                    or period.text() != '1964 年收稿 · 1966 年发表' or actual != list(PFTB_LINKS)
                    or children[5].attrs.get('id') != 'pftb-story-st09'):
                raise ValueError('A03 must show its chronology and eight ordered PFtB links')
            routes.update(PFTB_PAGES)
        if number == 'A05' and refrigerant_line:
            if (group.attrs.get('id') != 'case-refrigerant' or title.text() != REFRIGERANT_TITLE
                    or tuple(a.attrs['href'] for a in links(group)) != REFRIGERANT_LINKS
                    or children[6].attrs.get('id') != 'heritage-story-st10'):
                raise ValueError('A05 requires its overview, four chapters, two tools, story and references')
            routes.update(REFRIGERANT_PAGES)
        if number == 'A04':
            # Before v317 the four chapter links were paired with numbered figures.
            chapters = (
                ('design', 'a04-design', 1),
                ('application', 'a04-industrial-use', 3),
                ('legacy', 'a04-science', 2),
                ('perspective', 'a04-perspective', 4),
            )
            chips = [a for a in children if 'story-link' not in a.attrs.get('class', '').split()]
            expected_chips = []
            for name, section, figure in chapters:
                chapter = f'topics/f53/{name}.html'
                expected_chips.append(f'{chapter}#{section}')
                if not chapter_only:
                    expected_chips.append(f'{chapter}#a04-scheme{figure}')
                routes.add(chapter)
            if [a.attrs['href'] for a in chips] != expected_chips:
                raise ValueError('F-53 chapter links do not match this version of the research diagram')
            if not chapter_only and [a.text() for a in chips[1::2]] != [f'图 {n}' for _, _, n in chapters]:
                raise ValueError('Historical F-53 figure numbers must match their respective chapters')
        if number == 'A07' and set_line:
            expected_links = [(label, f'{SET_DIRECTORY}{name}.html#{anchor}')
                              for label, name, anchor in SET_LINKS
                              if not chapter_only or not anchor.endswith('-figure')]
            actual = [(title.text(), entry.attrs['href'])]
            for a in children:
                caption = one((n for n in a.nodes() if n.tag == 'text'), 'A07 visible link caption')
                actual.append((caption.text(), a.attrs['href']))
            if group.attrs.get('id') != 'case-activation' or actual != expected_links:
                raise ValueError('A07 links do not match this version of the research diagram')
            routes.update(f'{SET_DIRECTORY}{name}.html' for _, name, _ in SET_LINKS)
        if number == 'A08':
            chips = [a for a in children if 'material-link' in a.attrs.get('class', '').split()]
            if [(a.text(), a.attrs['href']) for a in chips] != list(materials.items()):
                raise ValueError('Each of the six late-career research links must match its specific subject')
            if porphyrin_line:
                # v316 and v317 paired the four A08 chapters with six diagram shortcuts.
                expected = [(label, f'{PORPHYRIN_DIRECTORY}{name}.html#{anchor}')
                            for label, name, anchor in PORPHYRIN_LINKS
                            if not porphyrin_chapter_only or not label.startswith('图 ')]
                expected.extend(materials.items())
                expected.extend([('大須賀篤弘论文册', 'people/stories/index.html#stories-st23'),
                                 ('表面活性剂访谈', 'people/stories/index.html#stories-st08')])
                actual = []
                for a in children:
                    caption = one((n for n in a.nodes() if n.tag == 'text'), 'A08 visible link caption')
                    if ('figure-link' in a.attrs.get('class', '').split()) != caption.text().startswith('图 '):
                        raise ValueError('A08 figure labels must be independent figure links')
                    actual.append((caption.text(), a.attrs['href']))
                if (group.attrs.get('id') != 'case-porphyrin' or title.text() != PORPHYRIN_TITLE
                        or actual != expected):
                    raise ValueError('A08 links do not match this version of the research diagram')
                routes.update(PORPHYRIN_PAGES)
            routes.add('achievements/index.html')
        if number == 'A09':
            routes = {'people/index.html', 'people/sources/index.html'}
        for link in children:
            page, anchor = destination(site, 'index.html', link)
            if number == 'A09' and (page == 'people/sources/index.html' or link.text() == '学术档案'):
                if (link.text(), page, anchor) != ('学术档案', 'people/sources/index.html', 'a09-academic-archive'):
                    raise ValueError('The academic archive must open the bibliography directly')
            previous = subtopics.get((page, anchor))
            # The two lines share this one collaboration story through distinct SVG links.
            shared_story = (pftb_line and previous == 'A02' and number == 'A03'
                            and (page, anchor) == ('people/stories/index.html', 'stories-st09')
                            and link.attrs.get('id') == 'pftb-story-st09')
            if (not link.text() or not anchor or page not in routes | {'people/stories/index.html'}
                    or (previous and not shared_story)):
                raise ValueError(number+' has an incorrect or duplicate entry: '+link.text())
            subtopics[page, anchor] = number
            subtopic_count += 1
    return {'primary_line_labels': titles, 'label_location': 'names', 'supplemental_archives_nested': True,
            'achievement_preview_lines': LINES[:8], 'heritage_entry': 'A09',
            'compatibility_anchors': ['topic-preview', 'overview', *aliases],
            'directory_layout': 'interactive-diagram', 'subtopic_links': subtopic_count}


def inspect_navigation(root: Path = ROOT) -> dict:
    report = {'status': 'failed', 'scope': 'Nine-line ownership, directory links and supplemental archive hierarchy only',
              'errors': [], 'page_checks': [], 'network_calls': 0, 'new_quantum_calls': 0,
              'scientific_claims_reviewed': False, 'files_written': 0}
    site, pages = root/'site', {}

    def page(name):
        if name not in pages:
            pages[name] = NavigationPage((site/name).read_text('utf-8')).root
        return pages[name]

    def check(name, action):
        item = {'path': name, 'status': 'failed'}
        report['page_checks'].append(item)
        try:
            item.update(action(), status='passed')
        except (OSError, ValueError, KeyError, TypeError) as error:
            report['errors'].append(name+': '+str(error))

    try:
        labels = {**LABELS, **json.loads((root/LABEL_PATH).read_bytes()).get('current_labels', {})}

        def line_label(text, number, names_only):
            return text.startswith(labels[number]) if names_only else bool(re.match(number+r'\b', text))
        registry = json.loads((site/'data/achievement-lines.json').read_text('utf-8'))['lines']
        if [line['id'] for line in registry] != LINES:
            raise ValueError('The source registry must retain A01 through A09 in order')
        owners = {route['path']: line['id'] for line in registry for route in line['routes']
                  if route['path'].startswith('topics/') and route['path'] != DIRECTORY}
        if len(owners) != 11:
            raise ValueError('The source registry must identify the eleven detailed topics')

        # Historical reader-journey checks also inspect the earlier, linked group headings.
        use_topic_groups = (root/'provenance/platform-presentation.v123.json').is_file()
        set_line = root == ROOT or (root/'provenance/platform-presentation.v310.json').is_file()
        porphyrin_line = root == ROOT or (root/'provenance/platform-presentation.v316.json').is_file()
        chapter_only = root == ROOT or (root/'provenance/platform-presentation.v317.json').is_file()
        porphyrin_chapter_only = root == ROOT or (root/'provenance/platform-presentation.v318.json').is_file()
        fluoromonomer_line = root == ROOT or (root/'provenance/platform-presentation.v343.json').is_file()
        pftb_line = root == ROOT or (root/'provenance/platform-presentation.v347.json').is_file()
        direct_lines = root == ROOT or (root/'provenance/platform-presentation.v353.json').is_file()
        refrigerant_line = root == ROOT or (root/'provenance/platform-presentation.v352.json').is_file()
        major_entries = (HOMEPAGE_MAJOR_ENTRIES
                         if (root/'provenance/platform-presentation.v126.json').is_file() else {})

        def directory_check():
            directory = page(DIRECTORY)
            groups = [n for n in directory.nodes() if n.attrs.get('id', '').startswith('topic-line-')]
            names_only = any(n.attrs.get('data-line-labels') == 'names' for n in directory.nodes())
            if [n.attrs['id'] for n in groups] != ['topic-line-'+n.lower() for n in LINES]:
                raise ValueError('The topic directory must contain nine ordered groups A01 through A09')
            for line, group in zip(registry, groups):
                number = line['id']
                heading = one((n for n in group.nodes() if n.tag == 'h2'), number+' directory heading')
                if number in {'A06', 'A08'} and use_topic_groups:
                    heading_label = labels[number] if names_only else display_text(number)
                    if heading.text() != heading_label or links(heading):
                        raise ValueError(number+' directory heading must identify the whole line')
                else:
                    link = one(links(heading), number+' heading link')
                    if not line_label(link.text(), number, names_only) or destination(site, DIRECTORY, link) != ('index.html', 'line-'+number.lower()):
                        raise ValueError(number+' directory heading must link to its own homepage line')
                targets = {destination(site, DIRECTORY, a) for a in links(group)}
                for route in line['routes']:
                    if route['path'] in owners or route['path'] == 'pftb/index.html':
                        if not any(target[0] == route['path'] for target in targets):
                            raise ValueError(number+' directory omits its topic '+route['path'])
                if number == 'A09' and not targets & {('achievements/index.html', 'heritage-line-a09'),
                        ('achievements/index.html', 'record-publication-index'), ('index.html', 'record-publication-index')}:
                    raise ValueError('A09 requires a link to its actual heritage materials')
            return {'line_groups': LINES, 'PFtB_in_A03': True, 'A09_material_entry': True}

        check(DIRECTORY, directory_check)
        if set_line:
            if owners.get(SET_DIRECTORY+'index.html') != 'A07':
                raise ValueError('The SET overview must remain registered to A07')
            for _, name, _ in SET_LINKS:
                if owners.setdefault(f'{SET_DIRECTORY}{name}.html', 'A07') != 'A07':
                    raise ValueError('An A07 chapter belongs to another research line')
        if porphyrin_line:
            if owners.get(PORPHYRIN_DIRECTORY+'index.html') != 'A08':
                raise ValueError('The fluoroporphyrin overview must remain registered to A08')
            for name in PORPHYRIN_PAGES:
                if owners.setdefault(name, 'A08') != 'A08':
                    raise ValueError('An A08 chapter belongs to another research line')
        if fluoromonomer_line:
            if owners.get(FLUOROMONOMER_DIRECTORY+'index.html') != 'A02':
                raise ValueError('The fluoromonomer overview must remain registered to A02')
            for name in FLUOROMONOMER_PAGES:
                if owners.setdefault(name, 'A02') != 'A02':
                    raise ValueError('An A02 chapter belongs to another research line')
        if pftb_line:
            for name in PFTB_PAGES:
                if owners.setdefault(name, 'A03') != 'A03':
                    raise ValueError('A PFtB page belongs to another research line')
            for _, href in PFTB_LINKS[1:]:
                name, _, anchor = href.partition('#')
                one((n for n in page(name).nodes() if n.attrs.get('id') == anchor), href)
        if refrigerant_line:
            if owners.get(REFRIGERANT_LINKS[0]) != 'A05':
                raise ValueError('The refrigerant overview must remain registered to A05')
            for name in REFRIGERANT_PAGES:
                if owners.setdefault(name, 'A05') != 'A05':
                    raise ValueError('A refrigerant page belongs to another research line')
            for href in REFRIGERANT_LINKS[1:]:
                name, _, anchor = href.partition('#')
                one((n for n in page(name).nodes() if n.attrs.get('id') == anchor), href)
        for name, owner in owners.items():
            def topic_check(name=name, owner=owner):
                anchors = links(page(name))
                belonging = one((a for a in anchors if '所属成果线' in a.text()), 'Topic ownership link')
                if owner == 'A07' and set_line:
                    overview = name == SET_DIRECTORY+'index.html'
                    prefix = '所属成果线：' if overview else '所属成果线 · '
                    if (belonging.text() != prefix+SET_TITLE
                            or destination(site, name, belonging) != ('index.html', 'line-a07')):
                        raise ValueError('A07 ownership must use its full title and line-a07 anchor')
                    indexes = [a for a in anchors if '完整科研脉络' in a.text()]
                    labels_expected = (['完整科研脉络'] if overview else []) + ['返回完整科研脉络']
                    if ([a.text() for a in indexes] != labels_expected or
                            any(destination(site, name, a) != ('index.html', 'case-activation') for a in indexes)):
                        raise ValueError('All A07 research-line returns must link to case-activation')
                    return {'achievement_line': owner, 'directory_links_checked': len(indexes)}
                if fluoromonomer_line and owner == 'A02' and name.startswith(FLUOROMONOMER_DIRECTORY):
                    valid_labels = {f'所属成果线：{FLUOROMONOMER_TITLE}'}
                elif pftb_line and owner == 'A03':
                    valid_labels = {f'所属成果线：{PFTB_TITLE}'}
                elif porphyrin_line and owner == 'A08' and name.startswith(PORPHYRIN_DIRECTORY):
                    valid_labels = {f'所属成果线：{PORPHYRIN_TITLE}'}
                else:
                    owner_name = labels.get(owner, LABELS[owner])
                    valid_labels = {f'所属成果线 {owner}（{owner_name}）', f'所属成果线：{owner_name}'}
                if (belonging.text() not in valid_labels
                        or destination(site, name, belonging) != ('index.html', 'line-'+owner.lower())):
                    raise ValueError('Topic ownership must match source registry '+owner)
                index_label, index_target = '专题索引', (DIRECTORY, '')
                if any(a.text() == '返回完整科研脉络' for a in anchors):
                    index_label, index_target = '完整科研脉络', ('index.html', 'achievement-lines-preview')
                indexes = [a for a in anchors if index_label in a.text()]
                if len(indexes) < 2 or not any(a.text().startswith('返回'+index_label) for a in indexes):
                    raise ValueError('Both topic index and return-to-index entries are required')
                if any(destination(site, name, a) != index_target for a in indexes):
                    raise ValueError('Every topic-index entry must lead to the real directory')
                return {'achievement_line': owner, 'directory_links_checked': len(indexes)}
            check(name, topic_check)

        for name in ('index.html', 'achievements/index.html'):
            def overview_check(name=name):
                overview = page(name)
                names_only = any(
                    n.attrs.get('id') == 'achievement-detail' and n.attrs.get('data-line-labels') == 'names'
                    for n in overview.nodes())
                diagram_only = name == 'index.html' and any(
                    n.attrs.get('id') == 'achievement-lines-preview' and 'data-diagram-only' in n.attrs
                    for n in overview.nodes())
                result = {} if diagram_only else inspect_line_numbering(
                    site/name, label_location='names' if names_only else 'auto')
                legacy_navs = [n for n in overview.nodes() if n.tag == 'nav'
                               and n.attrs.get('aria-label') == '按九条成果线查阅专题']
                if legacy_navs:
                    legacy_nav = one(legacy_navs, 'Legacy nine-line topic navigation')
                    legacy_links = links(legacy_nav)
                    expected = [(DIRECTORY, 'topic-line-'+number.lower()) for number in LINES]
                    actual = [destination(site, name, link) for link in legacy_links]
                    if len(legacy_links) != len(LINES) or actual != expected:
                        raise ValueError('Legacy topic navigation must retain the ordered A01–A09 directory links')
                    if any(not line_label(link.text(), number, names_only)
                           for number, link in zip(LINES, legacy_links)):
                        raise ValueError('Legacy topic navigation labels must retain the ordered A01–A09 entries')
                    result.update({'directory_layout': 'legacy-nine-line',
                                   'topic_directory_lines': LINES})
                    return result
                science = one((n for n in overview.nodes() if n.attrs.get('id') == 'achievement-lines-preview'), 'Achievement-line preview')
                for ident in ('topic-preview', 'overview'):
                    anchor = one((n for n in overview.nodes() if n.attrs.get('id') == ident), ident+' compatibility anchor')
                    if science not in set(anchor.ancestors()):
                        raise ValueError(ident+' must remain inside the retained achievement-line preview')
                if name == 'index.html' and 'home-research-lines' in science.attrs.get('class', '').split():
                    if diagram_only:
                        if pftb_line:
                            refs = one((n for n in overview.nodes() if n.tag == 'nav' and
                                        'home-reference-topics' in n.attrs.get('class', '').split()),
                                       'Homepage reference index')
                            ref = one((a for a in links(refs) if a.attrs['href'].startswith('pftb/')),
                                      'A03 reference index entry')
                            if ref.text() != PFTB_TITLE or ref.attrs['href'] != PFTB_LINKS[-1][1]:
                                raise ValueError('The A03 reference entry must open the PFtB references')
                        if refrigerant_line:
                            refs = one((n for n in overview.nodes() if n.tag == 'nav' and
                                        'home-reference-topics' in n.attrs.get('class', '').split()),
                                       'Homepage reference index')
                            ref = one((a for a in links(refs) if a.attrs['href'].startswith('topics/refrigerants/')),
                                      'A05 reference index entry')
                            if ref.text() != REFRIGERANT_TITLE or ref.attrs['href'] != REFRIGERANT_LINKS[-1]:
                                raise ValueError('The A05 reference entry must open the refrigerant references')
                        if direct_lines:
                            expected = [DIRECT_LINE_TARGETS['A01'][-1],
                                        FLUOROMONOMER_DIRECTORY+'references.html#public-references',
                                        PFTB_LINKS[-1][1], DIRECT_LINE_TARGETS['A04'][-1],
                                        REFRIGERANT_LINKS[-1], DIRECT_LINE_TARGETS['A06'][-1],
                                        SET_DIRECTORY+'references.html#public-references',
                                        PORPHYRIN_DIRECTORY+'references.html#public-references']
                            if [a.attrs['href'] for a in links(refs)][:8] != expected:
                                raise ValueError('Homepage reference links must open the eight bibliographies directly')
                        return inspect_home_diagram(site, science, registry, major_entries,
                                                    set_line=set_line, porphyrin_line=porphyrin_line,
                                                    chapter_only=chapter_only,
                                                    porphyrin_chapter_only=porphyrin_chapter_only,
                                                    fluoromonomer_line=fluoromonomer_line, pftb_line=pftb_line,
                                                    refrigerant_line=refrigerant_line, direct_lines=direct_lines)
                    result.update(inspect_home_line_cards(site, science, registry, use_topic_groups, major_entries,
                                                          label_location=result['label_location']))
                    return result
                nav = one((n for n in science.nodes() if n.tag == 'nav' and n.attrs.get('aria-label') == '八条科研成果线主要贡献'), 'Eight-line achievement navigation')
                anchors = links(nav)
                if len(anchors) != 8 or any(not line_label(a.text(), number, names_only) for number, a in zip(LINES[:8], anchors)):
                    raise ValueError('Achievement preview must retain the ordered A01–A08 entries')
                community = one((n for n in science.nodes() if n.attrs.get('id') == 'group-community'), 'A09 heritage entry')
                community_link = one(links(community), 'A09 heritage link')
                if not line_label(community_link.text(), 'A09', names_only) or destination(site, name, community_link) != (name, 'line-a09'):
                    raise ValueError('Achievement preview must retain the A09 heritage entry')
                directory_link = one((a for a in links(science) if a.text() == '打开完整专题目录'), 'Complete topic-directory link')
                if destination(site, name, directory_link) != (DIRECTORY, ''):
                    raise ValueError('Complete topic-directory link must lead to the real directory')
                result.update({'achievement_preview_lines': LINES[:8], 'heritage_entry': 'A09',
                               'compatibility_anchors': ['topic-preview', 'overview'],
                               'directory_layout': 'compact-achievement-preview'})
                if name == 'index.html':
                    for ident, owner in LEGACY_ARCHIVES.items():
                        archive = one((n for n in overview.nodes() if n.attrs.get('id') == ident), ident)
                        if archive.tag != 'details' or 'open' in archive.attrs or not any(n.attrs.get('id') == 'line-'+owner.lower() for n in archive.ancestors()):
                            raise ValueError(ident+' must be a collapsed supplemental archive within '+owner)
                        if any(re.fullmatch(r'0[1-6]', n.text()) for n in archive.nodes()
                               if {'num', 'case-side'} & set(n.attrs.get('class', '').split())):
                            raise ValueError(ident+' retains a competing bare 01–06 label')
                    result['legacy_archives_nested'] = len(LEGACY_ARCHIVES)
                return result
            check(name, overview_check)
    except (OSError, ValueError, KeyError, TypeError) as error:
        report['errors'].append(str(error))
    report['status'] = 'failed' if report['errors'] else 'passed'
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, help='New optional JSON evidence file')
    args = parser.parse_args()
    report = inspect_navigation()
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with args.output.open('x', encoding='utf-8', newline='\n') as stream:
            json.dump(report, stream, ensure_ascii=False, indent=2)
            stream.write('\n')
    print(json.dumps({'status': report['status'], 'pages_checked': len(report['page_checks']),
                      'errors': report['errors']}, ensure_ascii=False))
    return 0 if report['status'] == 'passed' else 1


if __name__ == '__main__':
    raise SystemExit(main())
