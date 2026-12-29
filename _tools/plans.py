# The three plans (owner's "Three tier pricing from $297", Dec 29, 2026). One source for the homepage and /pricing/.
# Change them here, then run: python3 _tools/gen_pricing.py   (it rebuilds /pricing/ and the homepage cards)
# Extra rules from the owner in chat: the first plan also includes AEO, website maintenance (Dec 29) and the AI receptionist, 24/7 (Dec 30).
PLANS = [
 dict(name='Standard', line='Stop losing the leads you already get', price=297, pre='', note='$0 setup. Cancel anytime.', cta='Start with Standard',
      items=['<b>AI receptionist</b> that answers calls 24/7', '<b>Website</b> built to get you calls', '<b>SEO and AEO</b> basics', '<b>Maintenance</b> and hosting',
             '<b>Missed call text back</b>, day and night', '<b>One inbox</b> for every lead', '<b>Review requests</b> after each job',
             '<b>Bonus:</b> I follow up old quotes'],
      promise='Every missed call gets a text within 60 seconds, or that month is free.'),
 dict(name='Premium', line='New leads every month', price=997, pre='', note='$0 setup. Plus your ad budget, from $1,500 a month.', cta='Get Premium',
      items=['Everything in <b>Standard</b>', '<b>Google or Meta ads</b>, run for you', '<b>Landing page</b>, quote form and web chat',
             '<b>14 days of follow-up</b> on every lead', '<b>Weekly report</b> every Monday', '<b>Monthly strategy call</b>'],
      promise='We set your lead number together. If you don’t have it in 90 days, you pay no fee until you do.'),
 dict(name='Custom', line='Your whole growth system, run for you', price=2497, pre='From', note='Setup from $1,500. Plus your ad budget, from $3,000 a month.', cta='Book a free call',
      items=['Everything in <b>Premium</b>', '<b>Google and Meta ads</b> together', '<b>AI that texts and chats back</b>', '<b>Full local SEO</b>, new pages every month',
             '<b>Past customer campaigns</b>', '<b>Your software</b>, connected'],
      promise='A booked-estimate target we set together.'),
]
TICK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12l5 5L20 7"/></svg>'

def cards(link, attrs='', tag='h3'):
    out = ''
    for k, p in enumerate(PLANS):
        mid = k == 1
        out += f'''<div class="fplan{' fplan--mid' if mid else ''}" data-tier="{k}">{'<span class="fplan__tag">Recommended</span>' if mid else ''}<{tag}>{p['name']}</{tag}><p class="fplan__s">{p['line']}</p>
<div class="fplan__p">{f"<small>{p['pre']}</small>" if p['pre'] else ''}<b>${p['price']:,}</b><span>/month</span></div><p class="fplan__n">{p['note']}</p>
<a class="btn {'btn--w' if mid else 'btn--ghost'}" href="{link}"{attrs} data-plan-cta="{p['name']}">{p['cta']}</a>
<ul>{''.join(f'<li>{TICK}<span>{i}</span></li>' for i in p['items'])}</ul>
<p class="fplan__g"><b>My promise</b>{p['promise']}</p></div>
'''
    return f'<div class="fplans">\n{out}</div>\n' + UP

UP = '''<div class="fup"><div><small>Example Standard report</small><b>14 leads saved this month</b></div><div class="fup__b" aria-hidden="true"><i class="r" style="flex:9">9 calls answered</i><i style="flex:5">5 old quotes</i></div><div><b>Want more? Premium brings new ones.</b><small>Move up and your last $297 comes off your first Premium month.</small></div></div>'''
