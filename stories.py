"""Named story records, tightened from the supplied verified stories.md ledger."""
STORIES = [
    dict(id=1, kind='big', headline='FIRING SQUAD AT FORT HOOD', body='Supreme Court cleared the way Friday; Army to execute Nidal Hasan at 1 pm CT — first US military execution in 65 years; first by firing squad since 1945. Hasan killed 13 here in 2009.', why='The military’s first execution since 1961 ends 17 years of appeals.', region='North America', topic='Justice', label='OFFICIAL', source='Reuters / USA TODAY, 4 Dec 2026; Supreme Court / US Army'),
    dict(id=2, kind='big', headline='HORMUZ MINES HIT TANKERS', body='IRGC says three oil tankers struck mines and burned; two turned back.', why='One fifth of seaborne oil uses the strait.', region='Middle East', topic='Energy & shipping', label='CLAIM', source='Reuters / Xinhua, 4 Dec 2026; not independently verified'),
    dict(id=3, kind='big', headline='PAKISTAN MINE HOSTAGES', body='Gunmen took foreign hostages at Reko Diq; rescue launched.', why='Flagship mine investment at risk.', region='South Asia', topic='Security', label='REPORTED', source='Reuters, 5 Dec 2026'),
    dict(id=4, kind='big', headline='BEIRUT PATROL ATTACKED', body='Grenade and gunfire wounded three soldiers on airport road.', why='Army patrol hit amid Hezbollah standoff.', region='Middle East', topic='Security', label='REPORTED', source='Al Jazeera / Lebanese Army, 4 Dec 2026'),
    dict(id=5, kind='big', headline='BOLTON JAILED SIX MONTHS', body='Ex-US adviser gets six months and $2.25m fine for classified files.', why='Records case reaches a former adviser.', region='North America', topic='Justice', label='OFFICIAL', source='US federal court; Daily Caller / Fox News, 4 Dec 2026'),
    dict(id=6, kind='big', headline='US JOBS: 6,000 LOST', body='BLS: employers cut 6,000 jobs in November.', why='Labour market cools; stocks slide.', region='North America', topic='Economy', label='OFFICIAL', source='BLS via Neon Bulletin, 4 Dec 2026'),
    dict(id=7, kind='big', headline='BITCOIN BELOW $50,000', body='First breach in two years amid encryption fears; Nasdaq fell about 2%.', why='Crypto fear gauge hits record low.', region='Global markets', topic='Markets', label='REPORTED', source='WSJ, 5 Dec 2026'),
    dict(id=8, kind='big', headline='TUNISIA BOAT: 23 DEAD', body='At least 23 sub-Saharan migrants died, rights group says.', why='Another deadly Mediterranean crossing.', region='Africa', topic='Migration', label='REPORTED', source='Reuters, 4 Dec 2026'),
    dict(id=9, kind='big', headline='SAROV FIRE: FIVE KILLED', body='Five staff killed; Moscow says blast during explosives testing.', why='Fire at Russia’s nuclear research complex.', region='Europe', topic='Nuclear', label='REPORTED', source='Reuters / wh.news; Russian officials, 4 Dec 2026'),
    dict(id=10, kind='big', headline='KIM ENDS CHINA VISIT', body='KCNA: Kim concluded visit after meeting Xi Jinping.', why='Beijing tests its pull on Pyongyang.', region='East Asia', topic='Diplomacy', label='OFFICIAL', source='KCNA via reports, 5 Dec 2026'),
    dict(id=11, kind='big', headline='NOBEL PEACE CHAIR OUSTED', body='Labour denies Frydnes a second term, first in 125 years.', why='Committee independence faces a test.', region='Europe', topic='Politics', label='REPORTED', source='wh.news, 4 Dec 2026'),
    dict(id=12, kind='big', headline='INDIA: 33% WOMEN’S SEATS', body='Parliament passes women’s reservation and constituency-redraw bills.', why='One in three seats reserved for women.', region='South Asia', topic='Politics', label='REPORTED', source='studmentor.in assembly headlines, 5 Dec 2026'),
    dict(id=13, kind='big', headline='CHESS: SINDAROV STILL LEADS', body='Game 9: 41-move draw; Sindarov leads Gukesh by two points.', why='Champion has fewer games to catch up.', region='Sport', topic='Sport', label='REPORTED', source='The Hindu, 5 Dec 2026'),
    dict(id=14, kind='one-liner', headline='MADAGASCAR', body='Ex-president Rajoelina: terror-financing warrant.', why='', region='Africa', topic='Justice', label='OFFICIAL', source='Justice Ministry'),
    dict(id=15, kind='one-liner', headline='G20', body='Trump: Putin absent; Lavrov leads Russia delegation.', why='', region='North America', topic='Diplomacy', label='REPORTED', source='Reuters, 4 Dec 2026'),
    dict(id=16, kind='one-liner', headline='HONG KONG', body='Abby Choi: ex-husband, two in-laws get life.', why='', region='East Asia', topic='Justice', label='OFFICIAL', source='Court'),
    dict(id=17, kind='one-liner', headline='VENEZUELA', body='Gonzalez returns from two years in exile.', why='', region='Latin America', topic='Politics', label='REPORTED', source='BBC'),
    dict(id=18, kind='one-liner', headline='TSMC', body='Planned Arizona chip investment rises to $365bn.', why='', region='East Asia', topic='Technology', label='REPORTED', source='Neon Bulletin, 4 Dec 2026'),
    dict(id=19, kind='one-liner', headline='GAZA', body='Winter rains flood displacement camps.', why='', region='Middle East', topic='Humanitarian', label='REPORTED', source='studmentor.in, 5 Dec 2026'),
    dict(id=20, kind='one-liner', headline='UN', body='$2.8bn aid appeal for the Horn of Africa.', why='', region='Africa', topic='Humanitarian', label='OFFICIAL', source='UN'),
    dict(id=21, kind='one-liner', headline='GERMANY', body='Russian envoy summoned: drone hit Kyiv embassy.', why='', region='Europe', topic='Diplomacy', label='REPORTED', source='studmentor.in, 5 Dec 2026'),
    dict(id=22, kind='one-liner', headline='NVIDIA', body='Huang at House intelligence panel on 10 Dec.', why='', region='North America', topic='Technology', label='OFFICIAL', source='US House committee'),
    dict(id=23, kind='one-liner', headline='TEXAS', body='Hostage shooting: four deputies, child hurt; gunman killed.', why='', region='North America', topic='Crime', label='REPORTED', source='NY Post / Fox 26 Houston, 4 Dec 2026'),
    dict(id=24, kind='one-liner', headline='TORNADOES', body='Radar-confirmed strikes in Alabama, Mississippi.', why='', region='North America', topic='Weather', label='REPORTED', source='Fox Weather, 4 Dec 2026'),
    dict(id=25, kind='one-liner', headline='US HOUSE', body='GOP proposes stock-trading ban for president, justices, spouses.', why='', region='North America', topic='Politics', label='REPORTED', source='Daily Caller, 4 Dec 2026'),
]
MAP_PINS = [
 dict(number=1,x_frac=.17,y_frac=.47,region='Texas'),
 dict(number=2,x_frac=.59,y_frac=.60,region='Hormuz'),
 dict(number=3,x_frac=.64,y_frac=.40,region='Pakistan'),
 dict(number=4,x_frac=.54,y_frac=.38,region='Lebanon'),
 dict(number=5,x_frac=.24,y_frac=.18,region='Washington'),
 dict(number=6,x_frac=.28,y_frac=.47,region='Washington'),
 dict(number=7,x_frac=.06,y_frac=.73,region='GLOBAL'),
 dict(number=8,x_frac=.46,y_frac=.62,region='Tunisia'),
 dict(number=9,x_frac=.62,y_frac=.08,region='Sarov'),
 dict(number=10,x_frac=.80,y_frac=.38,region='China / NK'),
 dict(number=11,x_frac=.47,y_frac=.08,region='Norway'),
 dict(number=12,x_frac=.69,y_frac=.74,region='India'),
 dict(number=13,x_frac=.94,y_frac=.25,region='GLOBAL CHESS'),
]
DATE_CHECK = [
 'Estonia closed Russia border 30 Nov · Russian TV correspondent arrested 2 Dec · Duterte ICC trial began 2 Dec.',
 'Kim’s China visit began 3 Dec (only its end is today’s news) · 2009 Fort Hood shooting is background, not today’s news.',
]
FOOTER = ('SOURCES: Reuters · Al Jazeera · USA TODAY · BLS · KCNA · The Hindu · WSJ · Daily Caller — full ledger: stories.md. '
 'OFFICIAL = government/court/UN statement. REPORTED = named news outlet. CLAIM = asserted, not independently verified. SOURCES = see ledger. '
 'SATURDAY 5 DECEMBER 2026 · Built 08:00 CST, before later news; pending events: BUILD-NOTES.md.')
