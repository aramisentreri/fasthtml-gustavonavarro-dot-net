import os
from datetime import datetime

from fasthtml.common import *
from starlette.responses import RedirectResponse

from components import site_footer, site_header
from posts import format_post_date, get_post, list_posts
from text_content import (
    bio_education,
    bio_publications,
    welcome_intro_company,
    welcome_intro_p1,
    welcome_intro_p1_tail,
    welcome_intro_p2,
)

DIVERGENT_URL = "https://getdivergence.com"
CLIMBING_IMAGE = "https://www.travelyosemite.com/activities/adventure/media_1c904048e415b745b4f1ed100feb2147629d24493.jpg?format=jpg&optimize=medium&width=750"
WATER_IMAGE = "https://images.squarespace-cdn.com/content/69122177f6b7e81b4b881e02/eb3ec289-4a0e-451d-929a-19269830c2c0/10470F41-E469-470E-B392-651ECF14654F.webp?format=2500w"
FREEDIVING_IMAGE = "https://finsandfoamfreediving.com/assets/lakeside-class-16-9-091be1f7e9.webp"
FISHING_IMAGE = "https://static.wixstatic.com/media/288a03_a1ad0de0552c4741b7f58de311ff33fb~mv2.jpg/v1/fill/w_609,h_406,al_c,q_80,usm_0.66_1.00_0.01,enc_avif,quality_auto/288a03_a1ad0de0552c4741b7f58de311ff33fb~mv2.jpg"
TRAIN_IMAGE = "https://www.ncry.org/wp-content/uploads/2026/03/NCRy_Publicity_2026_CRHauf_2500px_01-2000x1200.jpg"
RUNNING_IMAGE = "https://berkeleyhalfmarathon.com/wp-content/uploads/2026/10/Half-Marathon.jpg"
TRIATHLON_IMAGE = "https://sanfranciscoswim.com/wp-content/uploads/2024/11/triathlongclincis.jpg"
BIKE_IMAGE = "https://storefrontcdn-f8gpavhvgfhggdgn.z03.azurefd.net/cdn/KQW/media/bmb-fit-header-slimC-33522cda-imported.jpg"

FONTS_LINK = (
    "https://fonts.googleapis.com/css2"
    "?family=Fraunces:opsz,wght@9..144,400;9..144,500;9..144,600"
    "&family=Inter:wght@400;500;600"
    "&family=IBM+Plex+Mono:wght@400;500"
    "&display=swap"
)

WORK_PROJECTS = [
    {
        "title": "Divergent Physics",
        "image": "hero_images/PXL_20240322_233906335~2.jpg",
        "url": DIVERGENT_URL,
        "blurb": (
            "AI-powered simulation automation for RF and antenna engineering "
            "teams. Sits on top of Ansys HFSS via official APIs — zero migration."
        ),
    },
    {
        "title": "Twitch — aramisentreri",
        "image": "hero_images/twitch.png",
        "url": "https://twitch.tv/aramisentreri",
        "blurb": (
            "Live computational physics: numerical simulation, scientific code, "
            "and math derivations on screen."
        ),
    },
]

FUN_PROJECTS = [
    {
        "title": "Quantum Physics for Engineers",
        "image": "hero_images/image-asset.jpeg",
        "url": "https://quantumphysicsforengineers.com/",
        "blurb": (
            "No advanced math, real applications — quantum physics built up "
            "from first principles through code."
        ),
    },
    {
        "title": "Bazaar of Dragons",
        "image": "hero_images/marketplace.jpg",
        "url": "https://bazaarofdragons.unicornplatform.page/",
        "blurb": "A marketplace for tabletop miniatures.",
    },
]

ARCHIVED_POSTS = [
    ("Covariant derivatives are hard",
     "2022-02-28",
     "https://aramisentreri.github.io/2022/02/28/covariant-derivatives-are-hard.html"),
    ("What the hell is a tensor anyways?",
     "2021-12-22",
     "https://aramisentreri.github.io/2021/12/22/what-the-hell-is-a-tensor-anyways.html"),
    ("Feynman's proof of the Maxwell equations",
     "2020-06-01",
     "https://aramisentreri.github.io/2020/06/01/feynman-maxwell-equations.html"),
]

EXPERIENCE_GROUPS = [
    (
        "Climbing",
        [
            {
                "title": "Outdoor Rock Climbing — Level 2",
                "provider": "Adventure Out · Castle Rock State Park, Los Gatos",
                "image": CLIMBING_IMAGE,
                "price": "$119 per person",
                "detail": "A four-hour small-group clinic for climbers with indoor gym experience. Gear is included; sessions recur on weekends.",
                "note": "Usually Saturdays and Sundays at 9am · up to 10 people",
                "url": "https://www.explorevia.com/usa/outdoor-rock-climbing-level-2-castle-rock-state-park_p-436524",
            },
            {
                "title": "Beginner Outdoor Rock Climbing",
                "provider": "Adventure Out · Castle Rock State Park, Los Gatos",
                "image": CLIMBING_IMAGE,
                "price": "$129 per person",
                "detail": "A first outdoor climbing day: four hours, a guided group, and all gear included.",
                "note": "Recurring weekend sessions",
                "url": "https://www.explorevia.com/usa/outdoor-rock-climbing-level-2-castle-rock-state-park_p-436524",
            },
            {
                "title": "Rock Climbing Anchors",
                "provider": "Adventure Out · Castle Rock State Park, Los Gatos",
                "image": CLIMBING_IMAGE,
                "price": "$165 per person",
                "detail": "A full-day clinic on building and evaluating outdoor climbing anchors. Gear is included.",
                "note": "Runs on a recurring calendar",
                "url": "https://www.adventurecentral.com/user/web/m/wfCalendar.aspx?AID=9966&CLUID=8d6cda02-b43f-4ce4-b7cd-54262f82ddc2",
            },
            {
                "title": "Beyond Basics Group Climbing Day",
                "provider": "Outdoor Adventure Club · Castle Rock or Pinnacles",
                "image": CLIMBING_IMAGE,
                "price": "$189 member · $229 non-member",
                "detail": "A full day with AMGA-trained guides, gear included, and a maximum 6:1 guide-to-climber ratio.",
                "note": "Future dates are posted on the club calendar",
                "url": "https://outdooradventureclub.com/events/",
            },
            {
                "title": "Yosemite Group Climbing Day",
                "provider": "Yosemite Mountaineering School · Yosemite Valley",
                "image": CLIMBING_IMAGE,
                "price": "$240 per person",
                "detail": "The classic Yosemite guided group climbing day — a little above the usual gift budget.",
                "note": "Typically offered daily from April through October",
                "url": "https://www.travelyosemite.com/activities/adventure/rock-climbing",
            },
        ],
    ),
    (
        "Freediving",
        [
            {
                "title": "Freediving-only Friday",
                "provider": "Spectre Dive Boat · Channel Islands",
                "image": WATER_IMAGE,
                "price": "$199 per person",
                "detail": "Two freediving sessions on the Channel Islands, with BBQ lunch, hot tub, and showers on board.",
                "note": "Friday trips · recurring schedule",
                "url": "https://www.spectreboat.com/freediving-adventures",
            },
            {
                "title": "Sunday Depth Training",
                "provider": "Fins and Foam · Lake Berryessa",
                "image": FREEDIVING_IMAGE,
                "price": "Free",
                "detail": "A community depth-training session for certified freedivers. This is buddy safety practice rather than instructor-supervised instruction.",
                "note": "Advanced freediving certification required · Sunday mornings, spring through Thanksgiving",
                "url": "https://finsandfoamfreediving.com/classes/depth-training",
            },
        ],
    ),
    (
        "Spearfishing",
        [
            {
                "title": "Introductory Freedive-Spearfishing",
                "provider": "Catch N Cook · Los Angeles or Monterey",
                "image": FISHING_IMAGE,
                "price": "$200 per person",
                "detail": "A three-hour guided, small-group introduction using a pole spear. The Monterey version is the closer option when dates are available.",
                "note": "Gear rental and a California fishing license are extra",
                "url": "https://www.catchncookcalifornia.com/openclasses",
            },
            {
                "title": "Spectre Hunt Day",
                "provider": "Spectre Dive Boat · Channel Islands",
                "image": WATER_IMAGE,
                "price": "$199 per person",
                "detail": "A Channel Islands freedive hunt day in open zones for the day's target species.",
                "note": "California fishing license required · recurring Friday schedule",
                "url": "https://www.spectreboat.com/freediving-adventures",
            },
        ],
    ),
    (
        "Gift-ready adventures",
        [
            {"title": "Tandem Paragliding", "provider": "High Wind · Mussel Rock", "image": "https://lh3.googleusercontent.com/eLhzvSsAtbgW3uhtBuSQEVxyqfBYNt7_QLxh7Sx9fKQcV94JZsXuBTxQkVetBfPcWHxOOQfDEc8KSkzg=s1200", "price": "$245", "detail": "A tandem paragliding flight along the coast.", "note": "Digital gift certificate · transferable · never expires", "url": "https://www.highwindparagliding.us/gift-certificates.html"},
            {"title": "Interactive Sailing", "provider": "Sausalito / San Francisco Bay", "image": "https://img.rezdy.com/PRODUCT_IMAGE/232779/ebf9892e021840d89267fcbca6d4d87eSSFB_0032_lg.jpg", "price": "$149", "detail": "A two-hour hands-on sail with time at the helm, passing the Golden Gate.", "note": "Gift certificate valid for 12 months", "url": "https://tiketi.rezdy.com/675096/gift-card-2hr-interactive-sailing-experience?iframe=1"},
            {"title": "AIARE Level 1 Avalanche Course", "provider": "Alpenglow Expeditions · Tahoe", "image": "https://alpenglowexpeditions.com/wp-content/uploads/2023/07/AIARE1_Feb1st-15-scaled-1.jpg", "price": "$595 weekday · $695 weekend", "detail": "A three-day introductory avalanche course for backcountry travelers.", "note": "Gift cards available · some backcountry touring experience needed", "url": "https://alpenglowexpeditions.com/adventure/aiare-1-3-day-avalanche-course"},
            {"title": "South Fork American River Rafting", "provider": "Experience Days · Coloma", "image": "https://www.xperiencedays.com/images/Whitewater-Rafting-South-Fork-XD-1580-001_700x410.jpg", "price": "$185 per person", "detail": "A full-day Class III rafting trip with BBQ lunch.", "note": "Gift certificates in any amount · season runs late May–September", "url": "https://www.xperiencedays.com/South_Fork_American_River_Rafting_Trips_California.html"},
            {"title": "Running Gait Analysis", "provider": "Running Fit Lab · Dublin", "image": RUNNING_IMAGE, "price": "$150", "detail": "A 60-minute video gait analysis with coaching.", "note": "Gift cards start at $125", "url": "https://runningfitlab.squarespace.com/running-gait-analysis-coaching"},
        ],
    ),
    (
        "Other sports & adventures",
        [
            {"title": "Freediving Intro — AIDA Level 1", "provider": "Fins and Foam · Marin", "image": FREEDIVING_IMAGE, "price": "$399 per person", "detail": "A beginner freediving course at the College of Marin pool, with all gear included.", "note": "Saturday sessions", "url": "https://finsandfoamfreediving.com/classes/beginner"},
            {"title": "Introductory Freedive-Spearfishing", "provider": "Catch N Cook · Monterey", "image": FISHING_IMAGE, "price": "$200 + $5 fee", "detail": "A Monterey introduction to freedive spearfishing.", "note": "About $300 all-in with rental gear and a fishing license", "url": "https://www.catchncookcalifornia.com/event-details/introductory-freedive-spearfishing-monterey-148"},
            {"title": "Half-Day Freedive Spearfishing", "provider": "Trinity Fork Outfitters · Northern California", "image": "https://trinityforkoutfitters.com/wp-content/uploads/2022/05/IMG_4046.jpg", "price": "$200 per person", "detail": "A half-day guided freedive spearfishing trip over NorCal's rocky reefs and kelp forests.", "note": "Longer multi-day trips also available", "url": "https://trinityforkoutfitters.com/?page_id=205"},
            {"title": "Intro to Spearfishing Course", "provider": "Odyssey Freediving · Monterey", "image": "https://odysseyfreediving.com/cdn/shop/files/brandon-edit-025_7d18ea25-ffdd-4ea5-b4b0-184564823a23.jpg?v=1730684201&width=1400", "price": "Price on request", "detail": "A beginner spearfishing course with instruction and a guided hunt — many students land their first fish.", "note": "Freediver courses also available · inquire for pricing", "url": "https://odysseyfreediving.com/pages/services"},
            {"title": "Canyoneering Day Trip", "provider": "Rock-N-Water · Coloma", "image": "https://static.wixstatic.com/media/0ad422_733a87efb7804f4ea03dd175adf0db25~mv2.jpg/v1/fill/w_1200,h_800,al_c,q_85,enc_auto/canyon.jpg", "price": "$101 per person", "detail": "A canyon day with gear and lunch included.", "note": "Faith-framed Christian camp", "url": "https://www.rocknwater.com/day-trips"},
            {"title": "Beginner Kitesurfing", "provider": "KiteTheBay · Treasure Island", "image": "https://framerusercontent.com/images/0L47ROp9a3GnsxQmoCbxHqlaME.webp", "price": "Price on request", "detail": "Boat-supported beginner kitesurfing lessons with gear included.", "note": "Ask provider for current lesson dates and price", "url": "https://www.kitethebay.com/"},
            {"title": "Wing Foiling Intro", "provider": "Boardsports California · Alameda", "image": "https://boardsportscalifornia.com/wp-content/uploads/2020/04/2020WING-SURFER_Action_HoverSUP_95_RobbyNaish_BerndRoediger_FrankieBees_FBEE0494_HiRes_RGB-800x445-1.jpg", "price": "$225", "detail": "An introductory wing-foiling lesson at Crown Beach.", "note": "Spring–summer availability", "url": "http://www.boardsportscalifornia.com/"},
            {"title": "PADI Open Water Scuba", "provider": "SF Scuba Schools", "image": WATER_IMAGE, "price": "$699 all-in · $449 referral", "detail": "An open-water scuba certification course.", "note": "Confirm referral eligibility with the school", "url": "https://sfscubaschools.com/faq/"},
            {"title": "Channel Islands Sea-Cave Kayaking", "provider": "Santa Barbara Adventure Company", "image": "https://www.sbadventureco.com/wp-content/uploads/2010/07/Island-Kayaking-Image-1-scaled.jpg", "price": "$285 + $72 ferry", "detail": "A roughly 6.5-hour sea-cave kayaking excursion in the Channel Islands.", "note": "Typically May–November", "url": "https://www.sbadventureco.com/adventures/channel-islands/"},
            {"title": "Private Spearfishing Charter", "provider": "Spearoholic · Channel Islands", "image": FISHING_IMAGE, "price": "$900 / 4 hr · $1,600 / 8 hr", "detail": "A private, gear-included spearfishing charter for up to four people.", "note": "Best suited to a group gift", "url": "https://www.spearoholic.com/services-1"},
        ],
    ),
    (
        "Adventures with Theo",
        [
            {"title": "Family Adventures in Animal Care", "provider": "Monterey Bay Aquarium · Monterey", "image": FREEDIVING_IMAGE, "price": "$35 per person + admission", "detail": "A child-focused animal-care tour designed for children under eight.", "note": "Saturdays and Sundays at 11am · adult admission $65 · Theo is free under five", "url": "https://www.montereybayaquarium.org/visit/schedule/family-adventures-in-animal-care-tour-2"},
            {"title": "Tandem Kayaking Together", "provider": "Sea Trek · Sausalito", "image": "https://www.seatrek.com/wp-content/uploads/2016/10/paddle-the-gate-with-sea-trek.jpg", "price": "$65 per hour", "detail": "A tandem kayak rental for a shared Bay outing.", "note": "No minimum age · life jackets provided", "url": "https://www.seatrek.com/kayak-and-sup-tours/"},
            {"title": "Family Surf Lesson", "provider": "Surf School Santa Cruz", "image": "https://ik.imagekit.io/gondolatravel/digitalocean-editor/images/c95d81ae-5dc9-4f96-9b7f-8007f4db01f6/88f2b80e-9a3d-4362-9311-533adad5800c?tr=w-1200,c-at_max,q-80,f-auto", "price": "$125–175 per person", "detail": "A family-friendly Santa Cruz surf lesson.", "note": "Ages three and up", "url": "http://surfschoolsantacruz.com/"},
            {"title": "Niles Canyon Railway", "provider": "Sunol", "image": TRAIN_IMAGE, "price": "$25 adult · $15 child", "detail": "A historic train ride through Niles Canyon.", "note": "2027 season begins in March", "url": "https://www.ncry.org/ride/2026-train-rides/"},
            {"title": "Berkeley Half Family Weekend", "provider": "Berkeley Half Marathon", "image": RUNNING_IMAGE, "price": "Kids 1K $19.99 · Family 1K $34.99", "detail": "A family race weekend in Berkeley.", "note": "Kids 1K: Nov 13, 2027 · Family 1K: Nov 14, 2027", "url": "https://berkeleyhalfmarathon.com"},
        ],
    ),
    (
        "Running & triathlon",
        [
            {"title": "Triathlon Winter Camp", "provider": "Giddy Up Multisport · Carlsbad", "image": TRIATHLON_IMAGE, "price": "$999 early bird · $1,200 after Dec 1", "detail": "A five-day winter training camp from Feb 17–21, 2027.", "note": "Accommodation not included · register by email with Coach Michellie", "url": "https://giddyupmultisports.com/camps"},
            {"title": "NORCAL Triathlon Camp", "provider": "AP Racing · Vacaville", "image": TRIATHLON_IMAGE, "price": "From $1,299", "detail": "An immersive swim, bike, and run training camp from Mar 16–21, 2027.", "note": "Lodging included", "url": "https://www.andypottsracing.com/experiences-store/p/norcal-camp-sznhl"},
            {"title": "Alcatraz Rehearsal Swim", "provider": "San Francisco Swim", "image": TRIATHLON_IMAGE, "price": "$200", "detail": "An Alcatraz-focused open-water swim rehearsal in San Francisco.", "note": "June 4, 2027", "url": "https://sanfranciscoswim.com/swims-and-events/training-triathlon-clinics/"},
            {"title": "Retül 3D Pro Bike Fit", "provider": "Black Mountain Bicycles / Mike's Bikes", "image": BIKE_IMAGE, "price": "$175 at Black Mountain · $300–450 at Mike's", "detail": "A professional 3D bike fit to dial in comfort and position.", "note": "Choose the fitter and appointment directly", "url": "https://www.blackmountainbicycles.com/pages/bike-fitting"},
            {"title": "Berkeley Half Marathon", "provider": "Berkeley", "image": RUNNING_IMAGE, "price": "Half $129.99 · 10K $69.98", "detail": "Race-day entry for the 2027 Berkeley Half Marathon weekend.", "note": "Sunday, Nov 14, 2027 · early-bird pricing", "url": "https://berkeleyhalfmarathon.com"},
        ],
    ),
]

# Password to view the experiences / wishlist page.
EXPERIENCES_PASSWORD = "Christmas2026"

# Gear wishlist. Add new items as dicts with: category, title, note, image, url.
GEAR_ITEMS = [
    {"category": "Car camping", "title": "Foldable SUV Car Mattress", "note": "Non-inflatable soft foam · folds down to stow in the trunk", "image": "https://m.media-amazon.com/images/I/71UkWimKJmL._AC_SL1500_.jpg", "url": "https://www.amazon.com/dp/B0H13VGLY9"},
    {"category": "Freediving", "title": "Lace-Thru Dive Weights", "note": "Sea Pearls vinyl-coated · need 14 lbs total (sold by the pound)", "image": "https://m.media-amazon.com/images/I/31dKdItpZkL._AC_SL1000_.jpg", "url": "https://www.amazon.com/dp/B00355CPZU"},
    {"category": "Freediving", "title": "GEAR AID Tanu Dive & Rescue Knife", "note": "3\" blunt-tip blade · line cutter · quick-release sheath", "image": "https://m.media-amazon.com/images/I/711DEfzklJL._AC_SL1500_.jpg", "url": "https://www.amazon.com/dp/B08CRSH7L9"},
    {"category": "Running", "title": "Nike AeroSwift Dri-FIT ADV Half-Length Tights", "note": "Men's · lightweight racing half-tights", "image": "https://static.nike.com/a/images/t_PDP_1280_v1/e667851d-3d5e-4472-9826-8be83794afe4/M+NK+DFADV+AROSWFT+BF+HTIGHT.png", "url": "https://www.nike.com/t/aeroswift-mens-dri-fit-adv-running-1-2-length-tights-3CFcKf/FN3369-011"},
    {"category": "Running", "title": "Nike Stride Dri-FIT Waffle Crew", "note": "Men's long-sleeve running top", "image": "https://static.nike.com/a/images/t_PDP_1280_v1/03d03ea5-afdf-4bfd-b7e5-6bd09b8e28d7/M+NK+DF+STRIDE+WAFFLE+CREW.png", "url": "https://www.nike.com/t/stride-mens-dri-fit-running-waffle-crew-3pllNN/HV2705-008"},
    {"category": "Triathlon", "title": "MY KILOMETRE Padded Trisuit", "note": "Men's short-sleeve · padded race triathlon suit", "image": "https://m.media-amazon.com/images/I/619MML+-X7L._AC_SL1500_.jpg", "url": "https://www.amazon.com/MY-KILOMETRE-Sleeve-Triathlon-Trisuit/dp/B0FX4ZPMGF"},
    {"category": "Running", "title": "Nathan Trail Mix Plus Hydration Belt", "note": "Two insulated flasks · storage pocket", "image": "https://m.media-amazon.com/images/I/61QcS7HEXJL._AC_SL1500_.jpg", "url": "https://www.amazon.com/dp/B0DSZ3MPDT"},
]


app = fast_app(
    pico=False,
    hdrs=(
        Meta(charset="UTF-8"),
        Meta(name="viewport", content="width=device-width, initial-scale=1.0"),
        Meta(name="description",
             content="Gustavo Navarro — mathematician, physicist, software engineer. "
                     "Founder, Divergent Physics."),
        Link(rel="preconnect", href="https://fonts.googleapis.com"),
        Link(rel="preconnect", href="https://fonts.gstatic.com", crossorigin=""),
        Link(rel="stylesheet", href=FONTS_LINK),
        Link(rel="stylesheet", href="/styles.css"),
    ),
    # Live-reload is a dev-only feature: it opens a WebSocket and reloads the
    # page whenever that connection drops. Behind a deployment proxy the socket
    # keeps dropping, which reloads the page every few seconds. Keep it off in
    # production; enable locally with DEV_LIVE_RELOAD=1.
    live=os.environ.get("DEV_LIVE_RELOAD") == "1",
)[0]

rt = app.route



def project_card(project):
    return A(
        Img(src=project["image"], alt=project["title"]),
        Div(
            H3(project["title"]),
            P(project["blurb"]),
            Span("Visit →", cls="project-arrow"),
            cls="project-info",
        ),
        href=project["url"],
        target="_blank",
        rel="noopener noreferrer",
        cls="project-link",
    )


def experience_card(experience):
    return Article(
        Img(
            src=experience["image"],
            alt="",
            loading="lazy",
            cls="experience-image",
        ),
        Div(
            P(experience["provider"], cls="experience-provider"),
            H3(experience["title"]),
            P(experience["detail"], cls="experience-detail"),
        ),
        Div(
            Span(experience["price"], cls="experience-price"),
            P(experience["note"], cls="experience-note"),
            A(
                "See dates & book →",
                href=experience["url"],
                target="_blank",
                rel="noopener noreferrer",
                cls="experience-link",
            ),
            cls="experience-meta",
        ),
        cls="experience-card",
    )


def gear_card(item):
    return Article(
        Img(
            src=item["image"],
            alt="",
            loading="lazy",
            cls="experience-image gear-image",
        ),
        Div(
            P(item["category"], cls="experience-provider"),
            H3(item["title"]),
            P(item["note"], cls="experience-detail"),
        ),
        Div(
            A(
                "View on Amazon →",
                href=item["url"],
                target="_blank",
                rel="noopener noreferrer",
                cls="experience-link",
            ),
            cls="experience-meta",
        ),
        cls="experience-card",
    )


def hero_section():
    return Section(
        Div(
            H1("Gustavo Navarro"),
            P("Mathematician · Physicist · Software · Founder, Divergent Physics",
              cls="hero-tagline"),
        ),
        Div(
            Img(src="profile_images/profile_with_son.jpg",
                alt="Gustavo Navarro",
                cls="hero-portrait"),
            cls="portrait-frame",
        ),
        cls="hero",
    )


def intro_section():
    return Section(
        Div(
            P(
                welcome_intro_p1,
                A(welcome_intro_company, href=DIVERGENT_URL,
                  target="_blank", rel="noopener noreferrer"),
                welcome_intro_p1_tail,
            ),
            P(welcome_intro_p2),
            cls="intro",
        ),
    )


def work_section():
    return Section(
        Span("01 — Work", cls="section-label"),
        H2("What I'm building"),
        Div(*[project_card(p) for p in WORK_PROJECTS], cls="projects"),
        id="work",
    )


def fun_section():
    return Section(
        Span("02 — For Fun", cls="section-label"),
        H2("Side projects"),
        Div(*[project_card(p) for p in FUN_PROJECTS], cls="projects"),
        id="fun",
    )


def about_section():
    edu_rows = []
    for label, body in bio_education:
        edu_rows.extend([Dt(label), Dd(P(body))])
    pub_rows = []
    for authors, citation in bio_publications:
        pub_rows.extend([Dt(authors), Dd(P(citation))])

    return Section(
        Span("03 — About", cls="section-label"),
        H2("Background"),
        Dl(*edu_rows, cls="about-grid"),
        H2("Publications", style="margin-top: 3rem;"),
        Dl(*pub_rows, cls="about-grid"),
        id="about",
    )


def contact_section():
    return Section(
        Span("04 — Contact", cls="section-label"),
        H2("Get in touch"),
        P("Open to collaboration, advising, and interesting problems."),
        Ul(
            Li(Span("Email", cls="label"),
               A("gustavo@getdivergence.com",
                 href="mailto:gustavo@getdivergence.com")),
            Li(Span("Company", cls="label"),
               A("getdivergence.com", href=DIVERGENT_URL,
                 target="_blank", rel="noopener noreferrer")),
            Li(Span("GitHub", cls="label"),
               A("@aramisentreri",
                 href="https://github.com/aramisentreri",
                 target="_blank", rel="noopener noreferrer")),
            cls="contact-list",
        ),
        id="contact",
    )


@app.get("/")
def home():
    year = datetime.now().year
    return (
        Title("Gustavo Navarro"),
        site_header(),
        Main(
            hero_section(),
            intro_section(),
            work_section(),
            fun_section(),
            about_section(),
            contact_section(),
            cls="container",
        ),
        site_footer(year),
    )


@app.get("/blog")
def blog():
    year = datetime.now().year
    posts = list_posts()

    if posts:
        post_items = [
            Li(
                A(
                    Span(format_post_date(p["date"]), cls="post-date"),
                    Div(
                        H2(p["title"]),
                        P(p["summary"], cls="post-summary") if p["summary"] else "",
                    ),
                    href=f"/blog/{p['slug']}",
                ),
                cls="post-list-item",
            )
            for p in posts
        ]
    else:
        post_items = [
            Li(
                P("No posts yet — porting things over from old notes.",
                  cls="post-summary"),
                cls="post-list-item",
                style="padding: 1.75rem 0;",
            )
        ]

    archived_items = [
        Li(
            A(Span(d, cls="archived-date"), title, href=url,
              target="_blank", rel="noopener noreferrer"),
        )
        for title, d, url in ARCHIVED_POSTS
    ]

    return (
        Title("Writing | Gustavo Navarro"),
        site_header(),
        Main(
            Section(
                Span("Writing", cls="section-label"),
                H1("Notes, drafts, and small explorations"),
                P("Mostly math, physics, and the occasional thing about teams "
                  "and software.", style="color: var(--ink-muted); max-width: 60ch;"),
                cls="blog-header",
            ),
            Ul(*post_items, cls="post-list"),
            Section(
                Span("Archive", cls="section-label"),
                H2("Older posts (external)"),
                P("These live on the old site at aramisentreri.github.io.",
                  style="color: var(--ink-muted);"),
                Ul(*archived_items, cls="archived-list"),
            ),
            cls="container",
        ),
        site_footer(year),
    )


def experiences_login_form(year, error=False):
    return (
        Title("Experiences | Gustavo Navarro"),
        site_header(),
        Main(
            Section(
                Span("Private", cls="section-label"),
                H1("Experience wishlist"),
                P("This page is password protected. Enter the password to continue."),
                Form(
                    Input(
                        type="password",
                        name="password",
                        placeholder="Password",
                        autofocus=True,
                        required=True,
                        cls="password-input",
                    ),
                    Button("Enter →", type="submit", cls="password-button"),
                    P("Incorrect password — try again.", cls="password-error")
                    if error else "",
                    method="post",
                    action="/experiences",
                    cls="password-form",
                ),
                cls="experience-header",
            ),
            cls="container",
        ),
        site_footer(year),
    )


def experiences_page(year):
    groups = [
        Section(
            H2(name),
            Div(*[experience_card(item) for item in items], cls="experience-grid"),
            cls="experience-group",
        )
        for name, items in EXPERIENCE_GROUPS
    ]
    gear = Section(
        H2("Gear"),
        Div(*[gear_card(item) for item in GEAR_ITEMS], cls="experience-grid"),
        cls="experience-group",
    )
    return (
        Title("Experiences | Gustavo Navarro"),
        site_header(),
        Main(
            Section(
                Span("Experience wishlist", cls="section-label"),
                H1("A few good days out"),
                P(
                    "Things I would genuinely love to do. If you're looking for a gift, "
                    "think of this as an inspiration set (even for myself), or actually pick an outing and book a spot directly with the guide or provider."
                    "If you are looking for gear, that's at the bottom <3."
                ),
                P(
                    "Prices and schedules change, so the provider link is the source of truth. "
                    "Most of these are guided group outings with recurring dates.",
                    cls="experience-disclaimer",
                ),
                cls="experience-header",
            ),
            *groups,
            gear,
            cls="container",
        ),
        site_footer(year),
    )


@app.get("/experiences")
def experiences(session):
    year = datetime.now().year
    if session.get("experiences_auth"):
        return experiences_page(year)
    return experiences_login_form(year)


@app.post("/experiences")
def experiences_login(session, password: str = ""):
    year = datetime.now().year
    if password == EXPERIENCES_PASSWORD:
        session["experiences_auth"] = True
        return RedirectResponse("/experiences", status_code=303)
    return experiences_login_form(year, error=True)


@app.get("/blog/{slug}")
def blog_post(slug: str):
    year = datetime.now().year
    post = get_post(slug)
    if post is None:
        return (
            Title("Not found"),
            site_header(),
            Main(
                Section(
                    H1("Not found"),
                    P("That post doesn't exist."),
                    A("← Back to writing", href="/blog", cls="post-back"),
                    cls="post-article",
                ),
                cls="container",
            ),
            site_footer(year),
        )

    return (
        Title(f"{post['title']} | Gustavo Navarro"),
        Script(
            "window.MathJax = {"
            "tex: {inlineMath: [['$', '$'], ['\\\\(', '\\\\)']], "
            "displayMath: [['$$', '$$'], ['\\\\[', '\\\\]']]}, "
            "svg: {fontCache: 'global'}, "
            "options: {skipHtmlTags: ['script', 'noscript', 'style', 'textarea', 'pre', 'code']}"
            "};"
        ),
        Script(
            src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-svg.js",
            id="MathJax-script",
            **{"async": True},
        ),
        site_header(),
        Main(
            Article(
                A("← Back to writing", href="/blog", cls="post-back"),
                Div(format_post_date(post["date"]), cls="post-meta"),
                H1(post["title"]),
                NotStr(post["html"]),
                cls="post-article",
            ),
            cls="container",
        ),
        site_footer(year),
    )


serve()
