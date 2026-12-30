# Generates /industries/ (hub + one page per industry) and /privacy/.
# Edit the I list below, then run: python3 _tools/gen_industries.py
import json, os, html, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chrome
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
U = 'https://iamaftabahmed.com/'
src = open(f'{ROOT}/services/ai-automation/index.html').read()
TRACK_HEAD = src[src.index('<head>') + 6:src.index('<title>')].strip('\n')   # GA4, GTM, Pixel, Clarity, conversion events
TRACK_BODY = src[src.index('<body>') + 6:re.search(r'<div class=\"ann\">|<header', src).start()].strip('\n')  # GTM noscript
ICON = '/favicon.svg' 
e = lambda t: html.escape(t, quote=False)

SV = {'ai': ('AI automation & AI chatbots', 'services/ai-automation/'),
      'ga': ('Get found on Google', 'services/google-ads/'),
      'fb': ('Win customers on social media', 'services/facebook-ads/'),
      'lg': ('lead generation systems', 'services/lead-generation/')}
# Blog posts that industry pages can link to in their Related box (key -> (title, path)).
POSTS = {'mctbcon': ('Missed call text back for contractors and plumbers: setup and message examples', 'blog/missed-call-text-back-for-contractors/'),
         'hstext': ('Lead follow-up text scripts for home service businesses', 'blog/home-service-follow-up-text-scripts/'),
         'inslead': ('How insurance agents can follow up on quote requests faster', 'blog/insurance-lead-follow-up/'),
         'fbrealestate': ('Facebook ads for real estate agents that generate real buyer leads', 'blog/facebook-ads-for-real-estate-agents/'),
         'fbdentists': ('Facebook ads for dentists: a practical guide', 'blog/facebook-ads-for-dentists/'),
         'lawintake': ('Law firm client intake: how to stop losing potential cases', 'blog/law-firm-client-intake/'),
         'chironew': ('How chiropractors can get more new patients without discounts', 'blog/chiropractor-new-patients/'),
         'medspanoshow': ('How med spas can reduce consultation no-shows', 'blog/med-spa-no-shows/'),
         'mctb': ('Missed call text back: never lose a caller again', 'blog/missed-call-text-back/'),
         'cpaonboard': ('How to automate client onboarding at an accounting firm', 'blog/accounting-client-onboarding-automation/'),
         'hvacmissed': ('Missed calls are costing your HVAC business jobs', 'blog/hvac-missed-calls/'),
         'fbcalls': ('Why your Facebook ads get clicks but no calls (and how to fix it)', 'blog/facebook-ads-clicks-but-no-calls/'),
         'dentalnoshows': ('How to reduce no-shows at a dental office', 'blog/reduce-dental-no-shows/'),
         'refollowup': ('Real estate lead follow-up scripts for text and email', 'blog/real-estate-follow-up-scripts/'),
         'fbcost': ('How much do Facebook ads cost for a small business in the US?', 'blog/facebook-ads-cost-small-business/'),
         'airec': ('AI receptionists: answering calls and booking appointments 24/7', 'blog/ai-receptionist-small-business/'),
         'aivsans': ('AI receptionist vs answering service: which is right for your business?', 'blog/ai-receptionist-vs-answering-service/'),
         'speed': ('Speed to lead: why the first 5 minutes decide the sale', 'blog/speed-to-lead/'),
         'fbhome': ('Facebook ads for home service businesses (HVAC, plumbing, roofing)', 'blog/facebook-ads-for-home-services/'),
         'lrt': ('How to measure your lead response time (and what a good one is)', 'blog/lead-response-time/'),
         'gadsbudget': ('How much should a small business spend on Google Ads?', 'blog/google-ads-budget-small-business/')}

I = [
 dict(slug='dental', name='Dental & Medical Practices', short='Dental & medical', forname='dental & medical practices', biz='practice',
  title='AI Receptionist & Lead Generation for Dental Practices',
  desc='Never miss a new-patient call again. AI receptionist, instant text-back, appointment reminders and local ads for US dental and medical practices.',
  h1='Never miss a new-patient call again',
  lead='For dental and medical practices: an AI receptionist that answers and books around the clock, reminders that cut no-shows, and local ads that bring in the patients you actually want.',
  card='AI receptionist, missed-call text back, reminders and local ads that fill the schedule.',
  takeaways=['Most practices don\'t have a patient-demand problem; they lose new patients to missed calls, slow replies and after-hours inquiries.',
             'An AI receptionist can answer common questions and offer real appointment times 24/7, and hand anything clinical to your team.',
             'Automated confirmations and reminders help keep the schedule full without front-desk phone time.',
             'Local Google and Meta ads work best when every lead gets an instant reply and a booking link.'],
  pains_h='Where do dental and medical practices lose new patients?',
  pains_a='Usually between the first call and the first appointment. Patients who can\'t get through, or wait too long for a reply, simply call the next practice on the list.',
  pains=[('Calls missed during treatment','The front desk is checking someone in, the phone rings out, and that caller books somewhere else.'),
         ('Inquiries after hours','Many people look for a dentist in the evening or at the weekend, when nobody is there to answer.'),
         ('No-shows and late cancellations','Empty chairs cost money, and chasing confirmations by phone eats up front-desk time.'),
         ('Ads that bring clicks, not patients','Campaigns send traffic to a generic homepage and nobody can tell which spend produced bookings.')],
  fix_h='How does AI automation help a dental practice?',
  fix_a='It handles the repetitive first steps (answering, qualifying, booking and reminding) so your team can focus on the patients in the chair.',
  fixes=[('AI receptionist (chat & phone)','Answers common questions about services, insurance accepted, hours and location in your practice\'s tone, and offers real open slots.','ai'),
         ('Missed-call text back','If a call isn\'t answered, the caller gets a friendly text within seconds with a link to book.','ai'),
         ('Reminders & confirmations','Automatic text and email reminders, easy confirm or reschedule, and a waitlist to fill gaps.','ai'),
         ('Recall & reactivation','Gentle messages to patients who are due for a cleaning or haven\'t been back in a while.','lg'),
         ('Local search ads','Google Ads for high-intent searches such as "emergency dentist near me" or "dental implants" plus a matching landing page.','ga'),
         ('Review requests','A short text after each visit asking happy patients for a Google review.','ai')],
  journey=['A potential patient searches "dentist near me" at 9pm and taps your ad or listing.',
           'Your AI receptionist answers their questions about the treatment, insurance and opening hours.',
           'They pick an open slot from your real calendar and get an instant confirmation.',
           'Reminders go out automatically before the visit, with an easy way to reschedule.',
           'After the visit, they get a thank-you and a review request.'],
  fit=['General, cosmetic and family dental practices','Orthodontists, oral surgeons and specialty clinics','Medical, chiropractic, physio and wellness clinics','Practices with a busy front desk and more calls than hands'],
  faq=[('Is an AI receptionist HIPAA compliant?','An AI receptionist can be set up with HIPAA-conscious tools, and it is configured to handle scheduling and general questions rather than collect clinical details. It uses tools that will sign a Business Associate Agreement where patient information is handled, and health details are kept out of open texts. Which platforms fit depends on your current software and your own compliance requirements, so we confirm this together before anything goes live. No automation is a compliance guarantee on its own.'),
       ('Will patients know they\'re talking to AI?','Yes. Patients who call or message the practice are told they are talking to a virtual assistant. Anyone who wants a person, or has a clinical question, is handed to your team with the full conversation attached.'),
       ('Does an AI receptionist work with Dentrix, Eaglesoft or Open Dental?','An AI receptionist can often work with practice software such as Dentrix, Eaglesoft and Open Dental, but how far the connection goes depends on the system, its version and the AI tool. Some setups write the appointment straight into your schedule. Others take the request and alert your front desk to confirm the time. Before you commit to any tool, ask to see a live test booking in your own schedule.'),
       ('What can a missed call text to a patient say under HIPAA?','A missed call text from a dental or medical practice should say who is writing and how to get help, and nothing about health. For example: "Hi, this is Bright Smile Dental. Sorry we missed your call. Would you like to book a visit or get a call back?" (Bright Smile is a made-up name.) Leave out the reason for the call, treatments, results and balances, because standard texts are not encrypted, and include a way to opt out. HHS gives similar advice for voicemail: keep it to your name, number and what is needed to confirm an appointment. This is general information, not legal advice.',('https://www.hhs.gov/hipaa/for-professionals/faq/198/may-health-care-providers-leave-messages/index.html','Read the HHS guidance')),
       ('Can a practice send automatic appointment reminders under HIPAA?','Yes. HHS treats appointment reminders as part of a patient\'s treatment, so a dental or medical practice can send them without a separate HIPAA authorization. Keep each reminder to the practice name, the date, the time and how to reschedule, and respect patients who ask to be contacted another way. US texting rules on consent and opt-outs are separate, so check your setup with your texting provider.',('blog/reduce-dental-no-shows/','See a reminder schedule with example texts')),
       ('How much does this cost for a dental or medical practice?','Plans for dental and medical practices start at $297 a month with no setup fee. That Standard plan covers the website, an AI receptionist that answers calls 24/7, missed call text back, one inbox for new inquiries and review requests. The Premium plan costs $997 a month and adds managed Google or Meta ads, a landing page and 14 days of automatic follow-up. Custom starts at $2,497 a month, plus setup, and adds both ad platforms, full local SEO and AI that texts and chats back. Standard can be canceled anytime. Premium and Custom start with 90 days and then run month to month. The ad budget is separate and paid straight to Google or Meta.',('pricing/','Compare the plans'))],
  trades_h='How do calls differ for dentists and doctors?',
  trades_a='Dental offices often lose new patients who are comparing practices, while medical offices often lose time to calls from patients they already have. The setup should match the calls you actually get.',
  trades=[('Dental offices','New patients ask the same few things: do you take my insurance, how soon can I come in, and what does it cost. The assistant answers with wording you approve and offers open slots. Someone with a broken tooth or bad pain is flagged so your team calls back first.','blog/facebook-ads-for-dentists/','How Facebook ads work for dentists'),
          ('Family doctors and clinics','Much of the phone time goes to bookings, reschedules, refill requests and questions about results. The assistant handles the scheduling and passes refills, results and symptoms to your staff. Anyone who describes an emergency is told to call 911.','blog/no-show-rate/','How to work out your no-show rate'),
          ('Specialists and surgeons','Referred patients need the right visit type, their paperwork and sometimes a referral on file. The first reply collects contact details and the referring office, then your team confirms the visit. Reminders matter more here, because visits are often booked weeks ahead.','tools/no-show-cost-calculator/','See what missed visits cost you'),
          ('Chiropractors and physical therapy','Care plans depend on people coming back, so the calls that matter most are reschedules. An easy way to move a visit by text keeps patients on the plan instead of dropping off without a word.','industries/chiropractic/','See the chiropractic and PT page')],
  rel=['ai','ga','dentalnoshows','aivsans','fbdentists']),
 dict(slug='real-estate', name='Real Estate & Property', short='Real estate & property', forname='real estate & property', biz='business',
  title='Real Estate Lead Follow-Up & AI Automation for Agents',
  desc='Reply to every buyer and seller lead in seconds. AI follow-up, lead qualification, showing booking and ads for US real estate agents and property teams.',
  h1='Reply to every buyer lead in seconds, not hours',
  lead='For real estate agents, teams and property managers: instant replies to every portal, ad and website lead, qualification while you\'re at showings, and follow-up that keeps going for months.',
  card='Instant lead replies, qualification, showing booking and long-term nurture.',
  takeaways=['In real estate, the agent who replies first often wins the conversation, and most leads arrive while you\'re busy with clients.',
             'AI follow-up can reply to new leads within seconds, ask about budget, area and timeline, and book a call or showing.',
             'Most buyers and sellers aren\'t ready today, so automated nurture over weeks and months matters as much as the first reply.',
             'All your lead sources (portals, ads, website, open houses) should land in one CRM with a clear next step.'],
  pains_h='Why do real estate agents lose so many leads?',
  pains_a='Mostly because of speed and follow-up. Leads come in at all hours from many sources, and the ones that aren\'t ready to move this week are often forgotten.',
  pains=[('Slow first response','A lead comes in while you\'re at a showing or a closing, and by the time you call back they\'ve spoken to another agent.'),
         ('Leads scattered everywhere','Portal leads, Facebook leads, website forms and open-house sign-ins all live in different places.'),
         ('"Just looking" leads go cold','Most people are months away from moving, and manual follow-up stops after a call or two.'),
         ('Time spent on tire-kickers','Hours go into calls with people who aren\'t qualified, pre-approved or serious yet.')],
  fix_h='How does AI follow-up work for real estate agents?',
  fix_a='Every new lead gets an instant, personal reply, a few qualifying questions and an easy way to book, and then stays on a follow-up plan until they\'re ready.',
  fixes=[('Instant lead response','New leads from portals, ads and your website get a text and email within seconds, in your voice.','ai'),
         ('AI qualification','Asks about buying or selling, area, budget, timeline and financing, and flags hot leads to you right away.','ai'),
         ('Showing & call booking','Offers times from your calendar for a call, valuation or showing, with confirmations and reminders.','ai'),
         ('Long-term nurture','Helpful, low-pressure check-ins and new listing alerts for leads who aren\'t ready yet.','lg'),
         ('One CRM for every source','Every lead in one place with its source, status and next step, so nothing slips through.','lg'),
         ('Listing & seller ads','Facebook, Instagram and Google campaigns for listings, home valuations and open houses.','fb')],
  journey=['Someone fills in a home-valuation form from your Facebook ad on a Sunday evening.',
           'Within seconds they get a personal text from your assistant thanking them and asking a couple of quick questions.',
           'They answer: selling in 3 to 6 months, already found their next area. You get an alert marking it a hot lead.',
           'They book a call slot from your calendar right in the conversation.',
           'If they\'re not ready yet, they get useful updates over the coming months instead of being forgotten.'],
  fit=['Solo agents and real estate teams buying portal or ad leads','Brokerages that want consistent follow-up across agents','Property managers handling rental and maintenance inquiries','Investors and developers marketing new projects'],
  faq=[('Can the AI reply to Zillow and Realtor.com leads?','In most cases, yes. Portal leads usually arrive by email or through your CRM, and the automation can pick them up and reply by text and email within seconds. The exact setup depends on which portals and CRM you use.'),
       ('Will leads know they\'re talking to an assistant?','The assistant is set up to be clear that it\'s helping on your behalf and to sound natural and friendly. As soon as a lead wants to talk to you or is clearly serious, it hands over with the full conversation attached.'),
       ('Does this replace my CRM?','AI follow-up for real estate doesn’t replace your CRM. If you already use a real estate CRM such as Follow Up Boss, Lofty or BoldTrail (formerly kvCORE), the automation is built around it, usually through its integrations or an automation platform. If your leads are scattered across inboxes and spreadsheets, setting up a simple CRM is usually part of the first step.'),
       ('How fast should a real estate agent reply to a new lead?','A real estate agent should reply to a new portal, ad or website lead within minutes, because the lead is usually contacting several agents at once and talks to whoever answers first. An automatic first text within a minute, then a call from you or your team, is a realistic standard even when you are at a showing. Track it with the median reply time and the share of leads answered within 5 minutes.'),
       ('How long should agents keep following up with real estate leads?','Agents should keep following up with real estate leads for months, not days, because most buyers and sellers who fill in a form are not ready to move this week. A good plan is several calls, texts and emails in the first one to two weeks (Zillow suggests a day-by-day plan over the first 7 to 10 days), then helpful check-ins and listing alerts every few weeks until the lead replies or opts out.'),
       ('What can real estate agents target in Facebook and Instagram ads?','Real estate ads on Facebook and Instagram in the US run under Meta\'s housing special ad category, which limits targeting to protect fair housing: you cannot target by gender or ZIP code, age targeting is limited to all adults, and lookalike audiences are replaced by special ad audiences. Agents reach the right people with a location radius, the ad\'s offer (a home valuation, a listing, an open house) and good follow-up, not narrow demographics.')],
  rel=['ai','lg','lrt','fbrealestate','refollowup']),
 dict(slug='accounting', name='Accounting & CPA Firms', short='Accounting & CPA', forname='accounting & CPA firms', biz='firm',
  title='AI Automation & Client Onboarding for CPA Firms',
  desc='Win more clients without the admin pile-up. AI inquiry handling, automated onboarding, document chasing and lead generation for US accounting and CPA firms.',
  h1='Win more clients without the admin pile-up',
  lead='For accounting, bookkeeping and CPA firms: an assistant that handles routine inquiries, onboarding that runs itself, automatic document reminders, and a steady flow of the right new clients.',
  card='Inquiry handling, automated onboarding, document chasing and steady new clients.',
  takeaways=['Accounting firms lose most of their time to repetitive admin: the same questions, onboarding steps and document chasing every season.',
             'An AI assistant can answer routine questions, qualify new inquiries and book consultations, and hand complex questions to your team.',
             'Automated onboarding and document reminders cut back-and-forth emails, especially during tax season.',
             'Targeted ads and landing pages help you attract the type of client you want, not just more inquiries.'],
  pains_h='What slows accounting and CPA firms down the most?',
  pains_a='Repetitive admin. Answering the same questions, onboarding new clients by hand and chasing missing documents take time away from billable work, and peak season makes it worse.',
  pains=[('The same questions, every day','"What do you charge?", "Do you handle my type of return?", "What documents do I need?" asked again and again.'),
         ('Manual onboarding','Engagement letters, intake forms and welcome emails sent one by one, so new clients wait.'),
         ('Chasing documents','Hours spent emailing clients for missing receipts, statements and signatures.'),
         ('Unpredictable new clients','Growth relies on referrals, and inquiries spike in tax season and dry up after.')],
  fix_h='How can an accounting firm use AI automation?',
  fix_a='By automating the steps that repeat for every client (inquiries, intake, reminders and follow-up) while your team keeps control of anything that needs professional judgment.',
  fixes=[('AI inquiry assistant','Answers routine questions about services, process and fees on your website, and qualifies new inquiries.','ai'),
         ('Consultation booking','Qualified prospects book a discovery call straight into your calendar, with reminders.','ai'),
         ('Automated onboarding','Engagement letter, intake form and welcome sequence go out automatically once a client says yes.','ai'),
         ('Document reminders','Friendly automatic reminders until every document is in, with a clear checklist for the client.','ai'),
         ('Year-round lead generation','Google Ads and landing pages for the services you want more of, such as bookkeeping, small-business tax or advisory.','ga'),
         ('Client reactivation','Timely messages to past clients before tax season and for year-round services.','lg')],
  journey=['A small-business owner searches for "bookkeeping for small business" and lands on your page.',
           'Your assistant answers their questions and asks about their business type, size and needs.',
           'They book a consultation, and you get a summary of the inquiry before the call.',
           'Once they sign up, onboarding starts automatically: engagement letter, intake form and welcome email.',
           'Document reminders go out on a schedule until everything is in, without anyone chasing by hand.'],
  fit=['CPA firms and tax practices with seasonal workload peaks','Bookkeeping and payroll firms onboarding clients regularly','Advisory and fractional CFO practices that want better-fit clients','Small firms where partners still do the admin themselves'],
  faq=[('Is it safe to use AI with client financial information?','The assistant is set up to handle inquiries, scheduling and reminders, not to collect sensitive financial data in chat. Documents still go through your secure client portal, and the tools are chosen to fit your firm\'s security and confidentiality requirements.'),
       ('Will the AI give tax advice to clients?','No. The AI answers routine questions about your services and process and hands anything that needs professional judgment to your team. That keeps advice where it belongs and saves your staff time on the basics.'),
       ('Does it work with the software we already use?','Yes, in most cases. Automation is built around your existing tools, such as your CRM or practice management system, client portal, e-signature and calendar, rather than forcing you to switch.')],
  rel=['ai','lg','cpaonboard']),
 dict(slug='home-services', name='Home Services', short='Home services', forname='home service businesses', biz='business', who='customer',
  title='Lead Follow-Up & AI Automation for Home Service Businesses',
  desc='Answer every call, even from the job site. Missed-call text back, quote follow-up, booking and local ads for US HVAC, plumbing, roofing and more.',
  h1='Answer every call, even when you\'re on a job',
  lead='For HVAC, plumbing, roofing, electrical, cleaning and landscaping businesses: instant replies to every call and form, quote follow-up that doesn\'t rely on memory, and local ads that bring in real jobs.',
  card='Missed-call text back, quote follow-up, job booking and local ads.',
  takeaways=['Home service businesses lose most leads to missed calls while the team is on a job, and to quotes that never get followed up.',
             'Missed-call text back starts a conversation within seconds, so the customer doesn\'t call the next company on the list.',
             'Automated quote follow-up and booking reminders win more of the jobs you already quoted.',
             'Google Ads and Local Services Ads work best for urgent, high-intent searches, as long as every lead gets an instant reply.'],
  pains_h='Why do home service businesses miss so many jobs?',
  pains_a='Because the people who answer the phone are usually up a ladder or under a sink. Urgent customers call the first company that picks up.',
  pains=[('Missed calls on the job','You can\'t answer while you\'re working, and an urgent customer won\'t wait for a call back.'),
         ('Quotes that go quiet','Estimates get sent and then forgotten, even though many customers just needed a nudge.'),
         ('Busy and quiet seasons','Work floods in during peak season and dries up after, with no plan to fill the gaps.'),
         ('Paying for leads that go nowhere','Lead sites and ads bring inquiries, but slow replies mean competitors win them.')],
  fix_h='How does automation help a home service business?',
  fix_a='Automation replies to every call and form in seconds, books jobs and follows up on quotes for you, so a home service business wins more work without spending evenings on the phone.',
  fixes=[('Missed-call text back','Every missed call gets a text within seconds asking what they need and offering to book.','ai'),
         ('AI booking assistant','Answers common questions on your website and social pages, collects job details and photos, and books a visit.','ai'),
         ('Quote follow-up','Friendly automatic follow-ups after every estimate until the customer says yes or no.','lg'),
         ('Reminders & on-my-way texts','Appointment reminders and arrival updates that cut no-shows and missed visits.','ai'),
         ('Local search ads','Google Ads and Local Services Ads for urgent searches like "AC repair near me" or "emergency plumber".','ga'),
         ('Reviews & repeat work','Review requests after each job and seasonal reminders for maintenance and tune-ups.','lg')],
  journey=['A homeowner\'s AC stops working on a Saturday and they call you while you\'re on another job.',
           'They instantly get a text: sorry we missed you, what\'s going on and where are you located?',
           'They reply with the problem and a photo, and pick a visit time from the link.',
           'They get a reminder before the visit and an on-my-way text on the day.',
           'After the job, they get a thank-you, a review request and later a maintenance reminder.'],
  fit=['HVAC, plumbing and electrical contractors','Roofing, remodeling and home improvement companies','Cleaning, pest control and landscaping businesses','Owner-operators who are on the tools most of the day'],
  faq=[('Does missed-call text back work with my business number?','Yes, in most cases. Missed-call text back can usually be added to your existing business number through your phone provider or a business texting tool, so customers keep calling the number they already know.'),
       ('Can it give prices or quotes?','The assistant can share starting prices or ranges you approve and collect the details and photos you need to quote. Final quotes stay with you, so nothing is promised that you haven\'t signed off on.'),
       ('Will it work with my scheduling or field service software?','Often, yes. Field service tools such as ServiceTitan, Jobber and Housecall Pro can usually connect directly or through an automation platform, so new jobs land in the schedule you already use. If a tool can\'t connect, bookings go into a shared calendar with an instant alert to you or your office.'),
       ('How fast should a home service business reply to a new lead?','A home service business should reply to a new call or form within minutes: an automatic text within a minute and a call from a person as soon as someone is free. Homeowners with an urgent problem usually call several companies and book the first one that responds.'),
       ('Should HVAC, plumbing or roofing companies use Google Ads or Facebook ads?','Use Google search ads and Local Services Ads for urgent jobs such as no heat, leaks or storm damage, because those homeowners are already searching. Use Facebook and Instagram ads for planned work such as tune-ups, maintenance plans, replacements and roof inspections, where an offer creates the demand.'),
       ('Is it legal to text people who call my business?','A text back to someone who just called you is generally a reply to their own request, but marketing texts need the customer\'s consent, and every message should include a way to opt out. Automated AI voice calls fall under the same calling rules as robocalls. This is general information, not legal advice; check your setup with your texting provider.'),
       ('How much does this cost for a home service business?','Plans for home service businesses start at $297 a month with no setup fee. That Standard plan covers the website, an AI receptionist that answers calls 24/7, missed call text back, one inbox for new leads and review requests. The Premium plan costs $997 a month and adds managed Google or Meta ads, a landing page and 14 days of automatic follow-up. Custom starts at $2,497 a month, plus setup, and adds both ad platforms, full local SEO and AI that texts and chats back. Standard can be canceled anytime. Premium and Custom start with 90 days and then run month to month. The ad budget is separate and paid straight to Google or Meta.',('pricing/','Compare the plans')),
       ('Is an AI receptionist or an answering service better for after-hours calls to an HVAC or plumbing company?','For most after-hours calls to an HVAC or plumbing company, pick an AI receptionist: it answers at once, handles several calls at the same time and can book a morning visit while the caller is still on the line. Pick a live answering service if most of your night calls are true emergencies, such as a burst pipe or no heat in winter, where a stressed caller needs a person to make a judgment call. You can also use both: the AI answers first and passes emergencies to your on-call tech or a live agent.',('blog/ai-receptionist-vs-answering-service/','See the full comparison')),
       ('How should a contractor follow up on an estimate that goes quiet?','A contractor should follow up on a quiet estimate one, three and seven days after sending it, with one short text and one easy question each time. In the last text, ask whether to keep the quote open or close it, because a homeowner who is allowed to say no will often tell you what is holding them up. Stop as soon as they answer, book or opt out.',('blog/home-service-follow-up-text-scripts/','Copy the follow-up texts'))],
  # Trade blocks: add one only when that trade has a page or post to link to (see _tools/SEO_AGENT_BRIEF.md, T2)
  trades_h='How do calls and jobs differ by trade?',
  trades_a='HVAC and plumbing calls are often urgent, so the fastest reply wins the job. Roofing and flooring jobs take longer to decide, so steady follow-up wins them.',
  trades=[('HVAC','No-heat and no-cooling calls peak on the hottest and coldest days, often after hours, when every tech is already out. The first text asks whether it\'s no heat, no cooling or a tune-up, so emergencies reach the on-call tech first. In spring and fall, maintenance reminders to past customers help fill the slow weeks.','blog/hvac-missed-calls/','What missed calls cost an HVAC company'),
          ('Plumbing','A burst pipe or a backed-up drain can\'t wait, so the caller dials the next plumber if nobody answers. The first text asks whether it\'s a leak, a clog or something else, and flags active leaks right away. Leaks come from Google searches, while planned jobs such as water heaters and repipes can also come from Facebook ads.','blog/missed-call-text-back-for-contractors/','What to text an emergency caller and a quote caller'),
          ('Roofing','Calls jump after a storm, then slow down while homeowners wait on an insurance claim or compare quotes. The first reply separates water coming in now from damage that needs an inspection. After the visit, check-ins on a schedule keep your quote in front of the homeowner until they decide.','blog/home-service-follow-up-text-scripts/','Follow-up texts for roofing and other trades'),
          ('Flooring','You can\'t price a floor without the square footage, the material and the condition of what\'s there now. The form or chat collects those details and room photos before the visit, so the estimator arrives prepared. Homeowners often compare several estimates, so each quote gets a planned follow-up.','industries/flooring/','See the full flooring page')],
  rel=['ai','ga','mctbcon','hstext','fbhome']),
 dict(slug='med-spa', name='Med Spas & Aesthetics', short='Med spa', forname='med spas & aesthetics clinics', biz='clinic', who='client',
  title='Lead Generation & AI Booking for Med Spas | Aftab Ahmed',
  desc='Turn ad leads into booked consultations. Instant replies, AI booking, reminders and Facebook and Instagram ads for US med spas and aesthetics clinics.',
  h1='Turn ad leads into booked consultations',
  lead='For med spas and aesthetics clinics: Instagram and Facebook ads with offers people act on, instant replies to every lead, and booking and reminders that keep your treatment rooms full.',
  card='Offer-led Meta ads, instant replies, AI booking and rebooking reminders.',
  takeaways=['Med spa leads are often impulse-driven, so the first few minutes after someone inquires matter most.',
             'Instant text and DM replies with a booking link turn more ad leads into consultations.',
             'Reminders and deposits reduce no-shows, and rebooking messages bring clients back for repeat treatments.',
             'Facebook and Instagram ads work well for med spas when the offer, the creative and the follow-up work together.'],
  pains_h='Why don\'t med spa ad leads turn into bookings?',
  pains_a='Usually because the follow-up is slower than the interest. Someone fills in a form on a whim, and by the time the clinic calls back the moment has passed.',
  pains=[('Leads that cool off fast','People inquire on impulse from an Instagram ad and lose interest within hours.'),
         ('DMs and forms everywhere','Inquiries arrive through Instagram, Facebook, website chat and forms, and some get missed.'),
         ('No-shows on consultations','Free consultations get booked and then forgotten, leaving empty slots.'),
         ('One-time clients','Clients come in once and never get a timely nudge to rebook their next treatment.')],
  fix_h='How can a med spa get more booked consultations?',
  fix_a='By pairing strong offers and creative with instant follow-up, so every lead is contacted while they\'re still interested, and by automating reminders and rebooking.',
  fixes=[('Offer-led Meta ads','Facebook and Instagram campaigns with clear, compliant offers and creative built to stop the scroll.','fb'),
         ('Instant lead replies','Every form, DM and chat gets a reply within seconds with answers and a booking link.','ai'),
         ('AI booking assistant','Answers common questions about treatments, pricing ranges and downtime, then books a consultation.','ai'),
         ('Reminders & deposits','Automatic reminders and optional deposits so booked consultations actually show up.','ai'),
         ('Rebooking & memberships','Timed reminders when clients are due for their next treatment, plus membership offers.','lg'),
         ('Reviews & referrals','Review requests after visits and simple referral prompts for happy clients.','lg')],
  journey=['Someone sees your Instagram ad for a skin treatment and taps to learn more.',
           'They fill in a short form and get a text within seconds answering their question.',
           'They book a consultation from the link, with a reminder the day before.',
           'After the treatment, they get aftercare tips and a review request.',
           'When they\'re due for their next session, they get a friendly rebooking reminder.'],
  fit=['Med spas offering injectables, laser and skin treatments','Aesthetics, skin and laser clinics','Wellness, IV therapy and weight-loss clinics','Clinics running ads that bring leads but not bookings'],
  faq=[('Are there rules for med spa advertising on Facebook and Instagram?','Yes. Meta has policies on health and cosmetic ads, such as avoiding before-and-after claims that imply guaranteed results or target body image negatively. Campaigns are written to stay within those policies and any rules that apply to your services.'),
       ('Can the AI answer questions about treatments?','The AI can answer general questions you approve, such as what a treatment involves, typical downtime and price ranges. Medical questions and suitability are always handed to your licensed staff.'),
       ('Will this work with my booking software?','Yes, in most cases. Most med spa booking platforms can connect directly or through automation tools, so appointments land in the calendar you already use.')],
  rel=['fb','ai','medspanoshow','fbcalls']),
 dict(slug='law', name='Law Firms', short='Law firm', forname='law firms', biz='firm', who='client',
  title='Client Intake Automation & Lead Generation for Law Firms',
  desc='Never lose a potential client to voicemail. AI intake, instant follow-up, consultation booking and Google Ads for US law firms and solo attorneys.',
  h1='Never lose a potential client to voicemail',
  lead='For law firms and solo attorneys: intake that answers around the clock, screens for the cases you take, books consultations and follows up, so good cases don\'t go to the firm that answered first.',
  card='24/7 intake, case screening, consultation booking and Google Ads.',
  takeaways=['Many people contact several firms and hire the one that responds first and makes the next step easy.',
             'An AI intake assistant can answer around the clock, ask screening questions and book consultations, with no legal advice given.',
             'Automated follow-up and reminders reduce missed consultations and lost leads.',
             'Google Ads for specific practice areas work best when intake is instant and every lead is tracked.'],
  pains_h='Where do law firms lose potential clients?',
  pains_a='At intake. Calls go to voicemail, web forms wait until the next business day, and potential clients keep searching until someone responds.',
  pains=[('Calls to voicemail','Attorneys are in court or with clients, and callers rarely leave a message.'),
         ('Slow web-form replies','Forms submitted at night or on weekends wait until Monday, by which time the person has hired someone else.'),
         ('Time spent on poor-fit inquiries','Staff spend hours on calls about practice areas or locations the firm doesn\'t handle.'),
         ('Unclear marketing results','It\'s hard to tell which ads and sources produce signed cases, not just calls.')],
  fix_h='How can a law firm automate client intake?',
  fix_a='With an intake assistant that responds instantly, asks your screening questions, books consultations for good-fit cases and routes everything else politely, without ever giving legal advice.',
  fixes=[('24/7 intake assistant','Answers on your website and by text, collects contact details and the basics of the matter, and explains next steps.','ai'),
         ('Case screening','Asks your screening questions (practice area, location, timing) and flags good-fit cases to you immediately.','ai'),
         ('Consultation booking','Qualified prospects book a consultation in your calendar, with reminders and easy rescheduling.','ai'),
         ('Missed-call text back','Callers who reach voicemail get a text within seconds so the conversation continues.','ai'),
         ('Practice-area search ads','Google Ads for specific case types and locations, with landing pages written for each.','ga'),
         ('Source tracking','Every lead tagged by source so you can see which marketing produces consultations and signed cases.','lg')],
  journey=['Someone searches for a lawyer for their type of case late in the evening and finds your page.',
           'Your intake assistant responds immediately and asks a few screening questions.',
           'Their matter fits your practice, so they book a consultation from your calendar.',
           'You get a summary of the inquiry, and they get reminders before the appointment.',
           'If the matter isn\'t a fit, they get a polite reply and, if you like, a referral resource.'],
  fit=['Personal injury, family and criminal defense firms','Immigration, estate planning and employment law practices','Solo attorneys and small firms without a full-time intake team','Firms running ads that bring calls but few consultations'],
  faq=[('Will the AI give legal advice?','An AI intake assistant for a law firm does not give legal advice. It is set up only to handle intake: collecting contact details and basic facts, answering general questions about the firm and booking consultations. It makes clear that no attorney-client relationship is formed and that legal questions go to an attorney.'),
       ('Is law firm intake automation confidential?','Law firm intake automation collects only what is needed to screen a matter and book a consultation, and the tools are chosen with confidentiality in mind. Sensitive details are handed to the firm\'s team, not discussed by text, and the setup is reviewed with the attorney before launch.'),
       ('Does it follow attorney advertising rules?','Law firm ads and intake messages are written to avoid guarantees and misleading claims. ABA Model Rule 7.1 and the state rules based on it prohibit false or misleading communications about a lawyer\'s services, and the details vary by state, so the attorney reviews the final wording before anything goes live.'),
       ('How fast should a law firm respond to a new inquiry?','A law firm should respond to a new phone or web inquiry within minutes, because people with an urgent legal problem often contact several firms and hire the one that answers first. An automatic text that confirms the inquiry and offers consultation times, followed by a call from the intake team, works even when attorneys are in court.'),
       ('Does it work with Clio, MyCase or other practice management software?','Law firm intake automation usually works with the practice management or intake software the firm already uses. Tools such as Clio, MyCase, PracticePanther and Lawmatics can connect directly or through an automation platform, so new leads, intake answers and booked consultations land where the team already works.'),
       ('When should an AI receptionist ask for conflict-check names?','An AI receptionist for a law firm should ask for names before it asks about the case: the caller\'s full name, the other people or companies involved, and the type of matter. The firm checks those names against its records before an attorney hears the details. The order matters because, under ABA Model Rule 1.18, a firm can owe confidentiality to someone who never hires it, and what the firm learns can create a conflict. State rules vary, so an attorney should approve the question list first.',('https://www.americanbar.org/content/dam/aba/administrative/professional_responsibility/ethics-opinions/aba-formal-opinion-510.pdf','Read ABA Formal Opinion 510')),
       ('What do ABA rules say about using AI for client intake?','ABA Formal Opinion 512, from July 2024, covers how lawyers use generative AI in general, not intake assistants in particular. It says lawyers should understand how an AI tool handles information and get informed consent before putting client information into certain tools. For a law firm\'s intake, a careful setup keeps the assistant to contact details and the basics of the matter, tells people they are talking to AI, and uses a tool that does not train on your calls. This is general information, not legal advice, so check your state bar\'s guidance too.',('https://www.americanbar.org/news/abanews/aba-news-archives/2024/07/aba-issues-first-ethics-guidance-ai-tools/','Read the ABA announcement')),
       ('How much does this cost for a law firm?','Plans for law firms start at $297 a month with no setup fee. That Standard plan covers the website, an AI receptionist that answers calls 24/7, missed call text back, one inbox for new inquiries and review requests. The Premium plan costs $997 a month and adds managed Google or Meta ads, a landing page and 14 days of automatic follow-up. Custom starts at $2,497 a month, plus setup, and adds both ad platforms, full local SEO and AI that texts and chats back. Monthly call minutes are agreed before you start, and extra minutes are billed at cost. Standard can be canceled anytime. Premium and Custom start with 90 days and then run month to month. The ad budget is separate and paid straight to Google or Meta.',('pricing/','Compare the plans'))],
  trades_h='How does client intake change by practice area?',
  trades_a='Personal injury and criminal defense callers often need an answer the same day, so speed matters most. Family law callers need discretion, and estate planning and immigration clients often need steady follow-up. Your intake should match the cases you take.',
  trades=[('Personal injury','The assistant asks when and where the accident happened, whether the person has seen a doctor, and whether they already have a lawyer. Filing deadlines vary by state, so the accident date goes to your team right away. The assistant never says what a case is worth.','blog/law-firm-client-intake/','What an intake script should ask'),
          ('Criminal defense','Calls often come at night or on weekends, and often from a relative instead of the person arrested. The assistant collects both names, where the person is being held and the next court date, then alerts the attorney on call. It tells callers not to describe what happened until they speak with a lawyer.','blog/lead-response-time/','How fast to reply to a new inquiry'),
          ('Family law','Someone asking about divorce or custody may share a phone, an email account or a home with the other side. The assistant asks first whether it is safe to text, email or leave a voicemail. Every message stays neutral and leaves out the reason for the call.','tools/missed-call-text-back-generator/','Write a missed call text for your firm'),
          ('Estate planning and immigration','Most estate planning clients take weeks to decide, so a few polite check-ins do more than one fast reply. Immigration callers get asked for their preferred language and any upcoming hearing or expiration date, so urgent matters reach your team first.','blog/automated-lead-follow-up/','How automatic follow-up works')],
  rel=['ai','ga','lawintake','lrt','gadsbudget']),
 dict(slug='chiropractic', name='Chiropractors & Physical Therapy', short='Chiropractic & PT', forname='chiropractors & physical therapy clinics', biz='clinic', who='patient',
  title='AI Receptionist & Lead Follow-Up for Chiropractors',
  desc='Book more new patients and keep care plans on track. AI receptionist, missed-call text back, reminders and local ads for US chiropractic and PT clinics.',
  h1='Turn back-pain searches into booked first visits',
  lead='For chiropractors and physical therapy clinics: answer every new-patient call and message in seconds, book the first visit while they still hurt, and keep patients coming back for the full care plan.',
  card='New-patient booking, missed-call text back, care-plan reminders and local ads.',
  takeaways=['Most new chiropractic and PT patients book with the first clinic that answers, often the same day the pain starts.',
             'Missed-call text back and an AI assistant reply in seconds, even while the front desk is checking someone in.',
             'Automated reminders and rebooking prompts help patients finish their care plans instead of dropping off after a few visits.',
             'Local Google Ads and a well-kept Google Business Profile bring in patients searching for help near them.'],
  pains_h='Why do chiropractic and PT clinics lose new patients?',
  pains_a='Because people in pain call several clinics at once, and the front desk can\'t answer while it\'s busy with the patients already in the room.',
  pains=[('Calls missed at the front desk','Check-ins, payments and insurance questions keep the desk busy, so new-patient calls go to voicemail.'),
         ('Patients who drop off mid-plan','Patients feel better after a few visits, stop booking, and never finish the care plan that would have helped.'),
         ('No-shows and late cancellations','Empty slots cost time you can\'t get back, and manual reminder calls take hours each week.'),
         ('Leads that never get a reply','Website forms and ad leads sit in an inbox until the next day, by which time the patient booked elsewhere.')],
  fix_h='How does automation help a chiropractic or PT clinic?',
  fix_a='It answers new patients instantly, books the first visit, and sends reminders and rebooking prompts automatically, so your team spends its time on care instead of the phone.',
  fixes=[('Missed-call text back','Every unanswered call gets a friendly text within seconds offering to book a first visit.','ai'),
         ('AI booking assistant','Answers common questions about first visits, hours and insurance on your website and social pages, and books into your schedule.','ai'),
         ('Reminders & confirmations','Text and email reminders before every visit, with an easy way to confirm or reschedule.','ai'),
         ('Care-plan follow-up','Gentle prompts when a patient hasn\'t booked their next visit, so fewer people drop off halfway.','lg'),
         ('Local search ads','Google Ads for high-intent searches like "chiropractor near me" or "physical therapy for back pain".','ga'),
         ('Reviews & reactivation','Review requests after visits and check-ins with past patients who haven\'t been in for a while.','lg')],
  journey=['Someone hurts their back lifting boxes on a Sunday and searches for a chiropractor near them.',
           'They find your clinic, call, and get a text back within seconds because the line is busy.',
           'The assistant answers a question about the first visit and offers Monday morning, which they book.',
           'They get a reminder with directions and what to bring the day before.',
           'After a few visits, if they don\'t book the next one, they get a friendly nudge to keep their plan on track.'],
  fit=['Chiropractic clinics, solo and multi-doctor','Physical therapy and sports rehab clinics','Massage and wellness clinics with a front desk','Clinics running Google or Facebook ads for new patients'],
  faq=[('Is this HIPAA compliant?','Chiropractic and PT clinics are generally covered by HIPAA, so the setup is built to keep health details out of open texts and uses tools that will sign a Business Associate Agreement where patient information is handled. Your own compliance review still applies, and no automation is a compliance guarantee on its own.'),
       ('Will patients know they\'re talking to an AI?','The assistant is set up to be clear about what it is, and it hands anything clinical or sensitive to your team. Most patients care that they get a fast, helpful answer and an easy way to book.'),
       ('Does it work with our scheduling or EHR software?','Often, yes. Many practice management and scheduling tools can connect directly or through automation platforms. Where they can\'t, bookings can go to a calendar with an alert to the front desk.')],
  rel=['ai','ga','chironew','dentalnoshows']),
 dict(slug='insurance', name='Insurance Agencies', short='Insurance', forname='insurance agencies', biz='agency', who='client',
  title='Lead Follow-Up & AI Assistant for Insurance Agencies',
  desc='Reply to every quote request in seconds, book more consultations and keep renewals on track. Lead follow-up, AI assistants and ads for US insurance agencies.',
  h1='Reach every quote request before another agent does',
  lead='For independent and captive insurance agencies: reply to quote requests in seconds, get the details your agents need up front, book the consultation, and follow up at renewal time without anyone keeping a spreadsheet.',
  card='Instant quote-request replies, agent routing, consultation booking and renewal follow-up.',
  takeaways=['People shopping for insurance often request quotes from several agencies at once, so the first useful reply has a real advantage.',
             'Automated replies collect the basics (coverage type, ZIP code, current renewal date) and route each request to the right agent.',
             'An AI assistant handles routine questions and booking, while licensed agents handle coverage advice and quotes.',
             'Renewal and cross-sell reminders run on a schedule, so existing clients hear from you before a competitor calls them.'],
  pains_h='Why do insurance agencies lose quote requests?',
  pains_a='Because shoppers contact several agencies at once, and requests from forms, ads and phone calls land in different places with no one clearly responsible for the first reply.',
  pains=[('Slow replies to quote requests','Agents are on calls or in appointments, so web and ad leads wait hours while the shopper hears from other agencies.'),
         ('Missing details','Requests arrive without the coverage type, vehicle or property details, so the first call is spent gathering basics instead of quoting.'),
         ('Leads with no clear owner','Requests sit in a shared inbox or an agent\'s personal notes, and nobody can see which ones were never contacted.'),
         ('Renewals that slip by','Without reminders, clients reach their renewal date without a review, and some shop around and leave.')],
  fix_h='How does automation help an insurance agency?',
  fix_a='It replies to every request right away, collects the details agents need, assigns each lead to an agent and books the conversation, so your licensed staff spend their time advising and quoting.',
  fixes=[('Instant quote-request replies','Every form, ad lead and missed call gets a reply within seconds by text and email, with a link to book a call.','lg'),
         ('Smart intake questions','A short set of questions captures coverage type, ZIP code and renewal date before the agent calls.','ai'),
         ('AI assistant for routine questions','Answers office hours, lines of coverage you write and how quoting works, and books into an agent\'s calendar. Coverage questions go to a licensed agent.','ai'),
         ('Agent routing & follow-up tasks','Leads are assigned by line of business or territory, with reminders when a request hasn\'t been contacted.','lg'),
         ('Search ads for high-intent shoppers','Google Ads for searches like "home insurance quote near me" or "commercial auto insurance agent".','ga'),
         ('Renewal & cross-sell reminders','Scheduled check-ins before renewal dates and prompts to review other coverage clients may need.','lg')],
  journey=['A homeowner gets a renewal notice with a higher premium and searches for a local insurance agent on a weekday evening.',
           'They fill in a quote form on your site and get a text within seconds confirming you received it.',
           'The text asks three quick questions about the property and their renewal date, then offers times to talk with an agent.',
           'They book a call for the next morning, and the assigned agent sees the details in the CRM before dialing.',
           'After they become a client, a reminder goes out ahead of next year\'s renewal so the agent can review coverage first.'],
  fit=['Independent agencies writing personal and commercial lines','Captive agents running their own office','Agencies buying leads or running Google and Facebook ads','Small agencies without a dedicated intake person'],
  faq=[('Can the AI give quotes or coverage advice?','No. The AI is set up for administrative tasks: replying to requests, collecting basic details, answering general questions about your agency and booking calls. Coverage recommendations and quotes come from your licensed agents, in line with your state\'s licensing rules.'),
       ('What about consent rules for texting and calling leads?','Automated texts and calls are regulated under the TCPA and state laws, so forms are set up to collect clear consent, messages include opt-out instructions, and replies go only to people who contacted you. Your own compliance review and any carrier marketing rules still apply.'),
       ('Does it work with our agency management system or CRM?','Lead follow-up for insurance agencies often works with the agency management system you already use. Systems such as Applied Epic, Vertafore AMS360, HawkSoft and EZLynx, and most CRMs, can connect directly or through an automation platform. Where they can\'t, leads go to a simple CRM or shared calendar with alerts to your team.'),
       ('How fast should an insurance agency reply to a quote request?','An insurance agency should reply to an online quote request within minutes, because shoppers often request quotes from several agencies at once and talk to whoever answers first. An automatic text within a minute that confirms the request and offers call times, followed by a licensed agent\'s call, is a realistic standard even when agents are busy.'),
       ('Are there special rules for insurance ads on Facebook and Instagram?','Insurance ads on Facebook and Instagram that reach US audiences run under Meta\'s financial products and services special ad category, which restricts targeting options such as age, gender and ZIP code, and Meta\'s financial services policy requires insurance ads to target people 18 or older. Homeowners insurance ads may also fall under the housing category. Agencies reach the right people with location radius, a clear offer and fast follow-up instead of narrow targeting.')],
  rel=['lg','ai','gadsbudget','inslead','lrt']),
 dict(slug='flooring', name='Flooring Companies', short='Flooring', forname='flooring companies', biz='company', who='homeowner',
  title='Lead Follow-Up & Estimate Booking for Flooring Companies',
  desc='Turn flooring inquiries into booked in-home estimates. Instant replies, project questions, estimate scheduling and quote follow-up for US flooring companies.',
  h1='Turn flooring inquiries into booked estimates',
  lead='For flooring stores, installers and refinishers: reply to every inquiry while the homeowner is still comparing, collect the room and material details before the visit, book the in-home estimate, and follow up on quotes without anyone keeping a list.',
  card='Instant inquiry replies, project details up front, estimate booking and quote follow-up.',
  takeaways=['Homeowners planning new floors usually contact several companies, so a fast, helpful first reply matters.',
             'A few short questions (rooms, square footage, material, timeline) make the estimate visit more useful for both sides.',
             'Estimate booking, reminders and directions run automatically, so fewer visits are wasted.',
             'Quotes get a planned follow-up, because many homeowners take days or weeks to decide.'],
  pains_h='Why do flooring companies lose good leads?',
  pains_a='Because inquiries come in while the team is on a job site or in the showroom, the first conversation is spent gathering basics, and quotes go quiet with no planned follow-up.',
  pains=[('Inquiries that wait','Calls and messages arrive while installers are on site, so homeowners hear from another company first.'),
         ('Estimates without details','Visits are booked without knowing the rooms, square footage or material, so time is spent on jobs that don\'t fit.'),
         ('Quotes that go quiet','Homeowners compare quotes, pick samples and talk it over, and without a follow-up plan many of them are never heard from again.'),
         ('Ads that bring browsers','Ads get clicks and messages from people who are only looking at prices, and staff spend hours on them.')],
  fix_h='How does automation help a flooring company?',
  fix_a='It replies to every inquiry right away, asks the questions your estimator needs, books the visit and follows up on every quote, so your team spends its time measuring and installing.',
  fixes=[('Instant inquiry replies','Every form, ad message and missed call gets a reply within seconds by text and email, with a link to book an estimate.','lg'),
         ('Project questions up front','A short set of questions captures rooms, approximate square footage, material and timeline before anyone drives out.','ai'),
         ('AI assistant for common questions','Answers questions about materials you install, service areas, showroom hours and how estimates work, using answers you approve. Prices come from your estimator.','ai'),
         ('Estimate booking & reminders','Visits go straight into the estimator\'s calendar, with reminders and directions sent the day before.','lg'),
         ('Quote follow-up sequence','A planned set of check-ins after each quote, with sample and financing questions routed to your team.','lg'),
         ('Local ads for ready buyers','Google Ads for searches like "hardwood floor installation near me" and Facebook ads with clear project questions, so leads arrive pre-qualified.','fb')],
  journey=['A homeowner wants to replace the carpet in three bedrooms and messages your company from a Facebook ad on a Sunday evening.',
           'They get a reply within seconds asking which rooms, the rough size and whether they prefer hardwood, laminate or luxury vinyl.',
           'They answer and pick an in-home estimate time for Thursday from the booking link.',
           'The estimator gets the details ahead of the visit and brings the right samples, and the homeowner gets a reminder the day before.',
           'After the quote, follow-up messages answer questions and check in, and the job is booked the following week.'],
  fit=['Flooring stores with a showroom and installation crews','Independent installers and refinishers','Companies running Google or Facebook ads for flooring','Teams without a dedicated person to answer inquiries'],
  faq=[('Can the assistant give customers a price?','The assistant can share starting prices or ranges you approve, but final quotes come from your estimator after measuring, since room size, subfloor and materials change the price. That keeps the assistant from promising numbers you haven\'t signed off on.'),
       ('Will customers know they are talking to an automated assistant?','Customers should know: the assistant says it is automated when asked. Most homeowners care more about a quick, helpful reply and an easy way to book than about who sends the first message. Anything unusual is passed to your team.'),
       ('Does it work with the software we already use?','Often, yes. Many CRMs, calendars and field service tools can connect directly or through automation platforms. Where they can\'t, inquiries go to a simple CRM or shared calendar with alerts to your team, and automated texts are set up with clear consent and opt-out.')],
  rel=['fb','lg','fbcalls']),
]

# ---- Project examples (owner-provided; client names kept private; no outcome numbers claimed) ----
PROJECTS = [
 dict(id='hvac', ind='HVAC', title='Turning more inquiries into booked service calls', market='Austin, Texas', scope='Google Ads, landing page, CRM and follow-up automation', duration='90 days',
  challenge=['The business received inquiries while its technicians were out on jobs. The owner handled callbacks between service visits, and new leads were scattered across email, voicemail and a spreadsheet.', 'The business needed a consistent process for responding to inquiries and recording which customers had booked.'],
  approach=['The system connects Google Ads to a landing page focused on residential HVAC services. An inquiry form collects the service needed, ZIP code and preferred callback time.', 'Every submission creates a CRM record and sends an acknowledgment. The office receives a notification, while follow-up tasks flag inquiries awaiting contact. Staff confirm availability before booking a service visit.'],
  tracked=['First response time', 'Booked service calls', 'Weekly time spent on inquiry admin'],
  stages=['Inquiry from ad', 'Acknowledgment sent', 'Office callback', 'Service call booked']),
 dict(id='flooring', ind='Flooring', title='Helping homeowners take the next step', market='Charlotte, North Carolina', scope='Meta Ads, landing pages, inquiry qualification and estimate follow-up', duration='12 weeks',
  challenge=['The business\'s ads generated messages, but staff often lacked the details needed to arrange an estimate. They repeatedly asked about flooring type, room size and location.', 'Some inquiries never progressed beyond the first conversation.'],
  approach=['Separate landing pages explain hardwood installation and luxury vinyl flooring. Each page includes an inquiry form collecting basic project details and the homeowner\'s preferred consultation time.', 'New requests enter a CRM with a task for the estimator. A short acknowledgment explains the next step, and reminders help the team follow up with homeowners who have requested an estimate.'],
  tracked=['Scheduled estimates', 'Completeness of project details', 'Time spent on follow-up'],
  stages=['Landing page', 'Project details captured', 'Estimator task', 'Estimate scheduled']),
 dict(id='insurance', ind='Insurance', title='Bringing quote inquiries into one process', market='Columbus, Ohio', scope='Inquiry forms, CRM integration and agent follow-up tasks', duration='10 weeks',
  challenge=['Quote inquiries arrived through website forms, ad campaigns and direct messages. Agents managed their own notes, making it difficult to identify unanswered requests.', 'The agency needed clearer ownership of each inquiry and a reliable record of follow-up activity.'],
  approach=['All inquiry sources feed into a shared CRM. Requests are organized by the insurance category the prospect selects and assigned to an agent.', 'The system sends a receipt confirmation and creates follow-up tasks. Licensed agents remain responsible for discussing coverage, giving recommendations and preparing quotes.'],
  tracked=['Inquiries contacted within one business day', 'Booked consultations', 'Unassigned requests'],
  stages=['New request', 'Assigned to agent', 'Contacted', 'Consultation booked']),
 dict(id='dental', ind='Dental', title='Making new-patient inquiries easier to manage', market='Raleigh, North Carolina', scope='Administrative website assistant, appointment requests and front-desk notifications', duration='90 days',
  challenge=['The front desk balanced patient arrivals, phone calls and online inquiries. Prospective patients who contacted the practice outside office hours waited until staff returned.', 'The practice wanted to capture these requests consistently and reduce repeated administrative questions.'],
  approach=['A website assistant answers practice-approved questions about opening hours, location and how to request an appointment. It captures minimal contact information and passes appointment requests to the front desk.', 'Staff review requests and confirm appointments. Questions about symptoms or treatment go directly to the practice team.'],
  tracked=['Confirmed appointments', 'Callback time', 'Time spent on administrative inquiries'],
  stages=['Question answered', 'Appointment request', 'Front desk review', 'Appointment confirmed']),
 dict(id='real-estate', ind='Real estate', title='Keeping property inquiries moving', market='Tampa, Florida', scope='Property landing pages, CRM routing and showing follow-up', duration='8 weeks',
  challenge=['The agency\'s agents received property inquiries through several channels. Requests were forwarded manually, and agents sometimes lacked a clear record of which listing a prospect was interested in.', 'The team needed a consistent handoff from first inquiry to agent conversation.'],
  approach=['Property landing pages pass the listing reference and inquiry details into the CRM. Each request is assigned to an agent and triggers an acknowledgment.', 'Agents receive follow-up tasks, record contact attempts and arrange showings. Confirmed showing details feed into reminder messages.'],
  tracked=['Agent response time', 'Booked showings', 'Inquiries awaiting follow-up'],
  stages=['Assigned', 'Contacted', 'Showing requested', 'Showing confirmed']),
 dict(id='roofing', ind='Roofing', title='Following up on estimate requests', market='Denver, Colorado', scope='Google Ads, estimate-request landing page and CRM automation', duration='12 weeks',
  challenge=['The owner managed estimate requests alongside site visits and project supervision. Requests often lacked essential details, and follow-up depended on handwritten notes.', 'The business needed an organized way to review requests and arrange inspections.'],
  approach=['A focused landing page collects the property location, type of roofing request and preferred callback window. Optional photo uploads help staff understand the request before calling.', 'The CRM gives each inquiry a status and creates follow-up tasks. Inspection reminders are sent once staff confirm a time with the homeowner.'],
  tracked=['Scheduled inspections', 'Same-day callbacks', 'Weekly time spent on inquiry admin'],
  stages=['Estimate request', 'Details and photos', 'Callback', 'Inspection scheduled']),
 dict(id='accounting', ind='Accounting', title='Organizing consultation and onboarding requests', market='Manchester, United Kingdom', scope='Consultation landing page, CRM and onboarding task automation', duration='90 days',
  challenge=['The firm received inquiries about bookkeeping, payroll and year-end accounts through a general contact form. Staff repeatedly had to clarify what each prospect needed before arranging a call.', 'After a prospect became a client, onboarding tasks were managed through separate email threads.'],
  approach=['A consultation form collects business type, service interest and preferred contact time. Inquiries enter the CRM with tasks for the right team member.', 'Once the firm accepts a client, an onboarding checklist assigns responsibilities and sends instructions for submitting documents through the firm\'s secure portal.'],
  tracked=['Completeness of consultation requests', 'Onboarding turnaround', 'Administrative workload'],
  stages=['Consultation request', 'Team member assigned', 'Client accepted', 'Onboarding checklist']),
 dict(id='med-spa', ind='Med spa', title='Helping inquiries become consultations', market='Scottsdale, Arizona', scope='Meta Ads, consultation landing pages and inquiry follow-up', duration='10 weeks',
  challenge=['The clinic received interest through social media but struggled to keep track of consultation requests. Staff handled messages between appointments, and the next step was often unclear to prospective clients.', 'The clinic needed a consistent process for booking inquiries.'],
  approach=['Campaigns send visitors to a consultation page that explains the booking process clearly. Inquiries enter a CRM and trigger an acknowledgment explaining when staff will respond.', 'Clinic staff handle suitability questions and confirm consultations. Reminders share appointment information once a booking is agreed.'],
  tracked=['Confirmed consultations', 'First response time', 'Consultation attendance'],
  stages=['Consultation request', 'Acknowledgment', 'Staff follow-up', 'Consultation confirmed']),
 dict(id='law', ind='Law firm', title='Making initial inquiries easier to track', market='Phoenix, Arizona', scope='Initial inquiry forms, intake tracking and consultation scheduling', duration='90 days',
  challenge=['The firm received prospective-client inquiries through phone messages and its website. Staff copied details by hand into separate records, which made intake status hard to track.', 'The firm needed a consistent administrative process for reviewing requests and arranging the next step.'],
  approach=['An initial inquiry form collects minimal contact details and a broad matter category, and steers people away from submitting confidential case details.', 'Requests enter an intake pipeline and create a staff review task. The firm handles conflict checks, suitability decisions and legal discussions before confirming the next step.'],
  tracked=['Inquiries reviewed within one business day', 'Staff assignment', 'Time spent entering details'],
  stages=['Received', 'Assigned', 'Under review', 'Consultation arranged']),
 dict(id='chiropractic', ind='Chiropractic', title='Creating a clearer appointment-request journey', market='Nashville, Tennessee', scope='Google Ads, new-patient landing page and appointment-request follow-up', duration='12 weeks',
  challenge=['The practice\'s website attracted visitors but offered only a general contact form with little guidance about booking. The front desk had to clarify whether people wanted practice information or an appointment.', 'The practice needed a more direct inquiry journey and clearer tracking.'],
  approach=['A new-patient landing page explains the appointment-request process and provides practice-approved administrative information.', 'Requests enter a central queue, trigger an acknowledgment and notify the front desk. Staff answer clinical questions and confirm availability. Confirmed bookings receive reminders.'],
  tracked=['Appointment requests', 'Confirmed first appointments', 'First response time'],
  stages=['Appointment request', 'Acknowledgment', 'Front desk follow-up', 'First visit confirmed']),
]
PJ = {x['id']: x for x in PROJECTS}
IND_PROJ = {'dental': ['dental'], 'real-estate': ['real-estate'], 'accounting': ['accounting'], 'home-services': ['hvac', 'roofing', 'flooring'], 'med-spa': ['med-spa'], 'law': ['law'], 'chiropractic': ['chiropractic'], 'insurance': ['insurance'], 'flooring': ['flooring']}

def flow(x):
    return '<div class="pflow" aria-label="Workflow">' + '<i aria-hidden="true">→</i>'.join(f'<span>{e(t)}</span>' for t in x['stages']) + '</div>'

def proj_block(x, up):
    return f'''<div class="pcase"><div class="kicker">{e(x['ind'])} · {e(x['market'])}</div><h3>{e(x['title'])}</h3>
  <p class="pmeta"><b>Scope:</b> {e(x['scope'])} · <b>Duration:</b> {e(x['duration'])}</p>
  <p>{e(x['challenge'][0])}</p><p>{e(x['approach'][0])} {e(x['approach'][1])}</p>
  {flow(x)}
  <p class="pmeta"><b>Tracked:</b> {e(', '.join(x['tracked']))} · <a href="{up}case-studies/#{x['id']}">Read the full case study</a></p></div>'''


def head(title, desc, url, ld, extra=''):
    return f'''<!doctype html>
<html lang="en">
<head>
{TRACK_HEAD}
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index, follow">
<meta name="author" content="Aftab Ahmed">
<meta name="theme-color" content="#0A0A0A">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Aftab Ahmed">
<meta property="og:locale" content="en_US">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{U}images/aftab-cutout.webp">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="alternate" type="application/rss+xml" title="Aftab Ahmed Blog" href="/feed.xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,500..900&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap">
<link rel="stylesheet" href="{extra}../blog/blog.css">
<script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False)}
</script>
</head>
<body>
{TRACK_BODY}
'''

def topbar(up):
    return chrome.nav(up) + '\n'

def foot(up):
    return chrome.footer(up) + f'''
</body>
</html>
'''

def page(it):
    url = f"{U}industries/{it['slug']}/"
    ld = {"@context":"https://schema.org","@graph":[
      {"@type":"Service","name":f"AI automation & lead generation for {it['name'].lower()}","url":url,"description":it['desc'],
       "serviceType":"AI automation and lead generation",
       "audience":{"@type":"BusinessAudience","name":it['name']},
       "provider":{"@type":"Person","@id":U+"#person","name":"Aftab Ahmed","url":U},
       "areaServed":{"@type":"Country","name":"United States"}},
      {"@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":1,"name":"Home","item":U},
        {"@type":"ListItem","position":2,"name":"Industries","item":U+"industries/"},
        {"@type":"ListItem","position":3,"name":it['name'],"item":url}]},
      {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a,*_ in it['faq']]}]}
    tk = ''.join(f'<li>{e(x)}</li>' for x in it['takeaways'])
    pains = ''.join(f'<div><b>{e(a)}</b><p>{e(b)}</p></div>' for a,b in it['pains'])
    fixes = ''.join(f'<div><b>{e(a)}</b><p>{e(b)}</p></div>' for a,b,_ in it['fixes'])
    used = []
    for _,_,k in it['fixes']:
        if k not in used: used.append(k)
    svc_links = ', '.join(f'<a href="../../{SV[k][1]}">{e(SV[k][0])}</a>' for k in used)
    journey = ''.join(f'<li>{e(x)}</li>' for x in it['journey'])
    fit = ''.join(f'<li>{e(x)}</li>' for x in it['fit'])
    faq = ''.join(f'<h3>{e(q)}</h3><p>{e(a)}' + ''.join(f' <a href="{u}" target="_blank" rel="noopener">{e(t)}</a>.' if u.startswith('http') else f' <a href="../../{u}">{e(t)}</a>.' for u,t in l) + '</p>' for q,a,*l in it['faq'])   # optional third item: (path, link text)
    trades = ''
    if it.get('trades'):
        trades = f'  <h2 id="trades">{e(it["trades_h"])}</h2>\n  <p>{e(it["trades_a"])}</p>\n  <div class="svc-grid pains" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr))">' + ''.join(f'<div><b>{e(n)}</b><p>{e(d)} <a href="../../{u}">{e(t)}</a>.</p></div>' for n,d,u,t in it['trades']) + '</div>\n\n'
    many = len(IND_PROJ.get(it['slug'], [])) > 1
    rel = ''
    for k in it['rel']:
        t,u = SV[k] if k in SV else POSTS[k]
        rel += f'<li><a href="../../{u}">{e(t[0].upper() + t[1:])}</a></li>'
    rel += ''.join(f'<li><a href="../{o["slug"]}/">For {e(o["forname"])}</a></li>' for o in I if o is not it)
    return head(it['title'] + ' | Aftab Ahmed' if len(it["title"]) < 40 else it['title'], it['desc'], url, ld, '../') + topbar('../../') + f'''
<section class="hero"><div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="../../">Home</a><span>/</span><a href="../">Industries</a><span>/</span>{e(it['name'])}</nav>
  <div class="kicker">{e(it['name'])} · United States</div>
  <h1>{e(it['h1'])}</h1>
  <p class="lead">{e(it['lead'])}</p>
  <a class="btn" href="../../#book">Book a free 30-minute call →</a>
</div></section>

<article>
  <div class="takeaways"><b>At a glance</b><ul>{tk}</ul></div>

  <h2 id="problems">{e(it['pains_h'])}</h2>
  <p>{e(it['pains_a'])}</p>
  <div class="svc-grid pains" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr))">{pains}</div>

  <h2 id="solution">{e(it['fix_h'])}</h2>
  <p>{e(it['fix_a'])} It combines {svc_links}, set up around the way your {e(it['short'].lower())} {it['biz']} already works.</p>
  <div class="svc-grid">{fixes}</div>

  <h2 id="journey">What does this look like for a new {it.get('who', 'patient' if it['slug']=='dental' else 'client' if it['slug']=='accounting' else 'lead')}?</h2>
  <ol class="steps">{journey}</ol>

  <div class="callout">You stay in control: anything sensitive, complex or high-value is handed to you or your team, with the full conversation attached.</div>
{trades}{('  <h2 id="example">' + ('Case studies' if many else 'Case study') + ': what does this look like in practice?</h2>' + chr(10) + '  <p>Client names are kept private. ' + ('Here is how similar systems were set up for other businesses in this industry.' if many else 'Here is how a similar system was set up for another business in this industry.') + '</p>' + chr(10) + chr(10).join('  ' + proj_block(PJ[k], '../../') for k in IND_PROJ.get(it['slug'], [])) + chr(10)) if IND_PROJ.get(it['slug']) else ''}

  <h2 id="fit">Who is this for?</h2>
  <ul class="check">{fit}</ul>

  <h2 id="process">How do we get started?</h2>
  <ol class="steps">
    <li><strong>Book a call.</strong> 30 minutes on where your business is losing time or leads right now.</li>
    <li><strong>Get a clear plan.</strong> What to build first and why, with the tools you already use, before anything is built.</li>
    <li><strong>We build, you grow.</strong> I set it up, test it on real scenarios and hand it over running, with clear reporting.</li>
  </ol>

  <h2 id="faq">FAQ</h2>
  {faq}

  <div class="related"><b>Related</b><ul>{rel}</ul></div>

  <div class="cta">
    <h2>See what this could look like for your {it['biz']}</h2>
    <p>Book a free 30-minute call. You'll leave with a clear idea of what's possible, whether we work together or not.</p>
    <a class="btn" href="../../#book">Book a free call →</a>
  </div>
</article>

''' + foot('../../')

def hub():
    url = U + 'industries/'
    title = 'Industries: AI Automation & Lead Generation | Aftab Ahmed'
    desc = 'AI automation, follow-up and lead generation built for specific US industries: dental, real estate, accounting, home services, med spas and law firms.'
    ld = {"@context":"https://schema.org","@graph":[
      {"@type":"CollectionPage","name":"Industries","url":url,"description":desc,"about":{"@id":U+"#service"},
       "hasPart":[{"@type":"WebPage","name":it['name'],"url":f"{U}industries/{it['slug']}/"} for it in I]},
      {"@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":1,"name":"Home","item":U},
        {"@type":"ListItem","position":2,"name":"Industries","item":url}]}]}
    cards = ''.join(f'''
  <a class="card" href="{it['slug']}/">
    <div class="kicker">{e(it['name'])}</div>
    <h2>{e(it['h1'])}</h2>
    <p>{e(it['card'])}</p>
    <span>See how it works →</span>
  </a>''' for it in I)
    return head(title, desc, url, ld, '') + topbar('../') + f'''
<section class="hero"><div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="../">Home</a><span>/</span>Industries</nav>
  <div class="kicker">Industries</div>
  <h1>Built for the way your industry works</h1>
  <p class="lead">Every industry loses leads and time in different places. These pages show where that happens and how AI automation, follow-up and ads fix it.</p>
</div></section>

<main class="wrap"><div class="cards">{cards}
</div>
<div class="related" style="margin:0 0 60px"><b>Don't see your industry?</b><p style="margin:0;color:var(--muted)">I also work with other local and service businesses, from fitness studios to auto shops. <a href="../#book" style="color:var(--red-text)">Book a free call</a> and we'll look at where your business is losing leads.</p></div>
</main>

''' + foot('../')

os.makedirs(f'{ROOT}/industries', exist_ok=True)
open(f'{ROOT}/industries/index.html', 'w').write(hub())
for it in I:
    d = f"{ROOT}/industries/{it['slug']}"; os.makedirs(d, exist_ok=True)
    open(f"{d}/index.html", 'w').write(page(it))
print('ok', len(I))

def privacy():
    url = U + 'privacy/'
    title = 'Privacy Policy | Aftab Ahmed'
    desc = 'How iamaftabahmed.com collects, uses and protects your information, including analytics, advertising cookies, bookings and email.'
    ld = {"@context":"https://schema.org","@graph":[{"@type":"WebPage","name":"Privacy Policy","url":url,"description":desc,"dateModified":"2026-10-01","publisher":{"@id":U+"#person"}},
      {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":U},{"@type":"ListItem","position":2,"name":"Privacy Policy","item":url}]}]}
    return head(title, desc, url, ld, '') + topbar('../') + """
<section class="hero"><div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="../">Home</a><span>/</span>Privacy Policy</nav>
  <div class="kicker">Legal</div>
  <h1>Privacy Policy</h1>
  <p class="lead">Plain-English details on what information this website collects, why, and the choices you have.</p>
  <div class="meta">Last updated: October 1, 2026</div>
</div></section>

<article>
  <p>This policy covers iamaftabahmed.com (the "site"), run by Aftab Ahmed ("I", "me"). If you have any questions, email <a href="mailto:hello@iamaftabahmed.com">hello@iamaftabahmed.com</a>.</p>

  <h2 id="collect">What information do I collect?</h2>
  <ul>
    <li><strong>Information you give me.</strong> When you book a call, email me or message me, I receive what you share, such as your name, email address, phone number, company and details about your project.</li>
    <li><strong>Usage information.</strong> Like most websites, the site collects information about how it's used: pages visited, clicks, approximate location (city or country), device and browser type, and how you arrived at the site.</li>
    <li><strong>Cookies and similar technologies.</strong> Small files and scripts used for analytics and advertising, described below.</li>
  </ul>

  <h2 id="tools">Which tools does this site use?</h2>
  <ul>
    <li><strong>Google Analytics and Google Tag Manager</strong> to understand how visitors use the site. <a href="https://policies.google.com/technologies/partner-sites" rel="noopener">How Google uses data</a>.</li>
    <li><strong>Meta Pixel</strong> (Facebook and Instagram) to measure ads and show relevant ads to people who visited the site. <a href="https://www.facebook.com/privacy/policy" rel="noopener">Meta's privacy policy</a>.</li>
    <li><strong>Microsoft Clarity</strong> to see how pages are used (for example clicks and scrolling) so I can improve them. <a href="https://privacy.microsoft.com/privacystatement" rel="noopener">Microsoft's privacy statement</a>.</li>
    <li><strong>Cal.com</strong> to schedule calls. The details you enter in the booking form are processed by Cal.com. <a href="https://cal.com/privacy" rel="noopener">Cal.com's privacy policy</a>.</li>
    <li><strong>YouTube</strong> for embedded videos, which may set cookies when you play a video.</li>
  </ul>

  <h2 id="use">How is your information used?</h2>
  <ul class="check">
    <li>To reply to you, schedule calls and deliver any work we agree on</li>
    <li>To understand which pages and marketing are useful, and improve the site</li>
    <li>To measure and improve advertising, including showing ads to past visitors</li>
    <li>To keep the site secure and meet legal obligations</li>
  </ul>
  <p>I don't sell your personal information for money. Some states treat sharing data with advertising platforms for targeted ads as a "sale" or "sharing"; you can opt out as described below.</p>

  <h2 id="choices">What choices do you have?</h2>
  <ul>
    <li><strong>Cookies:</strong> you can block or delete cookies in your browser settings. The site still works without them.</li>
    <li><strong>Google Analytics:</strong> install the <a href="https://tools.google.com/dlpage/gaoptout" rel="noopener">Google Analytics opt-out add-on</a>.</li>
    <li><strong>Ads:</strong> adjust your <a href="https://www.facebook.com/adpreferences" rel="noopener">Meta ad preferences</a> and <a href="https://myadcenter.google.com/" rel="noopener">Google ad settings</a>, or use the <a href="https://optout.aboutads.info/" rel="noopener">Digital Advertising Alliance opt-out</a>.</li>
    <li><strong>Global Privacy Control:</strong> if your browser sends a GPC signal, it is treated as a request to opt out of targeted advertising where the law requires it.</li>
    <li><strong>Your rights:</strong> depending on where you live (for example California or other US states, the UK or the EU), you may have the right to access, correct or delete your personal information, or to opt out of targeted advertising. Email <a href="mailto:hello@iamaftabahmed.com">hello@iamaftabahmed.com</a> and I'll respond within the time the law requires.</li>
  </ul>

  <h2 id="keep">How long is information kept, and is it safe?</h2>
  <p>Messages and booking details are kept as long as needed to work with you and for normal business records, then deleted. Analytics data is kept according to each tool's retention settings. Reasonable steps are taken to protect your information, but no website or online service can be guaranteed 100% secure.</p>

  <h2 id="other">Anything else?</h2>
  <p>This site isn't meant for children under 13, and I don't knowingly collect their information. Links to other websites are covered by those sites' own policies. If this policy changes, the updated version will be posted on this page with a new date.</p>

  <h2 id="contact">How can you contact me?</h2>
  <p>Email <a href="mailto:hello@iamaftabahmed.com">hello@iamaftabahmed.com</a> with any privacy question or request.</p>
</article>

""" + foot('../')

os.makedirs(f'{ROOT}/privacy', exist_ok=True)
open(f'{ROOT}/privacy/index.html', 'w').write(privacy())
print('privacy ok')

def work():
    url = U + 'case-studies/'
    title = 'Case Studies: Lead Follow-Up Systems for Service Businesses'
    desc = 'Ten case studies of lead follow-up, CRM and AI automation systems for service businesses: HVAC, dental, law firms, real estate, med spas, roofing and more.'
    ld = {"@context": "https://schema.org", "@graph": [
      {"@type": "CollectionPage", "name": "Case studies", "url": url, "description": desc, "author": {"@id": U + "#person"},
       "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": f"{x['ind']}: {x['title']}", "url": url + '#' + x['id']} for i, x in enumerate(PROJECTS)]}},
      {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": U}, {"@type": "ListItem", "position": 2, "name": "Case studies", "item": url}]}]}
    toc = ''.join(f'<li><a href="#{x["id"]}">{e(x["ind"])}: {e(x["title"])}</a></li>' for x in PROJECTS)
    body = ''
    for x in PROJECTS:
        ch = ''.join(f'<p>{e(t)}</p>' for t in x['challenge']); ap = ''.join(f'<p>{e(t)}</p>' for t in x['approach'])
        tr = ''.join(f'<li>{e(t)}</li>' for t in x['tracked'])
        body += f'''
  <section class="pcase pcase--full" id="{x['id']}">
    <div class="kicker">{e(x['ind'])} · {e(x['market'])}</div>
    <h2>{e(x['title'])}</h2>
    <p class="pmeta"><b>Scope:</b> {e(x['scope'])} · <b>Duration:</b> {e(x['duration'])}</p>
    <h3>The challenge</h3>{ch}
    <h3>The approach</h3>{ap}
    {flow(x)}
    <h3>What we tracked</h3><ul class="check">{tr}</ul>
  </section>
'''
    return head(title, desc, url, ld, '') + topbar('../') + f'''
<section class="hero"><div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="../">Home</a><span>/</span>Case studies</nav>
  <div class="kicker">Case studies · Service businesses</div>
  <h1>Case studies: how service businesses stopped losing inquiries</h1>
  <p class="lead">Ten case studies showing how inquiries, CRM records and follow-up were organized for service businesses, from HVAC in Austin to a law firm in Phoenix. Client names are kept private, and each case study shows the problem, the system and what was tracked.</p>
  <a class="btn" href="../#book">Book a free 30-minute call →</a>
</div></section>

<article>
  <div class="takeaways"><b>What these case studies have in common</b><ul><li>Every inquiry lands in one place (a CRM) instead of scattered across email, voicemail and spreadsheets.</li><li>People get an instant acknowledgment, and the team gets a task so no request is forgotten.</li><li>Automation handles the admin; staff, agents and clinicians keep every professional decision.</li><li>Each system is measured on response time, booked appointments and time saved on admin.</li></ul></div>
  <div class="toc"><b>Case studies</b><ol>{toc}</ol></div>
{body}
  <div class="related"><b>Related</b><ul><li><a href="../industries/">Industries I work with</a></li><li><a href="../services/lead-generation/">Lead generation systems</a></li><li><a href="../services/ai-automation/">AI automation and AI assistants</a></li><li><a href="../blog/speed-to-lead/">Speed to lead: why the first 5 minutes decide the sale</a></li></ul></div>
  <div class="cta">
    <h2>Want a system like this for your business?</h2>
    <p>Book a free 30-minute call. I'll look at how your inquiries are handled today and show you what to build first.</p>
    <a class="btn" href="../#book">Book a free call →</a>
  </div>
</article>
''' + foot('../')

os.makedirs(f'{ROOT}/case-studies', exist_ok=True)
open(f'{ROOT}/case-studies/index.html', 'w').write(work())
print('work ok')
