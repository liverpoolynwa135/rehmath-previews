import pathlib, sys
from site_page import page

TRADE_Q = dict(q1="What is the problem?", q2="How soon do you need help?",
               urg=[["Right now", "It needs sorting today"], ["This week", "In the next few days"], ["Just a quote", "No rush, planning ahead"]],
               msg="Hi {name}, I found you online. I need help with: {need}. Timing: {when}. Could you let me know when you could come out? Thanks")

BUSINESSES = {
    "a2b": dict(TRADE_Q,
        name="A2B Plumbing, Heating & Gas Repairs", trade="Plumbing & heating", area="Wigston, Leicester",
        tel="+447947409231", phone="07947 409231", email="a2bplumbing@yahoo.com", textable=True,
        rating="5.0 on Google from 100 reviews", rating_num=5.0, review_count=100,
        theme=dict(accent="#ff6b2c", accent2="#ffd2b8", deep="#0f2340", soft="#f2f6fb", on="#ffffff", accentText="#d9501a",
                   font="'Archivo',system-ui,sans-serif", font_url="Archivo:wght@600;800;900", weight=900),
        hero="bg1.jpg", hero_alt="A plumber working on pipework in a bright bathroom",
        headline="Warm homes, working boilers.",
        sub="Plumbing, heating and gas repairs across Wigston and Leicester. Boilers fitted, serviced and fixed, plus gas fires and radiators.",
        chapters=[
            dict(id="s-boilers", img="hero.jpg", alt="Boiler, expansion vessel and cylinder installed by A2B", kicker="Boilers",
                 title="New boilers, fitted properly", text="Boiler playing up or stopped working? A2B repair it or fit a new one, with tidy pipework and a yearly service to keep it running.",
                 services=["Boiler upgrades", "Boiler servicing"]),
            dict(id="s-plumbing", img="bg2.jpg", alt="Pipework being fixed under a sink", kicker="Plumbing",
                 title="Leaks fixed, no fuss", text="From leaking taps and blocked pipes to new radiators, everyday plumbing done cleanly and properly.",
                 services=["Plumbing", "Radiators"]),
            dict(id="s-gas", img="s3.jpg", alt="Boiler cupboard installation by A2B", kicker="Gas & landlords",
                 title="Gas work you can trust", text="Gas fires and appliances fitted, and gas safety certificates so landlords meet their legal duties to tenants.",
                 services=["Gas fires", "Landlord gas safety"]),
        ],
        work_kick="Our work", work_title="Real jobs, recently finished", work_lede="Photos of A2B's own jobs from their Google listing. Tap any photo to see it bigger.",
        gallery=[["hero.jpg", "Boiler and cylinder install"], ["s4.jpg", "Old boiler out, new one in"], ["s1.jpg", "Full heating system"],
                 ["s2.jpg", "Copper pipework"], ["s3.jpg", "Boiler cupboard"], ["s5.jpg", "Worcester boiler fitted"]],
        problems=[["No heating or hot water", "Boiler stopped or not firing"], ["Leak or dripping tap", "Pipes, taps, radiators"],
                  ["Boiler service", "Yearly check-up"], ["New boiler quote", "Replace an old boiler"],
                  ["Gas fire or appliance", "Fit, move or replace"], ["Landlord gas certificate", "CP12 safety check"]],
        help_img="bg3.jpg", contact_img="bg3.jpg", areas="Wigston, Leicester and surrounding areas",
        credit="Photos of our work from A2B's Google listing. Some background images from Unsplash.",
        hours=[[540, 1020], "24h", "24h", "24h", "24h", [480, 1020], [540, 1020]],
    ),
    "slades-florist": dict(
        name="Slades Florist & Greengrocers", trade="Florist & greengrocer", area="West Bridgford, Nottingham",
        tel="+441159813153", phone="0115 981 3153", email="shop@sladesflorist.co.uk", textable=False,
        rating="4.8 on Google from 409 reviews", rating_num=4.8, review_count=409,
        theme=dict(accent="#e23d82", accent2="#ffd1e3", deep="#1d3a2a", soft="#fbf3f6", on="#ffffff", accentText="#c42a6b",
                   font="'Fraunces',Georgia,serif", font_url="Fraunces:opsz,wght@9..144,600;9..144,700", weight=700),
        hero="hero.jpg", hero_alt="Buckets of fresh flowers on display inside Slades",
        headline="Fresh flowers, made with love since 1966.",
        sub="A family-run florist and greengrocer in West Bridgford. Bouquets for every occasion, wedding and funeral flowers, and quality fruit and veg.",
        chapters=[
            dict(id="s-bouquets", img="bouq.jpg", alt="A hand-tied bouquet of roses and hydrangeas by Slades", kicker="Bouquets",
                 title="Flowers for every moment", text="Birthdays, anniversaries, new babies, thank yous and get well soon. Same-day local delivery Monday to Saturday when you order by 12pm.",
                 services=["Birthday flowers", "Anniversary flowers", "Sympathy flowers"]),
            dict(id="s-weddings", img="wed.jpg", alt="A long top-table floral arrangement for a wedding by Slades", kicker="Weddings & funerals",
                 title="For the days that matter most", text="Wedding flowers designed around your day, and thoughtful funeral tributes, from wreaths and sprays to personalised letters.",
                 services=["Wedding flowers", "Funeral tributes"]),
            dict(id="s-greengrocer", img="veg.jpg", alt="Fresh mushrooms, tomatoes and peppers at Slades greengrocer", kicker="Greengrocer",
                 title="Fresh fruit and veg, too", text="Quality fruit and vegetables from the West Bridgford shop, plus fruit baskets, hampers and veg boxes.",
                 services=["Fruit & veg box or hamper"]),
        ],
        work_kick="Our flowers", work_title="Straight from the shop", work_lede="Photos from Slades' Google listing. Tap any photo to see it bigger.",
        gallery=[["shop.jpg", "The shop on Melton Road"], ["hero.jpg", "Fresh flowers in store"], ["wed.jpg", "Wedding top table"],
                 ["bouq.jpg", "Hand-tied bouquet"], ["lily.jpg", "Lilies and roses"], ["veg.jpg", "Fresh produce"]],
        q1="What would you like?", q2="When do you need it?",
        problems=[["A bouquet", "Birthday, anniversary or just because"], ["Wedding flowers", "Bridal, tables and venue"],
                  ["Funeral tribute", "Wreaths, sprays and letters"], ["Sympathy flowers", "Thoughtful and gentle"],
                  ["Fruit & veg box or hamper", "For home or as a gift"], ["Something else", "Ask the team"]],
        urg=[["Today", "Same-day delivery if ordered by 12pm, Mon to Sat"], ["This week", "In the next few days"], ["A future date", "Planning ahead"]],
        msg="Hi {name}, I found you online. I'd like to ask about: {need}. When: {when}. Could you let me know what you'd suggest? Thanks",
        help_img="lily.jpg", contact_img="shop.jpg", areas="West Bridgford and Nottingham, with local delivery",
        credit="Photos from Slades Florist & Greengrocers' Google listing.",
        hours=[None, [480, 1050], [480, 1050], [480, 1050], "?", "?", "?"],
    ),
    "ubeauty-clinic": dict(
        name="UBeauty Clinic", trade="Aesthetic clinic & spa", area="Nottingham city centre",
        tel="+447494955338", phone="07494 955338", email="info@ubeautyonline.com", textable=True,
        rating="4.8 on Google from 80 reviews", rating_num=4.8, review_count=80,
        theme=dict(accent="#b07a45", accent2="#f3e3d3", deep="#2a2230", soft="#f8f3ee", on="#ffffff", accentText="#956231",
                   font="'Playfair Display',Georgia,serif", font_url="Playfair+Display:wght@600;700", weight=700),
        hero="front.jpg", hero_alt="The UBeauty Clinic shopfront on Upper Parliament Street",
        headline="Skin, beauty and calm, in the heart of Nottingham.",
        sub="A medical aesthetic and wellness clinic on Upper Parliament Street, offering advanced skin treatments, laser hair removal, spa treatments and more.",
        chapters=[
            dict(id="s-aesthetics", img="st1.jpg", alt="A facial skin treatment in a clinic", kicker="Aesthetic clinic",
                 title="Advanced treatments, gentle hands", text="Laser hair removal, skin boosters and Profhilo, HIFU, radiofrequency, dermal fillers and anti-ageing treatments.",
                 services=["Laser hair removal", "Skin boosters / Profhilo", "Dermal fillers"]),
            dict(id="s-skin", img="st2.jpg", alt="Skincare being applied to the face", kicker="Skin",
                 title="Healthier, brighter skin", text="Chemical peels, microneedling and RF microneedling, fractional IPL and facials, tailored to your skin.",
                 services=["Chemical peel or microneedling", "Facial"]),
            dict(id="s-clinic", img="room.jpg", alt="A bright, modern treatment room at UBeauty", kicker="The clinic",
                 title="A calm, modern space", text="Spa treatments, cosmetics, gift vouchers and an academy, all under one roof at 91 Upper Parliament Street.",
                 services=["Spa treatment", "Gift voucher"]),
        ],
        work_kick="The clinic", work_title="Step inside UBeauty", work_lede="Photos from UBeauty's Google listing. Tap any photo to see it bigger.",
        gallery=[["front.jpg", "The clinic on Upper Parliament Street"], ["room.jpg", "Treatment room"], ["bldg.jpg", "UBeauty Clinic"], ["lash.jpg", "Lash extensions, before and after"]],
        q1="What are you interested in?", q2="When would you like to come in?",
        problems=[["Laser hair removal", "Smooth, long-lasting results"], ["Skin boosters / Profhilo", "Hydration and glow"],
                  ["Dermal fillers", "Book a consultation"], ["Chemical peel or microneedling", "Skin renewal"],
                  ["Facial or spa treatment", "Relax and refresh"], ["Gift voucher", "Treat someone"]],
        urg=[["This week", "As soon as possible"], ["In the next few weeks", "Flexible on dates"], ["Just a consultation", "I'd like advice first"]],
        msg="Hi {name}, I found you online. I'm interested in: {need}. Timing: {when}. Could you let me know availability and prices? Thanks",
        help_img="room.jpg", contact_img="bldg.jpg", areas="Nottingham city centre, 91 Upper Parliament Street, NG1 6LA",
        credit="Photos of the clinic from UBeauty's Google listing. Some treatment images from Unsplash.",
        hours=[[600, 1080], [540, 1110], [540, 1110], [540, 1110], [540, 1110], [540, 1110], [540, 1110]],
    ),
}


def build(slug, out="/home/claude/sites4"):
    b = BUSINESSES[slug]
    html = page(b)
    html = html.replace('src="img/hero.jpg" alt=', f'src="img/{b["hero"]}" alt=', 1)
    if not b["textable"]:
        em = b["email"]
        html = (html.replace(f'href="sms:{b["tel"]}">Send a text', f'href="mailto:{em}">Email us')
                    .replace(f'<a href="sms:{b["tel"]}">Text</a>', f'<a href="mailto:{em}">Email</a>')
                    .replace(">Send as a text<", ">Send by email<")
                    .replace("$('#smsGo').href='sms:'+D.tel+'?&body='+encodeURIComponent(t)",
                             f"$('#smsGo').href='mailto:{em}?subject='+encodeURIComponent('Enquiry from your website')+'&body='+encodeURIComponent(t)"))
        assert "sms:" not in html, slug
    d = pathlib.Path(out) / (slug if slug != "a2b" else "a2b")
    d.mkdir(parents=True, exist_ok=True)
    (d / "index.html").write_text(html)
    print("built", slug)


if __name__ == "__main__":
    for s in sys.argv[1:] or BUSINESSES:
        build(s)
