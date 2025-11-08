"""
Airport database for flight route planning from KFWQ.
Includes airports within range of a Cirrus SR22T (90-minute flight time).
"""

# Home airport
HOME_AIRPORT = {
    'code': 'KFWQ',
    'name': 'Fort Madison Municipal Airport',
    'lat': 40.6593,
    'lon': -91.3279,
    'city': 'Fort Madison',
    'state': 'IA'
}

# Destination airports within 90 minutes
AIRPORTS = [
    {
        'code': 'KCID',
        'name': 'The Eastern Iowa Airport',
        'lat': 41.8847,
        'lon': -91.7108,
        'city': 'Cedar Rapids',
        'state': 'IA',
        'restaurants': [
            'Red\'s Barrelhouse (on-field)',
            'Czech Village restaurants (5 min drive)',
            'NewBo District dining (10 min drive)'
        ],
        'attractions': [
            'National Czech & Slovak Museum',
            'Brucemore Mansion',
            'Cedar Rapids Museum of Art',
            'NewBo City Market'
        ],
        'fbo': 'Signature Flight Support',
        'runway': '9/27 - 6,999 ft',
        'notes': 'Great restaurant scene, courtesy car usually available'
    },
    {
        'code': 'KDSM',
        'name': 'Des Moines International Airport',
        'lat': 41.5340,
        'lon': -93.6631,
        'city': 'Des Moines',
        'state': 'IA',
        'restaurants': [
            'Waveland Cafe (near airport)',
            'Court Avenue District (downtown)',
            'East Village restaurants'
        ],
        'attractions': [
            'Iowa State Capitol',
            'Pappajohn Sculpture Park',
            'Des Moines Art Center',
            'Principal Riverwalk'
        ],
        'fbo': 'Signature Flight Support / Des Moines Jet Center',
        'runway': '13/31 - 9,003 ft',
        'notes': 'State capital, excellent dining downtown'
    },
    {
        'code': 'KDBQ',
        'name': 'Dubuque Regional Airport',
        'lat': 42.4020,
        'lon': -90.7095,
        'city': 'Dubuque',
        'state': 'IA',
        'restaurants': [
            'Caroline\'s Restaurant (on-field)',
            'Port of Dubuque restaurants',
            'Historic downtown dining'
        ],
        'attractions': [
            'National Mississippi River Museum',
            'Fenelon Place Elevator (shortest steepest railway)',
            'Crystal Lake Cave',
            'Historic Cable Car Square'
        ],
        'fbo': 'Dubuque Jet Center',
        'runway': '13/31 - 6,498 ft',
        'notes': 'Beautiful river town, Caroline\'s has excellent food!'
    },
    {
        'code': 'KSPI',
        'name': 'Abraham Lincoln Capital Airport',
        'lat': 39.8441,
        'lon': -89.6779,
        'city': 'Springfield',
        'state': 'IL',
        'restaurants': [
            'Incredibly Delicious (downtown)',
            'Cozy Dog Drive In (home of corn dog)',
            'D\'Arcy\'s Pint (horseshoe sandwich)'
        ],
        'attractions': [
            'Abraham Lincoln Presidential Library',
            'Lincoln Home National Historic Site',
            'Illinois State Capitol',
            'Route 66 attractions'
        ],
        'fbo': 'Capital City Jet Center',
        'runway': '4/22 - 8,000 ft',
        'notes': 'Lincoln history capital, try the famous horseshoe sandwich'
    },
    {
        'code': 'KPIA',
        'name': 'General Downing - Peoria International Airport',
        'lat': 40.6642,
        'lon': -89.6933,
        'city': 'Peoria',
        'state': 'IL',
        'restaurants': [
            'Ulrich\'s Rebellion Room',
            'Kelleher\'s Irish Pub',
            'Alexander\'s Steakhouse'
        ],
        'attractions': [
            'Caterpillar Visitors Center',
            'Peoria Riverfront Museum',
            'Wildlife Prairie Park',
            'Historic Warehouse District'
        ],
        'fbo': 'CSI Aviation',
        'runway': '13/31 - 10,104 ft',
        'notes': 'Home of Caterpillar, good BBQ scene'
    },
    {
        'code': 'KUIN',
        'name': 'Quincy Regional Airport',
        'lat': 39.9427,
        'lon': -91.1946,
        'city': 'Quincy',
        'state': 'IL',
        'restaurants': [
            'The Patio (on-field)',
            'Tiramisu (downtown)',
            'The Abbey Bar & Grill'
        ],
        'attractions': [
            'Historic Downtown Quincy',
            'Villa Kathrine (Moroccan castle)',
            'Quincy Museum',
            'Mississippi River views'
        ],
        'fbo': 'Quincy Flying Service',
        'runway': '4/22 - 7,099 ft',
        'notes': 'Very close! The Patio has great food and river views'
    },
    {
        'code': 'KMCW',
        'name': 'Mason City Municipal Airport',
        'lat': 43.1578,
        'lon': -93.3312,
        'city': 'Mason City',
        'state': 'IA',
        'restaurants': [
            'The Historic Park Inn (Frank Lloyd Wright)',
            'The Quarry (downtown)',
            'Cabin Coffee House'
        ],
        'attractions': [
            'Historic Park Inn (only Frank Lloyd Wright hotel)',
            'Music Man Square',
            'Clear Lake (nearby)',
            'Surf Ballroom (Buddy Holly last concert)'
        ],
        'fbo': 'Mason City Aviation',
        'runway': '12/30 - 6,501 ft',
        'notes': 'Aviation history (Buddy Holly crash site), Frank Lloyd Wright hotel'
    },
    {
        'code': 'KALO',
        'name': 'Waterloo Regional Airport',
        'lat': 42.5571,
        'lon': -92.4003,
        'city': 'Waterloo',
        'state': 'IA',
        'restaurants': [
            'Galleria de Paco',
            'Montage',
            'The Pump Haus'
        ],
        'attractions': [
            'John Deere Tractor & Engine Museum',
            'Grout Museum District',
            'Bluedorn Science Imaginarium',
            'Cedar Valley Lakes'
        ],
        'fbo': 'Waterloo Aviation',
        'runway': '6/24 - 8,401 ft',
        'notes': 'John Deere headquarters, good museums'
    },
    {
        'code': 'KCMI',
        'name': 'University of Illinois - Willard Airport',
        'lat': 40.0392,
        'lon': -88.2781,
        'city': 'Champaign/Urbana',
        'state': 'IL',
        'restaurants': [
            'Black Dog BBQ',
            'Bunny\'s Tavern',
            'Jupiter\'s Pizzeria',
            'Downtown Champaign dining'
        ],
        'attractions': [
            'University of Illinois campus',
            'Krannert Art Museum',
            'Japan House and Gardens',
            'Curtis Orchard & Pumpkin Patch'
        ],
        'fbo': 'Flightstar',
        'runway': '14R/32L - 8,000 ft',
        'notes': 'College town energy, great food scene'
    },
    {
        'code': 'KOTM',
        'name': 'Ottumwa Regional Airport',
        'lat': 41.1066,
        'lon': -92.4479,
        'city': 'Ottumwa',
        'state': 'IA',
        'restaurants': [
            'Canteen Lunch in the Alley (famous loose meat)',
            'Flippin Cow Creamery',
            'Whiskey River Bar & Grill'
        ],
        'attractions': [
            'American Gothic House (nearby Eldon)',
            'Airpower Museum',
            'Bridge View Center',
            'Birthplace of Radar O\'Reilly (M*A*S*H)'
        ],
        'fbo': 'Antique Airfield',
        'runway': '4/22 - 6,501 ft',
        'notes': 'Close by! Famous Canteen loose meat sandwiches, American Gothic House'
    },
    {
        'code': 'KIKV',
        'name': 'Ankeny Regional Airport',
        'lat': 41.6913,
        'lon': -93.5663,
        'city': 'Ankeny',
        'state': 'IA',
        'restaurants': [
            'Firetrucker Brewery',
            'The Iowa Taproom',
            'Brick Street Market',
            'Fong\'s Pizza'
        ],
        'attractions': [
            'High Trestle Trail Bridge',
            'Des Moines metro access',
            'Uptown Ankeny shopping',
            'Several breweries'
        ],
        'fbo': 'Ankeny Aviation',
        'runway': '18/36 - 5,500 ft',
        'notes': 'Quieter alternative to KDSM, great local food scene'
    },
    {
        'code': 'KC75',
        'name': 'Burlington Municipal Airport',
        'lat': 40.7832,
        'lon': -91.1255,
        'city': 'Burlington',
        'state': 'IA',
        'restaurants': [
            'Big Muddy\'s on the riverfront',
            'The Drake Restaurant',
            'Martini\'s Grille'
        ],
        'attractions': [
            'Snake Alley (crookedest street)',
            'Pzazz! Entertainment Complex',
            'Mississippi River waterfront',
            'Historic downtown architecture'
        ],
        'fbo': 'Southeast Iowa Regional Airport Authority',
        'runway': '12/30 - 6,000 ft',
        'notes': 'Very close! Historic river town, Snake Alley is unique'
    },
    {
        'code': 'KFSD',
        'name': 'Sioux Falls Regional Airport',
        'lat': 43.5820,
        'lon': -96.7419,
        'city': 'Sioux Falls',
        'state': 'SD',
        'restaurants': [
            'Parker\'s Bistro',
            'Phillips Avenue Diner',
            'M.B. Haskett Delicatessen',
            'Minervas Restaurant'
        ],
        'attractions': [
            'Falls Park and Big Sioux River',
            'SculptureWalk downtown',
            'Great Plains Zoo',
            'Washington Pavilion'
        ],
        'fbo': 'Corporate Air',
        'runway': '3/21 - 8,999 ft',
        'notes': 'Growing city, beautiful Falls Park, excellent restaurant scene'
    },
    {
        'code': 'KOXV',
        'name': 'Knoxville Municipal Airport',
        'lat': 41.2987,
        'lon': -93.1168,
        'city': 'Knoxville',
        'state': 'IA',
        'restaurants': [
            'Café on the Square',
            'Cellar Peanut Pub',
            'Yer Grandma\'s Kitchen'
        ],
        'attractions': [
            'Knoxville Raceway (Sprint Car Capital)',
            'National Sprint Car Hall of Fame',
            'Marion County Veterans Memorial',
            'Lake Red Rock (nearby)'
        ],
        'fbo': 'Knoxville Aero Service',
        'runway': '14/32 - 4,000 ft',
        'notes': 'Sprint car racing capital! Great if there\'s a race on Saturday'
    }
]
