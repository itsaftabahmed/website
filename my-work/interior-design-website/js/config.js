/* Everything you are likely to change lives here. Prices are samples: replace them with your own. */
window.SITE = {
  /* After changing brand, city, email or phone, run: node tools/build.mjs */
  brand: 'Cushy Interiors',
  city: 'Austin',
  locale: 'en-US',
  currency: 'USD',
  email: 'hello@cushy.example',
  phone: '(512) 555-0142',

  /* Where enquiries go. Paste a form or webhook URL that accepts JSON (Formspree, Make, Zapier, your CRM).
     While this is empty the form shows a summary to copy and says nothing was sent. */
  leadEndpoint: '',

  /* ZIP code -> neighbourhood */
  areas: {
    '78701': 'Downtown', '78702': 'East Austin', '78703': 'Clarksville', '78704': 'Zilker',
    '78723': 'Mueller', '78731': 'Northwest Hills', '78745': 'South Austin', '78751': 'Hyde Park', '78757': 'Crestview',
  },
  visitDays: [1, 2, 3, 4, 5, 6], // Monday to Saturday
  visitLeadDays: 3,
  closed: ['01-01', '07-04', '12-24', '12-25'], // month-day, never offered as a visit date

  /* plan = design price up to `included` sq ft, extra = price per sq ft above that,
     goods = low and high furniture budget per sq ft */
  included: 120,
  /* photo: a 4:3 picture, about 1400 px wide. says: Cushy's line when the room is tapped */
  rooms: {
    living:  { name: 'Living room', tag: 'Most asked for', says: 'My favorite spot!',  photo: 'assets/photos/living.jpg', plan: 590, extra: 2.2, size: 220, goods: [18, 38], text: 'Sort the layout, seating and lamps so the whole room gets used.' },
    bedroom: { name: 'Bedroom', tag: 'Sleep better', says: 'So… sleepy…', photo: 'assets/photos/bedroom.jpg', plan: 490, extra: 1.8, size: 160, goods: [14, 30], text: 'Calm colors, real storage and light you can turn down.' },
    kitchen: { name: 'Kitchen', tag: 'Cook and sit', says: 'What’s cooking?', photo: 'assets/photos/kitchen.jpg', plan: 890, extra: 3.5, size: 180, goods: [60, 140], text: 'Cabinets, counters and tiles planned around how you cook.' },
    office:  { name: 'Home office', tag: 'Work from home', says: 'On a call. One sec!', photo: 'assets/photos/office.jpg', plan: 420, extra: 1.8, size: 120, goods: [12, 26], text: 'A desk that fits, less clutter and a good video-call wall.' },
    kids:    { name: 'Kids’ room', tag: 'Grows with them', says: 'Can I play too?', photo: 'assets/photos/kids.jpg', plan: 450, extra: 1.8, size: 130, goods: [10, 22], text: 'Play now, homework later. Storage they can reach on their own.' },
    dining:  { name: 'Dining room', tag: 'Seats for all', says: 'Save me a seat!', photo: 'assets/photos/dining.jpg', plan: 480, extra: 1.9, size: 150, goods: [12, 28], text: 'The right table, enough chairs and a lamp at the right height.' },
  },
  scopes: {
    plan:  { name: 'Interior design plan', note: 'Room layout, colors and a furniture list' },
    order: { name: 'Plan + ordering', note: 'We also buy and track the furniture' },
    full:  { name: 'Full makeover',   note: 'We also paint, build and place it all' },
  },

  ordering: { base: 240, per: 0.8 },
  install:  { base: 460, per: 1.6 },

  /* wall and sofa colors for the paint preview: name, color, what Cushy says */
  paints: [
    ['Sky blue', '#7fabea', 'Sky blue! Deep breath.'], ['Sunny yellow', '#ffcf45', 'Hello, sunshine!'], ['Plaster pink', '#f5b3b4', 'Pink! Good pick.'],
    ['Bottle green', '#14705a', 'Green. Very fancy.'], ['Aubergine', '#6a3557', 'Ooh, dramatic!'], ['Chalk', '#f7f1e6', 'Clean and calm.'],
  ],
  sofas: [['Tangerine', '#ff8a3c', 'Hey, that’s my color!'], ['Berry', '#96304c', 'Berry nice.'], ['Moss', '#7fae80', 'Moss. So soft.'], ['Oat', '#f6ead9', 'No red wine near me!']],
};
