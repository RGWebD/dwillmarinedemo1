# -*- coding: utf-8 -*-
"""Every photo slot on the public site, grouped for /admin."""
import json, os
from data import SERVICES, AREAS, CATS
PH = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'photos.json')))

HERO_SLIDES = ['f003', 'f093', 'f033', 'f060', 'f052', 'f091']
HOME_TEASERS = [
    ('gallery', 'gallery.html', 'f092', 'Front page teaser card: Walk the dock (opens the Gallery)'),
    ('areas', 'areas.html', 'f043', 'Front page teaser card: Home waters (opens Service area)'),
    ('about', 'about.html', 'p01', 'Front page teaser card: Family owned (opens About)'),
]
AREA_PHOTOS = {'clay': 'f063', 'bradford': 'f045', 'alachua': 'f051', 'putnam': 'f035'}
PAGE_HEROES = {
    'services.html': ('f095', 'Services overview page: photo in the framed slip at the top'),
    'gallery.html': ('f033', 'Gallery page: photo in the framed slip at the top'),
    'reviews.html': ('f092', 'Reviews page: photo in the framed slip at the top'),
    'about.html': ('p01', 'About page: photo in the framed slip at the top'),
    'areas.html': ('f043', 'Service area page: photo in the framed slip at the top'),
    'faq.html': ('f072', 'FAQ page: photo in the framed slip at the top'),
    'contact.html': ('f055', 'Contact page: photo in the framed slip at the top'),
}


def gallery_keys():
    order = [c for c, _ in CATS[1:]]
    return sorted(PH, key=lambda k: (order.index(PH[k]['cat']), k))


def service_recent(s):
    gal = [k for k, v in PH.items() if v['cat'] == s['cat'] and k not in (s['hero'], s['photo'])][:8]
    if s['slug'] == 'rebuilds-repairs':
        gal = [k for k in ['f071', 'f072', 'f074', 'f010', 'f016', 'f004', 'f005', 'f056', 'f017'] if k not in (s['hero'], s['photo'])][:8]
    return gal


def photo_src(k, size=None):
    p = PH[k]
    s = size if size in p['sizes'] else p['sizes'][-1]
    return f'img/{k}-{s}.webp'


def photo_record(k):
    p = PH[k]
    big = p['sizes'][-1]
    small = p['sizes'][0]
    w = p['tw'][-1]
    h = round(p['h'] * w / p['w'])
    srcset = ', '.join(f'img/{k}-{s}.webp {tw}w' for s, tw in zip(p['sizes'], p['tw']))
    return {
        'key': k,
        'cat': p['cat'],
        'alt': p['alt'],
        'w': w,
        'h': h,
        'src': photo_src(k, big),
        'srcSmall': photo_src(k, small),
        'srcset': srcset,
        'sizes': p['sizes'],
    }


def slot(slot_id, key, label, page, kind='single', list_id=None, cat=None):
    rec = photo_record(key)
    return {
        'id': slot_id,
        'key': key,
        'label': label,
        'page': page,
        'kind': kind,
        'listId': list_id,
        'cat': cat if cat is not None else rec['cat'],
        'alt': rec['alt'],
        'src': rec['src'],
        'srcSmall': rec['srcSmall'],
        'srcset': rec['srcset'],
        'w': rec['w'],
        'h': rec['h'],
    }


def catalog():
    photos = {k: photo_record(k) for k in PH}
    lists = {
        'home.hero': list(HERO_SLIDES),
        'gallery': gallery_keys(),
    }
    for s in SERVICES:
        lists[f'service.{s["slug"]}.recent'] = service_recent(s)

    sections = []

    home_groups = [
        {
            'id': 'home.hero',
            'heading': 'Front page hero: boat-lift photo carousel',
            'help': 'These photos rotate in the boat-lift frame on the right side of the Front Page.',
            'kind': 'list',
            'listId': 'home.hero',
            'page': 'index.html',
            'allowAdd': True,
            'slots': [
                slot(f'home.hero.{i}', k, f'Front page hero carousel, photo {i+1} of {len(HERO_SLIDES)}', 'index.html', 'list', 'home.hero')
                for i, k in enumerate(HERO_SLIDES)
            ],
        },
        {
            'id': 'home.services',
            'heading': 'Front page service cards',
            'help': 'These photos sit on the five service cards under “Everything we build on the water.”',
            'kind': 'singles',
            'page': 'index.html',
            'slots': [
                slot(f'home.service.{s["slug"]}', s['photo'], f'Front page service card: {s["name"]}', 'index.html')
                for s in SERVICES
            ],
        },
        {
            'id': 'home.teasers',
            'heading': 'Front page “See more” cards',
            'help': 'These photos sit on the three cards near the bottom of the Front Page.',
            'kind': 'singles',
            'page': 'index.html',
            'slots': [slot(f'home.teaser.{tid}', k, label, 'index.html') for tid, _h, k, label in HOME_TEASERS],
        },
    ]
    sections.append({
        'id': 'home',
        'heading': 'These are the photos on the Front Page',
        'page': 'index.html',
        'groups': home_groups,
    })

    gal_keys = gallery_keys()
    sections.append({
        'id': 'gallery',
        'heading': 'These are the photos in the Gallery',
        'page': 'gallery.html',
        'groups': [
            {
                'id': 'gallery.hero',
                'heading': 'Gallery page top photo',
                'help': 'This photo sits in the framed slip at the top of the Gallery page.',
                'kind': 'singles',
                'page': 'gallery.html',
                'slots': [slot('gallery.hero', PAGE_HEROES['gallery.html'][0], PAGE_HEROES['gallery.html'][1], 'gallery.html')],
            },
            {
                'id': 'gallery.items',
                'heading': 'Gallery photo grid',
                'help': 'These are every photo in the Gallery grid. You can add, remove, reorder, and change the category filter.',
                'kind': 'list',
                'listId': 'gallery',
                'page': 'gallery.html',
                'allowAdd': True,
                'hasCategory': True,
                'slots': [
                    slot(f'gallery.item.{k}', k, f'Gallery photo: {PH[k]["alt"]}', 'gallery.html', 'list', 'gallery', PH[k]['cat'])
                    for k in gal_keys
                ],
            },
        ],
    })

    sections.append({
        'id': 'services',
        'heading': 'These are the photos on the Services overview page',
        'page': 'services.html',
        'groups': [
            {
                'id': 'services.hero',
                'heading': 'Services overview top photo',
                'help': 'This photo sits in the framed slip at the top of the Services page.',
                'kind': 'singles',
                'page': 'services.html',
                'slots': [slot('services.hero', PAGE_HEROES['services.html'][0], PAGE_HEROES['services.html'][1], 'services.html')],
            },
            {
                'id': 'services.cards',
                'heading': 'Services overview service cards',
                'help': 'These photos sit on the five service cards on the Services page.',
                'kind': 'singles',
                'page': 'services.html',
                'slots': [
                    slot(f'services.card.{s["slug"]}', s['photo'], f'Services page card: {s["name"]}', 'services.html')
                    for s in SERVICES
                ],
            },
        ],
    })

    for s in SERVICES:
        recent = service_recent(s)
        page = f'services/{s["slug"]}.html'
        sections.append({
            'id': f'service.{s["slug"]}',
            'heading': f'These are the photos on the {s["name"]} page',
            'page': page,
            'groups': [
                {
                    'id': f'service.{s["slug"]}.hero',
                    'heading': f'{s["name"]} page top photo',
                    'help': f'This photo sits in the framed slip at the top of the {s["name"]} page.',
                    'kind': 'singles',
                    'page': page,
                    'slots': [slot(f'service.{s["slug"]}.hero', s['hero'], f'{s["name"]} page top photo', page)],
                },
                {
                    'id': f'service.{s["slug"]}.feature',
                    'heading': f'{s["name"]} page feature photo',
                    'help': f'This photo sits beside “When to call us” on the {s["name"]} page.',
                    'kind': 'singles',
                    'page': page,
                    'slots': [slot(f'service.{s["slug"]}.feature', s['photo'], f'{s["name"]} page feature photo next to “When to call us”', page)],
                },
                {
                    'id': f'service.{s["slug"]}.recent',
                    'heading': f'{s["name"]} page recent work photos',
                    'help': f'These photos appear in the “Recent work” row on the {s["name"]} page.',
                    'kind': 'list',
                    'listId': f'service.{s["slug"]}.recent',
                    'page': page,
                    'allowAdd': True,
                    'slots': [
                        slot(f'service.{s["slug"]}.recent.{i}', k, f'{s["name"]} recent work photo {i+1} of {len(recent)}', page, 'list', f'service.{s["slug"]}.recent')
                        for i, k in enumerate(recent)
                    ],
                },
            ],
        })

    sections.append({
        'id': 'about',
        'heading': 'These are the photos on the About page',
        'page': 'about.html',
        'groups': [{
            'id': 'about.hero',
            'heading': 'About page top photo',
            'help': 'This photo sits in the framed slip at the top of the About page.',
            'kind': 'singles',
            'page': 'about.html',
            'slots': [slot('about.hero', PAGE_HEROES['about.html'][0], PAGE_HEROES['about.html'][1], 'about.html')],
        }],
    })
    sections.append({
        'id': 'reviews',
        'heading': 'These are the photos on the Reviews page',
        'page': 'reviews.html',
        'groups': [{
            'id': 'reviews.hero',
            'heading': 'Reviews page top photo',
            'help': 'This photo sits in the framed slip at the top of the Reviews page.',
            'kind': 'singles',
            'page': 'reviews.html',
            'slots': [slot('reviews.hero', PAGE_HEROES['reviews.html'][0], PAGE_HEROES['reviews.html'][1], 'reviews.html')],
        }],
    })
    sections.append({
        'id': 'areas',
        'heading': 'These are the photos on the Service area page',
        'page': 'areas.html',
        'groups': [
            {
                'id': 'areas.hero',
                'heading': 'Service area page top photo',
                'help': 'This photo sits in the framed slip at the top of the Service area page.',
                'kind': 'singles',
                'page': 'areas.html',
                'slots': [slot('areas.hero', PAGE_HEROES['areas.html'][0], PAGE_HEROES['areas.html'][1], 'areas.html')],
            },
            {
                'id': 'areas.cards',
                'heading': 'Service area county photos',
                'help': 'These photos sit beside each county write-up on the Service area page.',
                'kind': 'singles',
                'page': 'areas.html',
                'slots': [
                    slot(f'areas.{a["id"]}', AREA_PHOTOS[a['id']], f'Service area photo: {a["name"]}', 'areas.html')
                    for a in AREAS
                ],
            },
        ],
    })
    sections.append({
        'id': 'faq',
        'heading': 'These are the photos on the FAQ page',
        'page': 'faq.html',
        'groups': [{
            'id': 'faq.hero',
            'heading': 'FAQ page top photo',
            'help': 'This photo sits in the framed slip at the top of the FAQ page.',
            'kind': 'singles',
            'page': 'faq.html',
            'slots': [slot('faq.hero', PAGE_HEROES['faq.html'][0], PAGE_HEROES['faq.html'][1], 'faq.html')],
        }],
    })
    sections.append({
        'id': 'contact',
        'heading': 'These are the photos on the Contact page',
        'page': 'contact.html',
        'groups': [{
            'id': 'contact.hero',
            'heading': 'Contact page top photo',
            'help': 'This photo sits in the framed slip at the top of the Contact page.',
            'kind': 'singles',
            'page': 'contact.html',
            'slots': [slot('contact.hero', PAGE_HEROES['contact.html'][0], PAGE_HEROES['contact.html'][1], 'contact.html')],
        }],
    })

    return {
        'version': 1,
        'repo': 'RGWebD/dwillmarinedemo1',
        'cats': [{'id': k, 'label': t} for k, t in CATS],
        'photos': photos,
        'lists': lists,
        'sections': sections,
    }


def all_slot_ids():
    ids = []
    for sec in catalog()['sections']:
        for g in sec['groups']:
            for s in g['slots']:
                ids.append(s['id'])
    return ids
