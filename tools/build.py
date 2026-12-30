#!/usr/bin/env python3
"""Generate the DAC Spaces site (dac.com.sg) into ../site. Run: python3 tools/build.py"""
import html, json, os, re, sys, urllib.parse, datetime, hashlib
from pathlib import Path

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "site")
SITE = "https://dac.com.sg"
BRAND = "DAC Spaces"
LOGO = "/images/brand/dac-logo-800.png"  # yellow circle logo, also the default sharing image
EMAIL = "enquiry@dac.com.sg"
NAME = "PS Chua"
WA = "6587399468"
# Cloudflare Web Analytics site token (Cloudflare dashboard > Web Analytics > dac.com.sg > Manage site > JS snippet).
# Leave empty if Cloudflare injects the beacon automatically; set it to add the snippet to every page.
CF_BEACON_TOKEN = ""
PHONE_DISPLAY = "8739 9468"

UNITS = [
    {
        "slug": "tanjong-pagar-plaza-shop",
        "map": "Tanjong Pagar Plaza, Singapore",
        "area": "TP",
        "name": "Tanjong Pagar Plaza shopfront",
        "short": "Tanjong Pagar Plaza, shop",
        "kind": "Shop",
        "size": "302 sqft",
        "rent": 4113, "gst": True,
        "status": "Available now", "now": True,
        "location": "Tanjong Pagar Plaza, ground floor",
        "summary": "Small refurbished half shop on the ground floor, a short walk from Tanjong Pagar MRT, with a glass frontage, white walls, wood-look flooring and track lighting. Handed over empty, ready for viewing.",
        "facts": [
            ("Type", "Shop unit (HDB commercial)"),
            ("Floor area", "302 sqft, approximate"),
            ("Rent", "S$4,113 + GST a month"),
            ("Rent starts", "When HDB approves your trade, or 1 month after the lease starts, whichever is earlier"),
            ("Available", "Now, handed over empty"),
            ("Handover", "Empty unit, ready for your own fit-out"),
            ("Condition", "Refurbished: white walls, wood-look flooring, track lighting"),
            ("Frontage", "Glass sliding front onto the walkway"),
            ("Last use", "Pancake takeaway"),
            ("Toilet", "Toilet at the rear of this half"),
            ("Use", "Light takeaway, retail or services. Food use is subject to HDB's approval of each operator; no exhaust or heavy cooking. See [[HDB's examples of allowable trades]]"),
        ],
        "body": [
            "Rent starts only after HDB approves your trade, for up to 1 month. If HDB is still deciding 1 month after the lease starts, rent starts then. Approval is HDB's decision and is not guaranteed.",
            "A half shopfront facing the walkway at Tanjong Pagar Plaza, with the CBD office crowd and the estate's residents passing every day.",
            "The unit has been refreshed with white walls, wood-look flooring, track lighting and a glass sliding frontage, with a rear area, toilet and back door. It is handed over empty, ready for your own fit-out.",
            "Suits a light takeaway, such as coffee, drinks, desserts, snacks or food that is heated up or finished on site, as well as a retail shop or a service business. Food use needs no exhaust or heavy cooking, and each operator is subject to HDB's approval. The previous tenant ran a pancake takeaway.",
            "For food use, send us your business name, menu, layout and opening hours. We submit them to HDB for approval before the lease is signed, which usually takes 2 to 4 weeks. For other trades, check [[HDB's examples of allowable trades]] and message us before you plan your fit-out.",
        ],
        "seo_title": "Tanjong Pagar Plaza shop for rent, 302 sqft HDB shop, direct landlord",
        "h1": "Tanjong Pagar Plaza shop for rent",
        "faqs": [
            ("How much does it cost to rent this shop?", "The rent is {{rent:tanjong-pagar-plaza-shop}}. The minimum lease is 1 year, with a deposit of 1 month's rent for each year of the lease. You pay no agent fee."),
            ("Do I pay rent while waiting for HDB's approval?", "Not for the first month of the lease. Rent starts when HDB approves your trade or 1 month after the lease starts, whichever is earlier. HDB decides each case, so approval is not guaranteed."),
            ("Is it an HDB shop, and do I need to tender for it?", "It is an HDB commercial unit that is privately owned, so you rent it directly from the owner and there is no HDB tender. Your trade still needs to be one that HDB allows for the unit."),
            ("Can I run a takeaway or café here?", "Light takeaway is possible, such as coffee, drinks, desserts or snacks, subject to HDB's approval of each operator. There can be no exhaust or heavy cooking, and takeaway approval does not cover dining in."),
            ("Can I open a hair, nail or beauty salon?", "Hairdressing and beauty salons are among [[HDB's examples of allowable trades]]. Tell us your plan first so the use can be confirmed for this unit, and check the water points at the viewing."),
            ("How is it different from the showroom?", "Both are 302 sqft. This shop is empty and available now, with a toilet at the rear. The {{unit:tanjong-pagar-plaza-office}} is {{rent:tanjong-pagar-plaza-office}} and available within 1 month."),
        ],
        "zh": {
            "name": "Tanjong Pagar Plaza 底层店面",
            "short": "Tanjong Pagar Plaza，店面",
            "kind": "店面",
            "status": "现在可租",
            "location": "Tanjong Pagar Plaza，底层",
            "summary": "靠近丹戎巴葛（Tanjong Pagar）地铁站的底层半间小店面，已翻新：玻璃门面、白墙、木纹地板和轨道灯。空铺交付，随时可以预约看铺。",
            "facts": [
                ("类型", "店铺单位（HDB 商业单位）"),
                ("面积", "约 302 平方尺"),
                ("租金", "每月 S$4,113 + GST"),
                ("起租金日", "HDB 批准你的行业当天，或租约开始满 1 个月，以较早者为准"),
                ("可租日期", "现在，空铺交付"),
                ("交付", "空铺交付，可按自己的需要装修"),
                ("状况", "已翻新：白墙、木纹地板、轨道灯"),
                ("门面", "面向走廊的玻璃推拉门"),
                ("上一用途", "煎饼（pancake）外卖店"),
                ("洗手间", "这半间店后面有洗手间"),
                ("用途", "轻食外卖、零售或服务业。经营食品须由 HDB 逐一批准经营者；不可安装排烟设备或重度烹煮。可参考 [[HDB 列出的可经营行业例子]]"),
            ],
            "body": [
                "HDB 批准你的行业后才开始算租金，最多免租 1 个月。如果租约开始满 1 个月 HDB 仍未批复，租金就从那时起算。是否批准由 HDB 决定，我们不能保证。",
                "Tanjong Pagar Plaza 面向走廊的半间店面，每天都有 CBD 上班族和附近居民经过。",
                "单位已重新翻新：白墙、木纹地板、轨道灯和玻璃推拉门面，后面还有后区、洗手间和后门。空铺交付，可按你自己的品牌装修。",
                "适合轻食外卖，例如咖啡、饮料、甜品、小吃或现场加热、简单加工的食物，也适合零售店或服务业。经营食品不可安装排烟设备或重度烹煮，每个经营者都须获 HDB 批准。上一位租户经营煎饼（pancake）外卖。",
                "如经营食品，请把公司名称、菜单、店面布局和营业时间发给我们，我们会在签约前提交给 HDB 审批，一般需要 2 到 4 个星期。其他行业请先对照 [[HDB 列出的可经营行业例子]]，再联系我们确认后才规划装修。",
            ],
            "seo_title": "Tanjong Pagar Plaza 店面出租，302 平方尺，业主直租",
            "h1": "Tanjong Pagar Plaza 底层店面出租",
            "faqs": [
                ("租这间店面要多少钱？", "租金是{{rent:tanjong-pagar-plaza-shop}}。最短租期 1 年，每一年租期押一个月租金，不收中介费。"),
                ("等 HDB 批准期间要付租金吗？", "租约的第一个月内不用。租金从 HDB 批准你的行业当天，或租约开始满 1 个月起算，以较早者为准。每宗申请由 HDB 决定，不保证获批。"),
                ("这是 HDB 店铺吗？需要投标吗？", "这是私人拥有的 HDB 商业单位，直接向业主租，不需要参加 HDB 投标。经营的行业仍须是 HDB 允许该单位经营的。"),
                ("可以做外卖或咖啡店吗？", "可以考虑轻食外卖，例如咖啡、饮料、甜品或小吃，每个经营者都须获 HDB 批准。不可安装排烟设备或重度烹煮，外卖用途的批准也不包括堂食。"),
                ("可以开发廊、美甲或美容店吗？", "发廊和美容院都在 [[HDB 列出的可经营行业例子]] 之中。请先告诉我们你的计划，以便确认这个单位能否作此用途，看铺时也请留意水点位置。"),
                ("和展示厅有什么分别？", "两个单位都是 302 平方尺。这间店面空置，现在可租，后面有洗手间。{{unit:tanjong-pagar-plaza-office}} {{rent:tanjong-pagar-plaza-office}}，一个月内可租。"),
            ],
            "tour": {
                "title": "Tanjong Pagar Plaza 302 平方尺店面出租：实拍视频",
                "heading": "看看店面实拍",
                "caption": "店面实拍，16 秒，无声，中英文字幕。片中家具会清走，空铺交付。",
                "description": "新加坡 Tanjong Pagar Plaza 底层 302 平方尺店面出租，每月 S$4,113 + GST，现在可租，业主直租，免佣金。实拍玻璃门面、后区和门外走廊。片中家具会清走，空铺交付。",
            },
            "video": {
                "title": "Tanjong Pagar Plaza 302 平方尺店面出租：咖啡馆虚拟布置",
                "heading": "看看做成外卖咖啡店的样子",
                "caption": "店面空置、已翻新的样子，以及用 AI 虚拟布置成外卖咖啡店的效果。布置仅供参考：柜台、咖啡设备、家具、招牌和菜单都不包括在内，用途须为 HDB 批准该单位经营的行业。",
                "description": "新加坡 Tanjong Pagar Plaza 底层 302 平方尺店面出租，每月 S$4,113 + GST，现在可租，业主直租，免佣金。视频展示翻新后的空铺，以及用 AI 虚拟布置成咖啡馆的效果。布置仅供参考。",
            },
        },
        "tour": {
            "id": "i8XtTyXqnSQ",
            "title": "Tanjong Pagar Plaza shop for rent, 302 sqft: video of the shop",
            "heading": "Watch a video of the shop",
            "caption": "The real shop in 16 seconds, with no sound and captions in English and Chinese. The furniture shown will be cleared, and the shop is handed over empty.",
            "description": "A 302 sqft ground-floor shop at Tanjong Pagar Plaza, Singapore, for rent at S$4,113 + GST a month, available now and direct from the owner with no commission. The video shows the glass front, the rear room and the view onto the walkway. The furniture shown will be cleared and the shop is handed over empty.",
            "upload_date": "2026-12-27T17:35:00+08:00",
            "duration": "PT16S",
            "thumb": "/images/videos/tanjong-pagar-plaza-shop-tour.jpg",
            "vertical": True,
        },
        "video": {
            "id": "2sbl3O-3VJ4",
            "title": "Tanjong Pagar Plaza 302 sqft shop for rent: café virtual staging",
            "heading": "See it as a takeaway coffee counter",
            "caption": "The shop empty and refurbished, then virtually staged as a takeaway coffee counter. The staging is for illustration only: the counter, coffee equipment, furniture, signs and menu are not included, and the use must be an HDB-approved trade for the unit.",
            "description": "A 302 sqft ground-floor shop at Tanjong Pagar Plaza, Singapore, for rent at S$4,113 + GST a month, available now and direct from the owner with no commission. The video shows the empty, refurbished shop, then an AI virtual staging of it as a café. Staging is for illustration only.",
            "upload_date": "2026-12-14T15:00:00+08:00",
            "duration": "PT10S",
            "thumb": "/images/videos/tanjong-pagar-plaza-shop-cafe.jpg",
        },
    },
    {
        "slug": "tanjong-pagar-plaza-office",
        "map": "Tanjong Pagar Plaza, Singapore",
        "area": "TP",
        "name": "Tanjong Pagar Plaza showroom",
        "short": "Tanjong Pagar Plaza, showroom",
        "kind": "Showroom",
        "size": "302 sqft",
        "rent": 4994, "gst": True,
        "status": "Available within 1 month", "now": False,
        "location": "Tanjong Pagar Plaza",
        "summary": "Showroom unit a short walk from Tanjong Pagar MRT, with glass frontage and lighting installed, set up as an office at the moment. No built-in air-conditioning; the portable units in use now can be left for you.",
        "facts": [
            ("Type", "Showroom unit"),
            ("Floor area", "302 sqft, approximate"),
            ("Rent", "S$4,994 + GST a month"),
            ("Available", "Within 1 month"),
            ("Fit-out", "Glass frontage and lighting installed"),
            ("Air-conditioning", "None built in. The portable units in use now can be left for you if you want them; fixed air-con would be part of your own fit-out"),
            ("Water", "Water tap inside the unit"),
            ("Toilet", "None inside. There is a large public toilet in the plaza, and a shared toilet can be arranged if you need one"),
            ("Viewing", "By appointment"),
        ],
        "body": [
            "A showroom unit with the glass frontage and lighting already installed, used as an office at the moment. There is no built-in air-conditioning: the unit is cooled by portable units at the moment, and these can be left behind for you if you want them. If you prefer fixed air-con, it would need to be installed as part of your fit-out, subject to the usual approvals.",
            "The first photos show the unit empty; the last two show it furnished as an office. Ask what is included at handover.",
            "Comparing office space in Tanjong Pagar? This is a showroom unit, so it suits a business that shows products or meets clients in person, such as interior design, renovation materials or furnishings. The use must be approved for the unit: see [[HDB's examples of allowable trades]] and tell us your trade before you plan your fit-out.",
            "You can take over the unit within a month. It is in use at the moment, so viewings are by appointment.",
        ],
        "seo_title": "Tanjong Pagar Plaza showroom for rent, 302 sqft shop space, glass front",
        "h1": "Tanjong Pagar Plaza showroom for rent",
        "faqs": [
            ("How much does it cost to rent this showroom?", "The rent is {{rent:tanjong-pagar-plaza-office}}. The minimum lease is 1 year, with a deposit of 1 month's rent for each year of the lease. You pay no agent fee."),
            ("What kind of business suits it?", "Businesses that show products or meet clients in person. [[HDB's examples of allowable trades]] include showrooms for interior design, renovation materials and furnishings, as well as retail trades, beauty salons and tuition centres. The use must be approved for this unit, so tell us your trade first."),
            ("Do I need to renovate before moving in?", "The glass frontage and lighting are already installed. There is no built-in air-conditioning, but the portable units in use now can be left for you."),
            ("Does it have water and a toilet?", "There is a water tap inside, but no toilet. Tanjong Pagar Plaza has a large public toilet, and the 100AM mall, about 4 minutes' walk away, has large, clean ones too. If your business must have its own arrangement, a shared toilet can be arranged, so tell us when you enquire."),
            ("When can I view it and move in?", "Viewings are by appointment because the unit is in use. You can take over within a month."),
            ("How is it different from the shop?", "Both are 302 sqft. This showroom has its glass front and lighting in place. The {{unit:tanjong-pagar-plaza-shop}} is {{rent:tanjong-pagar-plaza-shop}}, handed over empty and available now, with a toilet at the rear."),
        ],
        "zh": {
            "name": "Tanjong Pagar Plaza 展示厅",
            "short": "Tanjong Pagar Plaza，展示厅",
            "kind": "展示厅",
            "status": "一个月内可租",
            "location": "Tanjong Pagar Plaza",
            "summary": "靠近丹戎巴葛（Tanjong Pagar）地铁站的展示厅单位，已装好玻璃门面和照明，目前用作办公室。没有内置冷气；目前使用的移动式冷气可以留给你。",
            "facts": [
                ("类型", "展示厅单位"),
                ("面积", "约 302 平方尺"),
                ("租金", "每月 S$4,994 + GST"),
                ("可租日期", "一个月内"),
                ("装修", "已装好玻璃门面和照明"),
                ("冷气", "没有内置冷气。目前使用的移动式冷气，如有需要可以留给你；固定冷气需作为你自己装修的一部分来安装"),
                ("用水", "单位内有水龙头"),
                ("洗手间", "单位内没有洗手间。广场内有宽敞的公共洗手间，如有需要也可以安排共用洗手间"),
                ("看房", "需预约"),
            ],
            "body": [
                "展示厅单位，玻璃门面和照明都已装好，目前用作办公室。单位没有内置冷气：目前用的是移动式冷气，如果你需要可以留下。如果想装固定冷气，需要在装修时自行安装，并按一般规定申请批准。",
                "前几张照片是单位空置时的样子，最后两张是布置成办公室的样子。交付时包括哪些物品，欢迎询问。",
                "正在比较丹戎巴葛（Tanjong Pagar）的办公空间？这是展示厅单位，适合需要展示产品或当面接待客户的生意，例如室内设计、装修材料或家居布置。用途须获批准：请先参考 [[HDB 列出的可经营行业例子]]，规划装修前告诉我们你的行业。",
                "一个月内即可接手。单位目前仍在使用，看房需要预约。",
            ],
            "seo_title": "Tanjong Pagar Plaza 展示厅出租，302 平方尺，已装修，业主直租",
            "h1": "Tanjong Pagar Plaza 展示厅出租",
            "faqs": [
                ("租这个展示厅要多少钱？", "租金是{{rent:tanjong-pagar-plaza-office}}。最短租期 1 年，每一年租期押一个月租金，不收中介费。"),
                ("适合什么生意？", "适合需要展示产品或当面接待客户的生意。[[HDB 列出的可经营行业例子]] 包括室内设计、装修材料和家居布置展示厅，也包括零售、美容院和补习中心。用途须获批准，请先告诉我们你的行业。"),
                ("入驻前需要装修吗？", "玻璃门面和照明已经装好。单位没有内置冷气，但目前使用的移动式冷气可以留给你。"),
                ("有水和洗手间吗？", "单位内有水龙头，但没有洗手间。Tanjong Pagar Plaza 内有宽敞的公共洗手间，步行约 4 分钟的 100AM 商场也有宽敞干净的洗手间。如果你的生意必须有洗手间，可以安排共用洗手间，咨询时请告诉我们。"),
                ("什么时候可以看房和入驻？", "单位目前仍在使用，看房需要预约。一个月内即可接手。"),
                ("和店面有什么分别？", "两个单位都是 302 平方尺。展示厅的玻璃门面和照明已经装好。{{unit:tanjong-pagar-plaza-shop}} {{rent:tanjong-pagar-plaza-shop}}，空铺交付，现在可租，后面有洗手间。"),
            ],
            "video": {
                "title": "Tanjong Pagar Plaza 302 平方尺单位出租：发廊虚拟布置",
                "heading": "看看做成发廊的样子",
                "caption": "单位现在作为办公室的样子，以及用 AI 虚拟布置成发廊的效果。布置仅供参考：发廊家具、洗头盆、壁挂冷气和招牌都不包括在内，经营的行业须获批准。",
                "description": "新加坡 Tanjong Pagar Plaza 302 平方尺单位出租，每月 S$4,994 + GST，业主直租，免佣金。视频展示单位目前作为办公室的样子，以及用 AI 虚拟布置成发廊的效果。布置仅供参考。",
            },
        },
        "video": {
            "id": "4X22DGuGU3o",
            "title": "Tanjong Pagar Plaza 302 sqft unit for rent: hair salon virtual staging",
            "heading": "See it as a hair salon",
            "caption": "The unit as an office today, then virtually staged as a hair salon. The staging is for illustration only: salon furniture, wash basins, wall-mounted air-con and signage are not included, and the trade must be approved for the unit.",
            "description": "A 302 sqft unit at Tanjong Pagar Plaza, Singapore, for rent at S$4,994 + GST a month, direct from the owner with no commission. The video shows the unit as an office today, then an AI virtual staging of it as a hair salon. Staging is for illustration only.",
            "upload_date": "2026-12-14T15:00:00+08:00",
            "duration": "PT12S",
            "thumb": "/images/videos/tanjong-pagar-plaza-office-hair-salon.jpg",
        },
    },
    {
        "slug": "enterprise-hub-warehouse",
        "map": "Enterprise Hub, 48 Toh Guan Road East, Singapore",
        "name": "Enterprise Hub B2 warehouse",
        "short": "Enterprise Hub, warehouse",
        "kind": "Warehouse",
        "size": "4,026 sqft",
        "rent": 8600, "gst": True,
        "status": "Available now", "now": True,
        "location": "48 Toh Guan Road East",
        "summary": "B2 industrial unit at 48 Toh Guan Road East, Jurong East, with three levels of racking, a mezzanine, an air-conditioned office and a 100A three-phase power supply.",
        "facts": [
            ("Type", "B2 industrial unit"),
            ("Floor area", "4,026 sqft, approximate"),
            ("Rent", "S$8,600 + GST a month, negotiable"),
            ("Available", "Now"),
            ("Address", "48 Toh Guan Road East, Enterprise Hub"),
            ("Floor level", "Level 3, a low floor in a ramp-up building"),
            ("Vehicle access", "Ramp-up, with 40-foot container access to the building"),
            ("Loading", "Roller shutter into the unit"),
            ("Parking", "2 car park lots included"),
            ("Toilet", "Own toilet"),
            ("Ceiling height", "7.7 m"),
            ("Floor loading", "15 kN/m²"),
            ("Power", "100A three-phase supply"),
            ("Fittings", "Three levels of racking, mezzanine, air-conditioned office"),
        ],
        "body": [
            "Suits online sellers, distributors and importers who store and pick goods in cartons. Three levels of racking, with walkways and stairs between them, are already installed and included in the rent.",
            "Need an open floor for a workshop or production? Tell us your trade and we can discuss the racking.",
            "This is a large B2 unit at Enterprise Hub, 48 Toh Guan Road East, in Jurong East. It is on a low floor of a ramp-up building, so vehicles can drive up.",
            "The mezzanine and air-conditioned office mean your admin team can sit with the stock. The 100A three-phase supply can run heavier machinery and equipment.",
            "The office photos show it with the current furniture and decor, which are not included.",
        ],
        "plan": {
            "file": "enterprise-hub-warehouse.png",
            "title": "Floor plan",
            "alt": "Floor plan of the Enterprise Hub warehouse with dimensions in mm: factory unit about 18,000 long and 7,000 wide between wall centres, roller shutter about 4,350 wide, stair, toilet, A/C ledge, and car park lots in front",
            "note": "This plan shows the entrance level only. The mezzanine, racking and office are not drawn, so it does not show the full 4,026 sqft. Dimensions are in mm. Figures marked ≈ are scaled from the approved plan, accurate to about 2%, so please confirm them on site.",
            "open": "Open full-size plan",
        },
        "seo_title": "B2 warehouse for rent, Enterprise Hub, Toh Guan Road East, 4,026 sqft",
        "h1": "Enterprise Hub B2 warehouse for rent",
        "zh": {
            "name": "Enterprise Hub B2 仓库",
            "short": "Enterprise Hub，仓库",
            "kind": "仓库",
            "status": "现在可租",
            "location": "48 Toh Guan Road East",
            "summary": "位于裕廊东 48 Toh Guan Road East 的 B2 工业单位，配有三层货架、夹层、有冷气的办公室和 100A 三相电。",
            "facts": [
                ("类型", "B2 工业单位"),
                ("面积", "约 4,026 平方尺"),
                ("租金", "每月 S$8,600 + GST，可议价"),
                ("可租日期", "现在"),
                ("地址", "48 Toh Guan Road East, Enterprise Hub"),
                ("楼层", "3 楼，低楼层，车辆坡道可上楼"),
                ("车辆进出", "坡道直上，40 尺货柜车可进入大楼"),
                ("装卸", "单位设有卷帘门"),
                ("停车", "包含 2 个停车位"),
                ("洗手间", "单位自带洗手间"),
                ("天花高度", "7.7 米"),
                ("楼板承重", "15 kN/m²"),
                ("电力", "100A 三相电"),
                ("设施", "三层货架、夹层、有冷气的办公室"),
            ],
            "body": [
                "适合网店卖家、分销商和进口商存放和拣取箱装货物。三层货架连走道和楼梯已经装好，包含在租金内。",
                "需要空旷的场地做车间或生产？告诉我们你的行业，货架可以商量。",
                "位于裕廊东（Jurong East）Enterprise Hub 的大面积 B2 单位。位于低楼层，车辆可沿坡道直接上楼。",
                "有夹层和有冷气的办公室，行政人员可以和货物在同一个地方办公。100A 三相电可以带动较重的机器和设备。",
                "办公室照片里的家具和摆设是目前的布置，不包括在内。",
            ],
            "plan": {
                "file": "enterprise-hub-warehouse.png",
                "title": "平面图",
                "alt": "Enterprise Hub 仓库平面图，尺寸以毫米标示：厂房长约 18,000，墙中到墙中宽约 7,000，卷帘门宽约 4,350，另有楼梯、洗手间、冷气机平台，以及门前的停车位",
                "note": "平面图只显示入口这一层，没有画出夹层、货架和办公室，因此不代表全部 4,026 平方尺。尺寸单位为毫米。标有 ≈ 的数字按核准图纸比例量得，误差约 2%，请以现场测量为准。",
                "open": "打开大图",
            },
            "seo_title": "Enterprise Hub B2 仓库出租，Toh Guan Road East，4,026 平方尺",
            "h1": "Enterprise Hub B2 仓库出租",
        },
    },
    {
        "slug": "lakefront-residences",
        "map": "The Lakefront Residences, Lakeside Drive, Singapore",
        "name": "Lakefront Residences, 4 bedrooms",
        "short": "Lakefront Residences",
        "kind": "Home",
        "size": "1,936 sqft",
        "rent": None, "gst": False,  # None = shown as "Rent on request" everywhere
        "status": "Ask for date", "now": False,
        "location": "Lakefront Residences, Jurong",
        "summary": "Ground-floor 4-bedroom apartment with a large private enclosed space and a shaded cabana. Partly furnished, with curtains, fridge, TV and air-con included.",
        "facts": [
            ("Type", "Condominium apartment, ground floor"),
            ("Bedrooms", "4"),
            ("Floor area", "1,936 sqft"),
            ("Rent", "On request (no GST on residential)"),
            ("Available", "Ask for the date"),
            ("Outdoor space", "Large private enclosed space with a shaded cabana"),
            ("Layout", "Living room opens straight onto the terrace; open kitchen with island"),
            ("Flooring", "Tiles in living areas, wood flooring in bedrooms"),
            ("Furnishing", "Partly furnished: curtains, fridge, TV and air-conditioning included"),
        ],
        "body": [
            "A ground-floor family apartment at The Lakefront Residences on Lakeside Drive, near Lakeside MRT, with four bedrooms and its own large enclosed outdoor space, including a shaded cabana.",
            "The living room opens through full-height sliding doors onto the terrace, and the open kitchen has an island facing the living area. Bedrooms have wood flooring and curtains, and the master bathroom has a double vanity and glass shower.",
            "Good for families who want a garden-like space without a landed home.",
        ],
        "seo_title": "Lakefront Residences for rent, 4-bedroom ground floor, 1,936 sqft",
        "h1": "Lakefront Residences 4-bedroom for rent",
        "zh": {
            "name": "Lakefront Residences，四房",
            "short": "Lakefront Residences",
            "kind": "住宅",
            "status": "日期请询问",
            "location": "Lakefront Residences，裕廊（Jurong）",
            "summary": "底楼四房公寓，带一大片私人围合空间和遮阳凉亭。部分家具，包括窗帘、冰箱、电视和冷气。",
            "facts": [
                ("类型", "公寓，底楼"),
                ("卧室", "4"),
                ("面积", "1,936 平方尺"),
                ("租金", "请询问（住宅不收 GST）"),
                ("可租日期", "日期请询问"),
                ("户外空间", "一大片私人围合空间，带遮阳凉亭"),
                ("格局", "客厅直通露台；开放式厨房带中岛"),
                ("地板", "公共区域铺瓷砖，卧室铺木地板"),
                ("家具", "部分家具：包括窗帘、冰箱、电视和冷气"),
            ],
            "body": [
                "The Lakefront Residences 底楼家庭公寓，位于 Lakeside Drive，靠近 Lakeside 地铁站，四间卧室，自带一大片围合的户外空间，还有遮阳凉亭。",
                "客厅通过落地推拉门直通露台，开放式厨房的中岛面向客厅。卧室铺木地板、配窗帘，主浴室有双洗手台和玻璃淋浴间。",
                "适合想要花园般的空间、又不必住有地住宅的家庭。",
            ],
            "seo_title": "Lakefront Residences 底楼四房出租，1,936 平方尺，业主直租",
            "h1": "Lakefront Residences 四房出租",
        },
    },
    # For sale, not for rent: "sale" switches off the rental wording (lease terms, deposit, rent) on its page.
    # The owner wants the price on request, and the unit number and yield left off the site.
    {
        "slug": "tanjong-pagar-plaza-shop-for-sale",
        "sale": True,
        "map": "Tanjong Pagar Plaza, Singapore",
        "area": "TP",
        "name": "Tanjong Pagar Plaza shop for sale",
        "short": "Tanjong Pagar Plaza, tenanted shop",
        "kind": "Shop",
        "size": "603 sqft",
        "rent": None, "gst": False,
        "status": "For sale", "now": True,
        "location": "Tanjong Pagar Plaza, ground floor",
        "summary": "Ground-floor HDB shop facing the central atrium, about 7 minutes' walk from Tanjong Pagar MRT. Sold with the existing tenant, at a rent of around S$9,500 a month.",
        "facts": [
            ("Type", "Shop unit (HDB commercial)"),
            ("Floor area", "603 sqft, approximate"),
            ("Price", "On request, no GST"),
            ("Tenancy", "Sold with the existing tenant"),
            ("Current rent", "Around S$9,500 a month"),
            ("Position", "Ground floor, facing the central atrium"),
            ("Frontage", "Glass front onto the walkway"),
            ("MRT", "About 7 minutes' walk to Tanjong Pagar"),
            ("Use", "See [[HDB's examples of allowable trades]]"),
            ("Approval", "The sale is subject to HDB's approval of the buyer"),
            ("Viewing", "By appointment, so the tenant is not disturbed"),
        ],
        "body": [
            "A ground-floor shop at Tanjong Pagar Plaza, facing the central atrium, with a glass front onto the walkway.",
            "The shop is sold with the tenant in place, so it suits an investor who wants rental income from day one. The current rent is around S$9,500 a month. Tenancy details are available on request.",
            "You deal directly with the owner and pay no agent fee. Message us for the price and to arrange a viewing.",
        ],
        "seo_title": "Tanjong Pagar Plaza shop for sale, 603 sqft HDB shop, tenanted",
        "h1": "Tanjong Pagar Plaza shop for sale",
        "faqs": [
            ("What is the asking price?", "The price is on request. Message us on WhatsApp and the owner will reply to you directly."),
            ("Is GST added to the price?", "No. There is no GST on this sale."),
            ("Is the shop empty?", "No. It is sold with the existing tenant, who pays around S$9,500 a month. Tenancy details are available on request."),
            ("Does HDB need to approve the sale?", "Yes. The sale is subject to HDB's approval of the buyer, and the shop can only be used for a trade HDB allows. See [[HDB's examples of allowable trades]]."),
            ("Is this one of the units for rent?", "No. The {{unit:tanjong-pagar-plaza-shop}} and the {{unit:tanjong-pagar-plaza-office}} are separate 302 sqft units for rent."),
        ],
        "zh": {
            "name": "Tanjong Pagar Plaza 店铺出售",
            "short": "Tanjong Pagar Plaza，连租约店铺",
            "kind": "店铺",
            "status": "出售",
            "location": "Tanjong Pagar Plaza，底层",
            "summary": "底层 HDB 店铺，面向中央中庭，步行约 7 分钟到丹戎巴葛（Tanjong Pagar）地铁站。连现有租约出售，目前月租约 S$9,500。",
            "facts": [
                ("类型", "店铺单位（HDB 商业单位）"),
                ("面积", "约 603 平方尺"),
                ("售价", "请询问，免 GST"),
                ("租约", "连现有租约出售"),
                ("目前租金", "每月约 S$9,500"),
                ("位置", "底层，面向中央中庭"),
                ("门面", "面向走廊的玻璃门面"),
                ("地铁", "步行约 7 分钟到丹戎巴葛（Tanjong Pagar）站"),
                ("用途", "可参考 [[HDB 列出的可经营行业例子]]"),
                ("审批", "买家须获 HDB 批准"),
                ("看铺", "需预约，以免打扰租户"),
            ],
            "body": [
                "Tanjong Pagar Plaza 底层店铺，面向中央中庭，玻璃门面朝向走廊。",
                "店铺连现有租约出售，适合希望一接手就有租金收入的投资者。目前月租约 S$9,500，租约详情请询问。",
                "直接与业主洽谈，不收中介费。欢迎联系我们询问价格和预约看铺。",
            ],
            "seo_title": "Tanjong Pagar Plaza 店铺出售，603 平方尺，连租约，业主直售",
            "h1": "Tanjong Pagar Plaza 底层店铺出售",
            "faqs": [
                ("售价是多少？", "价格请询问。请用 WhatsApp 联系，业主会直接回复你。"),
                ("售价要另加 GST 吗？", "不用，这次出售不收 GST。"),
                ("店铺是空置的吗？", "不是。店铺连现有租约出售，租户目前每月付约 S$9,500。租约详情请询问。"),
                ("出售需要 HDB 批准吗？", "需要。买家须获 HDB 批准，店铺也只能经营 HDB 允许的行业。可参考 [[HDB 列出的可经营行业例子]]。"),
                ("这是出租的单位之一吗？", "不是。{{unit:tanjong-pagar-plaza-shop}}和{{unit:tanjong-pagar-plaza-office}}是另外两个 302 平方尺的出租单位。"),
            ],
        },
    },
]


LANGS = ("en", "zh")
RENTALS = [u for u in UNITS if not u.get("sale")]
SALES = [u for u in UNITS if u.get("sale")]
PREFIX = {"en": "", "zh": "/zh"}
HTML_LANG = {"en": "en-SG", "zh": "zh-Hans-SG"}
HREFLANG = {"en": "en", "zh": "zh-Hans"}

AREA_TP = {
    "folder": "tanjong-pagar-area",
    "en": {
        "title": "Around Tanjong Pagar Plaza",
        "intro": "The plaza sits in the middle of Tanjong Pagar, between the CBD offices and the Duxton and Bernam homes, so the walkway sees office workers, residents and hotel guests through the day.",
        "photos": [
            ("pinnacle-duxton", "Pinnacle@Duxton and Tanjong Pagar Community Club"),
            ("hdb-blocks", "HDB blocks nearby, with CBD towers behind"),
            ("100am", "100AM mall on Tanjong Pagar Road"),
            ("oasia-carlton", "Oasia Hotel Downtown and Carlton City Hotel"),
            ("movenpick", "Movenpick hotel and new office towers nearby"),
            ("one-bernam", "One Bernam condominium"),
            ("onze", "Onze @ Tanjong Pagar"),
            ("office-tower", "New office tower nearby"),
        ],
    },
    "zh": {
        "title": "Tanjong Pagar Plaza 周边",
        "intro": "广场位于丹戎巴葛（Tanjong Pagar）的中心，介于 CBD 办公楼和 Duxton、Bernam 一带的住宅之间，走廊全天都有上班族、居民和酒店住客经过。",
        "photos": [
            ("pinnacle-duxton", "Pinnacle@Duxton 和丹戎巴葛民众俱乐部"),
            ("hdb-blocks", "附近的组屋，后面是 CBD 高楼"),
            ("100am", "Tanjong Pagar Road 上的 100AM 商场"),
            ("oasia-carlton", "Oasia Hotel Downtown 和 Carlton City Hotel"),
            ("movenpick", "附近的 Movenpick 酒店和新办公楼"),
            ("one-bernam", "One Bernam 公寓"),
            ("onze", "Onze @ Tanjong Pagar"),
            ("office-tower", "附近的新办公楼"),
        ],
    },
}

# Photos of the plaza around the two Tanjong Pagar Plaza units, shown on both unit pages.
# Faces are blurred where they are clear, and signage that names a company is removed.
PLAZA_TP = {
    "folder": "tanjong-pagar-plaza-walkway",
    "en": {
        "title": "Inside Tanjong Pagar Plaza",
        "intro": "The ground-floor walkway around the units, with neighbouring shops, the garden courtyard and the letterbox lobby.",
        "photos": [
            ("showroom-walkway-crowd", "Lunchtime crowd on the covered walkway outside the showroom"),
            ("walkway-to-lobby", "The showroom's glass front on the covered walkway"),
            ("showroom-frontage", "Neighbouring shops along the ground-floor walkway"),
            ("garden-walkway", "Shaded walkway beside the garden courtyard"),
            ("atrium", "Garden courtyard in the middle of the plaza, with shops on two levels"),
            ("mailbox-lobby", "Letterbox lobby off the walkway"),
        ],
    },
    "zh": {
        "title": "Tanjong Pagar Plaza 内部",
        "intro": "单位周围的底层走廊，有邻近的商店、花园中庭和信箱大厅。",
        "photos": [
            ("showroom-walkway-crowd", "午餐时间展示厅外有盖走廊上的人流"),
            ("walkway-to-lobby", "展示厅面向有盖走廊的玻璃门面"),
            ("showroom-frontage", "底层走廊旁的邻近商店"),
            ("garden-walkway", "花园中庭旁有遮荫的走廊"),
            ("atrium", "广场中央的花园中庭，上下两层都有商店"),
            ("mailbox-lobby", "走廊旁的信箱大厅"),
        ],
    },
}

# Plaza photos taken at the showroom for rent, left off the page of the shop for sale.
PLAZA_SHOWROOM = {"showroom-walkway-crowd", "walkway-to-lobby"}

PHOTO_ALT = {
    "en": {
        "lakefront-residences": {
            "01-living-dining": "Lakefront Residences living and dining room with cove lighting and ceiling fan, opening to the private terrace",
            "02-living-to-terrace": "Sliding doors from the living room straight onto the private enclosed space",
            "03-kitchen-island": "Open kitchen island facing the living room",
            "04-kitchen": "Kitchen with full-height fridge and long counter",
            "05-bedroom-garden-view": "Bedroom with wood flooring and full-height windows to the garden",
            "06-bedroom": "Bedroom with wood flooring, cove lighting and curtains",
            "07-bedroom-tv": "Bedroom with wall-mounted TV and window",
            "08-master-bathroom": "Master bathroom with double vanity and glass shower",
            "09-bathroom": "Bathroom with glass shower and vanity",
            "10-private-terrace": "Large tiled private terrace along the unit",
            "11-cabana": "Shaded cabana on the terrace overlooking the condo garden",
            "12-garden-view": "View from the terrace over the landscaped condo grounds",
            "13-private-enclosed-space": "Private enclosed space with tiled terrace, shaded cabana and water feature",
        },
        "enterprise-hub-warehouse": {
            "1-racking": "Enterprise Hub B2 warehouse unit with three levels of racking, mesh walkways and stairs",
            "2-racking-aisles": "Rows of racking on several levels with mesh walkways and a staircase up to the top level",
            "3-walkway-between-racks": "Mesh walkway running between the racks on the upper level",
            "5-loading-bay": "Loading area inside the roller shutter, with a door to the stairwell",
            "6-office": "The air-conditioned office inside the unit, shown with the current furniture and decor (not included)",
            "7-office-meeting-corner": "Another view of the office with track lighting and wood-look flooring; furniture and decor not included",
        },
        "tanjong-pagar-plaza-office": {
            "1-empty-length": "Tanjong Pagar Plaza showroom unit, empty, showing its full length with downlights and track lighting",
            "2-empty-from-door": "Empty showroom unit seen from the glass entrance, with wood-look flooring",
            "3-furnished-front": "The unit furnished as an office, seen through its glass frontage",
            "4-furnished-inside": "Inside the unit when furnished as an office, with workstations and a wall-mounted TV",
        },
        "tanjong-pagar-plaza-shop": {
            "1-glass-front": "Tanjong Pagar Plaza shop unit with glass sliding frontage onto the walkway",
            "2-rear-room-empty": "Empty rear area of the shop with wood-look flooring and back door",
            "3-inside-lighting": "Inside the shop: white walls, wood-look flooring, track lighting and wall light",
        },
        "tanjong-pagar-plaza-shop-for-sale": {
            "1-shopfront-walkway": "Glass-fronted ground-floor shop for sale on the covered walkway at Tanjong Pagar Plaza, with shop signs blurred",
        },
    },
    "zh": {
        "lakefront-residences": {
            "01-living-dining": "Lakefront Residences 客厅和饭厅，带灯槽和吊扇，通向私人露台",
            "02-living-to-terrace": "从客厅推拉门直接走到私人围合空间",
            "03-kitchen-island": "开放式厨房的中岛，面向客厅",
            "04-kitchen": "厨房，配落地大冰箱和长台面",
            "05-bedroom-garden-view": "卧室铺木地板，落地窗望向花园",
            "06-bedroom": "卧室铺木地板，带灯槽和窗帘",
            "07-bedroom-tv": "卧室配壁挂电视和窗户",
            "08-master-bathroom": "主浴室，双洗手台和玻璃淋浴间",
            "09-bathroom": "浴室，玻璃淋浴间和洗手台",
            "10-private-terrace": "沿着单位的大片瓷砖私人露台",
            "11-cabana": "露台上的遮阳凉亭，俯瞰公寓花园",
            "12-garden-view": "从露台望向公寓园景",
            "13-private-enclosed-space": "私人围合空间：瓷砖露台、遮阳凉亭和水景",
        },
        "enterprise-hub-warehouse": {
            "1-racking": "Enterprise Hub B2 仓库单位，三层货架、网格走道和楼梯",
            "2-racking-aisles": "多层货架排列整齐，有网格走道和通往顶层的楼梯",
            "3-walkway-between-racks": "上层货架之间的网格走道",
            "5-loading-bay": "卷帘门内的装卸区，旁边有门通往楼梯间",
            "6-office": "单位内有冷气的办公室，照片中是目前的家具和摆设（不包括在内）",
            "7-office-meeting-corner": "办公室另一角，有轨道灯和木纹地板；家具和摆设不包括在内",
        },
        "tanjong-pagar-plaza-office": {
            "1-empty-length": "Tanjong Pagar Plaza 展示厅单位（空置），可见整体长度、筒灯和轨道灯",
            "2-empty-from-door": "从玻璃入口看空置的展示厅单位，木纹地板",
            "3-furnished-front": "布置成办公室的单位，从玻璃门面看进去",
            "4-furnished-inside": "布置成办公室时的内部，有工作台和壁挂电视",
        },
        "tanjong-pagar-plaza-shop": {
            "1-glass-front": "Tanjong Pagar Plaza 店面，玻璃推拉门面向走廊",
            "2-rear-room-empty": "店面后区（空置），木纹地板和后门",
            "3-inside-lighting": "店内：白墙、木纹地板、轨道灯和壁灯",
        },
        "tanjong-pagar-plaza-shop-for-sale": {
            "1-shopfront-walkway": "Tanjong Pagar Plaza 底层有盖走廊旁出售的玻璃门面店铺，招牌已模糊处理",
        },
    },
}

LEASE_TERMS = {
    "en": [("Minimum lease", "1 year"), ("Deposit", "1 month's rent for each year of the lease")],
    "zh": [("最短租期", "1 年"), ("押金", "每一年租期押一个月租金")],
}

# Interface text in each language. Unit text lives in UNITS (English) and UNITS[i]["zh"] (Chinese).
T = {
    "en": {
        "skip": "Skip to content",
        "lang_nav": "Language",
        "wa_head": f"WhatsApp {PHONE_DISPLAY}",
        "foot1": f"Properties listed are offered directly by their owners. {BRAND} is not a property agency, and no agent fees or commission are charged.",
        "foot2": "Rents are monthly. Commercial and industrial rents exclude GST. Floor areas are approximate.",
        "privacy": "Privacy",
        "contact": "Contact",
        "dock_wa": "WhatsApp",
        "dock_call": f"Call {PHONE_DISPLAY}",
        "month": "a month",
        "wa_unit": "Hi, I'm interested in {name} at {money} a month, which I saw on dac.com.sg. Is it still available? I plan to use it for: ",
        "wa_gen": "Hi, I saw your properties on dac.com.sg and would like to ask about: ",
        "mail_unit": "Enquiry: {name}",
        "mail_gen": "Enquiry from dac.com.sg",
        "play": "Play video: ",
        "h1": "Four spaces for rent in Singapore.",
        "tagline_label": "DAC: Direct from the owner. Available to view. Commission-free.",
        "tagline": [("D", "irect from the owner"), ("A", "vailable to view"), ("C", "ommission-free")],
        "lede": "A shop and a showroom at Tanjong Pagar Plaza, a B2 warehouse at Enterprise Hub and a ground-floor home at Lakefront Residences.",
        "wa_us": "WhatsApp us",
        "board": "Units for lease",
        "details": "Details",
        "card_meta": "{size}, {money} a month. {status}.",
        "card_more": "Details and photos",
        "card_ask": "Ask about this unit",
        "how": "How leasing works here",
        "steps": [
            ("Message on WhatsApp.", "Say which unit you want and what you plan to use it for."),
            ("View the unit.", "We arrange the viewing with you directly."),
            ("Agree the terms.", "Minimum lease is 1 year, with a deposit of 1 month's rent for each year of the lease."),
            ("Sign with the landlord.", "The tenancy agreement is signed with the owner of the unit, with no agent in between."),
        ],
        "home_title": "Shop, showroom, warehouse and condo for rent in Singapore | DAC Spaces",
        "home_desc": "Tanjong Pagar Plaza shop and showroom, Enterprise Hub B2 warehouse and Lakefront Residences 4-bedroom for rent directly from the landlord. No agent fees.",
        "list_name": "Spaces for lease, direct from the landlord",
        "blog": "Blog",
        "blog_h1": "Property guides, from the owner's side",
        "blog_intro": "Plain answers to the questions we are asked about renting or buying shops, warehouses and homes in Singapore, with the official rules linked so you can check them.",
        "blog_title": "Blog: guides to renting shops, warehouses and homes in Singapore | DAC Spaces",
        "blog_desc": "Practical guides from a Singapore landlord: HDB shop approvals, B2 warehouse checks, upfront costs and how to rent safely without an agent.",
        "blog_home": "Property guides",
        "blog_all": "See all guides",
        "blog_related": "Guides for this unit",
        "blog_more": "More guides",
        "blog_by": "By DAC Spaces",
        "blog_date": "Published {date}",
        "blog_updated": "Updated {date}",
        "blog_short": "The short answer",
        "blog_faq": "Common questions",
        "blog_sources": "Sources",
        "blog_note": "This is general information, checked on {date}. It is not legal or tax advice, and rules change, so confirm your own case with the agency concerned.",
        "blog_units": "Units mentioned in this guide",
        "all_units": "All units",
        "photo_n": "{name}, photo {n}",
        "soon": "Photos coming soon",
        "ask_wa": "Ask about this unit on WhatsApp",
        "email": "Email {email}",
        "others": "Other units",
        "other_row": ", {size}, {money}",
        "rent_ask": "Rent on request",
        "wa_unit_ask": "Hi, I'm interested in {name}, which I saw on dac.com.sg. Is it still available, and what is the rent? I plan to use it for: ",
        "unit_desc": "{summary} {money}, leased directly by the landlord with no agent fees.",
        "privacy_stats": "We count visits with Cloudflare Web Analytics, which sets no cookies and does not identify you. It shows us totals such as page views and which pages are read.",
        "privacy_title": "Privacy | DAC Spaces",
        "privacy_desc": "How DAC Spaces handles your contact details.",
        "privacy_body": [
            "This website does not use forms, cookies for tracking or advertising, or user accounts. When you contact us on WhatsApp, by phone or by email, we see your name, number or email address, and what you write. If you play a video on a unit page, it loads from YouTube in privacy-enhanced mode; nothing loads from YouTube until you press play.",
            "We use these details only to answer your enquiry, arrange viewings and prepare a tenancy. We do not sell or share them for marketing.",
            f"To ask about or delete the details we hold, message us on WhatsApp at {PHONE_DISPLAY} or email {EMAIL}.",
        ],
        "nf_title": "Page not found | DAC Spaces",
        "nf_desc": "Page not found.",
        "nf_h1": "This page isn't here",
        "nf_body": "The unit may have been leased, or the link has changed. <a href=\"/\">See all units for lease</a>.",
        "trust_label": "Why rent here",
        "trust": [
            ("No commission", "Tenants pay no agent fees or commission."),
            ("Owner-direct", "Deal directly with the owner."),
            ("Real photos", "Photos are of the actual unit, not stock images."),
            ("Sign with the landlord", "Your tenancy agreement is with the owner directly."),
        ],
        "photos_n": "{n} photos",
        "per_month": "/ month",
        "swipe": "{n} photos · swipe for more, tap to enlarge",
        "map": "View map",
        "lb": {"label": "Photos", "close": "Close", "prev": "Previous photo", "next": "Next photo"},
        "from_owner": "Direct from owner",
        "faq": "Common questions",
        "faqs": [
            ("Do I pay any agent fee or commission?", "No. The units are leased directly by their owners, and tenants pay no agent fees or commission."),
            ("Who signs the tenancy agreement?", "The owner of the unit. There is no agent in between."),
            ("What are the lease terms?", "The minimum lease is 1 year. The deposit is 1 month's rent for each year of the lease, so a 2-year lease has a 2-month deposit."),
            ("Is GST included in the rent?", "Commercial and industrial rents are quoted before GST, which is added on top. Residential rent has no GST."),
            ("How do I arrange a viewing?", f"Message us on WhatsApp at {PHONE_DISPLAY} with the unit you want to see and the times that suit you. Units that are still in use are viewed by appointment."),
            ("Can I run any business in the shop?", "HDB shop units can only be used for the trades HDB approves for the unit. Check [[HDB's examples of allowable trades]], then message us before you plan your fit-out."),
        ],
        "enq_title": "Ask the owner",
        "enq_points": ["No agent fees or commission", "Sign directly with the owner", "Proof of ownership available on request at viewing", "Minimum lease 1 year"],
        "enq_call": f"Call {PHONE_DISPLAY}",
        "enq_mail": "Email us",
        "foot_tag": "Direct from the owner. Available to view. Commission-free.",
        "foot_contact": "Contact",
        "foot_units": "Units",
        "price_ask": "Price on request",
        "sale_board": "Shop for sale",
        "sale_head": "For sale by the owner",
        "sale_home_desc": " Also for sale: a tenanted shop at Tanjong Pagar Plaza.",
        "wa_sale": "Hi, I'm interested in the Tanjong Pagar Plaza shop for sale ({size}), which I saw on dac.com.sg. Please send me the price and details.",
        "sale_desc": "{summary} Price on request, no GST. Direct from the owner, no agent fee.",
        "sale_points": ["Direct from the owner, no agent fee", "Price on request, no GST", "Sold with the existing tenant", "Viewing by appointment"],
    },
    "zh": {
        "skip": "跳到正文",
        "lang_nav": "语言",
        "wa_head": f"WhatsApp {PHONE_DISPLAY}",
        "foot1": f"本网站所列物业均由业主直接出租或出售。{BRAND} 不是房地产中介，不收取任何中介费或佣金。",
        "foot2": "租金按月计算。商业和工业单位租金不含 GST。面积为约数。",
        "privacy": "隐私",
        "contact": "联系",
        "dock_wa": "WhatsApp",
        "dock_call": f"致电 {PHONE_DISPLAY}",
        "month": "每月",
        "wa_unit": "你好，我在 dac.com.sg 上看到 {name}（每月 {money}），想问还可以租吗？我打算用作：",
        "wa_gen": "你好，我在 dac.com.sg 上看到你们的物业，想咨询：",
        "mail_unit": "咨询：{name}",
        "mail_gen": "来自 dac.com.sg 的咨询",
        "play": "播放视频：",
        "h1": "新加坡四个空间出租",
        "tagline_label": "DAC：业主直租，可预约看房，免佣金。",
        "tagline": [("D", " 业主直租"), ("A", " 可预约看房"), ("C", " 免佣金")],
        "lede": "Tanjong Pagar Plaza 的店面和展示厅、Enterprise Hub 的 B2 仓库，以及 Lakefront Residences 的底楼住宅。",
        "wa_us": "WhatsApp 联系我们",
        "board": "出租单位",
        "details": "单位详情",
        "card_meta": "{size}，每月 {money}。{status}。",
        "card_more": "详情和照片",
        "card_ask": "询问这个单位",
        "how": "租赁流程",
        "steps": [
            ("WhatsApp 留言。", "告诉我们你想租哪个单位，以及打算做什么用途。"),
            ("看房。", "我们直接和你约看房时间。"),
            ("商定条款。", "最短租期 1 年，押金为每一年租期押一个月租金。"),
            ("与业主签约。", "租约直接与单位业主签订，中间没有中介。"),
        ],
        "home_title": "新加坡店面、展示厅、仓库和公寓出租，业主直租 | DAC Spaces",
        "home_desc": "Tanjong Pagar Plaza 店面和展示厅、Enterprise Hub B2 仓库、Lakefront Residences 底楼四房出租，业主直租，免中介费。",
        "list_name": "业主直租的出租空间",
        "blog": "房产指南",
        "blog_h1": "业主写的房产指南",
        "blog_intro": "大家常问我们的问题：在新加坡租或买店面、仓库和住宅要注意什么。答案写得直接，并附上官方规定的链接，方便你自己核对。",
        "blog_title": "租赁指南：在新加坡租店面、仓库和住宅 | DAC Spaces",
        "blog_desc": "新加坡业主写的实用指南：HDB 店铺用途审批、B2 仓库看房要点、签约前要准备多少钱，以及不经中介怎样安全租房。",
        "blog_home": "房产指南",
        "blog_all": "查看全部指南",
        "blog_related": "与这个单位有关的指南",
        "blog_more": "更多指南",
        "blog_by": "作者：DAC Spaces",
        "blog_date": "发布于 {date}",
        "blog_updated": "更新于 {date}",
        "blog_short": "简短回答",
        "blog_faq": "常见问题",
        "blog_sources": "资料来源",
        "blog_note": "以上为一般信息，核对日期为 {date}，不构成法律或税务意见。规定可能更改，请向有关机构确认你的具体情况。",
        "blog_units": "文中提到的单位",
        "all_units": "全部单位",
        "photo_n": "{name}，照片 {n}",
        "soon": "照片即将上传",
        "ask_wa": "在 WhatsApp 询问这个单位",
        "email": "发邮件至 {email}",
        "others": "其他单位",
        "other_row": "，{size}，{money}",
        "rent_ask": "租金请询问",
        "wa_unit_ask": "你好，我在 dac.com.sg 上看到 {name}，想问还可以租吗？租金是多少？我打算用作：",
        "unit_desc": "{summary} {money}，业主直租，免中介费。",
        "privacy_stats": "我们使用 Cloudflare Web Analytics 统计访问量。它不设置 cookie，也不会识别你的身份，只让我们看到浏览次数、哪些页面被阅读等总数。",
        "privacy_title": "隐私 | DAC Spaces",
        "privacy_desc": "DAC Spaces 如何处理你的联系资料。",
        "privacy_body": [
            "本网站不使用表单、追踪或广告 cookie，也没有用户账户。当你通过 WhatsApp、电话或电子邮件联系我们时，我们会看到你的名字、号码或电邮地址，以及你写的内容。如果你在单位页面播放视频，视频会以 YouTube 隐私增强模式加载；在你按下播放之前，不会从 YouTube 加载任何内容。",
            "我们只会用这些资料回复你的咨询、安排看房和准备租约，不会出售或分享给他人做营销。",
            f"如需查询或删除我们持有的资料，请 WhatsApp {PHONE_DISPLAY} 或发邮件至 {EMAIL}。",
        ],
        "nf_title": "找不到页面 | DAC Spaces",
        "nf_desc": "找不到页面。",
        "nf_h1": "找不到这个页面",
        "nf_body": "单位可能已经租出，或链接已更改。<a href=\"/zh/\">查看全部出租单位</a>。",
        "trust_label": "为什么在这里租",
        "trust": [
            ("免佣金", "租客无需支付任何中介费或佣金。"),
            ("业主直租", "直接与业主洽谈。"),
            ("实拍照片", "照片都是单位实景，不是图库图片。"),
            ("与业主签约", "租约直接与业主签订。"),
        ],
        "photos_n": "{n} 张照片",
        "per_month": "/ 月",
        "swipe": "共 {n} 张照片 · 左右滑动，点按放大",
        "map": "查看地图",
        "lb": {"label": "照片", "close": "关闭", "prev": "上一张", "next": "下一张"},
        "from_owner": "业主直租",
        "faq": "常见问题",
        "faqs": [
            ("需要付中介费或佣金吗？", "不需要。所有单位都由业主直接出租，租客无需支付任何中介费或佣金。"),
            ("租约和谁签？", "直接和单位业主签，中间没有中介。"),
            ("租赁条款是什么？", "最短租期 1 年。押金为每一年租期押一个月租金，例如租 2 年押 2 个月。"),
            ("租金含 GST 吗？", "商业和工业单位的租金不含 GST，GST 另计。住宅租金不收 GST。"),
            ("怎样预约看房？", f"WhatsApp {PHONE_DISPLAY}，告诉我们想看哪个单位和方便的时间。仍在使用中的单位需要预约看房。"),
            ("店面可以做任何生意吗？", "HDB 店铺单位只能经营 HDB 批准该单位的行业。规划装修前，请先对照 [[HDB 列出的可经营行业例子]]，再联系我们确认。"),
        ],
        "enq_title": "直接询问业主",
        "enq_points": ["免中介费、免佣金", "直接与业主签约", "看房时可要求出示业权证明", "最短租期 1 年"],
        "enq_call": f"致电 {PHONE_DISPLAY}",
        "enq_mail": "发邮件",
        "foot_tag": "业主直租 · 可预约看房 · 免佣金",
        "foot_contact": "联系",
        "foot_units": "单位",
        "price_ask": "价格请询问",
        "sale_board": "出售店铺",
        "sale_head": "业主直售",
        "sale_home_desc": "另有 Tanjong Pagar Plaza 连租约店铺出售。",
        "wa_sale": "你好，我在 dac.com.sg 看到 Tanjong Pagar Plaza 出售的店铺（{size}），想了解价格和详情。",
        "sale_desc": "{summary}价格请询问，免 GST。业主直售，免中介费。",
        "sale_points": ["业主直售，免中介费", "价格请询问，免 GST", "连现有租约出售", "看铺需预约"],
    },
}

FONT = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,300..800&display=swap" rel="stylesheet">'

e = html.escape

HDB_TRADES = "https://www.hdb.gov.sg/shops-and-offices/managing-an-hdb-shop-or-office/change-of-use/permissible-trades"


def rich(s):
    """Escape text, turning [[words]] into a link to HDB's allowable trades page."""
    return e(s).replace("[[", f'<a href="{HDB_TRADES}" target="_blank" rel="noopener">').replace("]]", "</a>")


def plain(s):
    return s.replace("[[", "").replace("]]", "")

# Small inline icons (decorative; the text next to them carries the meaning)
CHECK = '<svg class="ic" viewBox="0 0 20 20" aria-hidden="true"><path d="M4.5 10.5l3.5 3.5 7.5-8" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
WA_ICON = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3a9 9 0 0 0-7.8 13.5L3 21l4.6-1.2A9 9 0 1 0 12 3z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><path fill="currentColor" d="M9.2 8.2c.3-.3.7-.3.9 0l.9 1.3c.2.3.2.6 0 .9l-.4.5c.5 1 1.3 1.8 2.3 2.3l.5-.4c.3-.2.6-.2.9 0l1.3.9c.3.2.3.6 0 .9l-.6.6c-.6.6-1.6.7-2.4.2a9 9 0 0 1-4-4c-.5-.8-.4-1.8.2-2.4z"/></svg>'
PHONE_ICON = '<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M6.6 10.8a15.2 15.2 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1l-2.3 2.2z"/></svg>'


def tx(u, key, lang):
    """A unit's text in the given language, falling back to English."""
    if lang != "en" and key in u.get(lang, {}):
        return u[lang][key]
    return u[key]


def videos(u, lang):
    """The unit's videos in page order: "tour" is real footage, "video" is the staged one."""
    out = []
    for key in ("tour", "video"):
        if u.get(key):
            v = dict(u[key])
            if lang != "en":
                v.update(u.get(lang, {}).get(key, {}))
            out.append(v)
    return out


def size(u, lang):
    return u["size"].replace("sqft", "平方尺") if lang == "zh" else u["size"]


def url(path, lang):
    return PREFIX[lang] + path


def money(u, lang="en"):
    if u.get("sale"):
        return T[lang]["price_ask"]
    if u["rent"] is None:
        return T[lang]["rent_ask"]
    s = f"S${u['rent']:,}"
    return s + (" + GST" if u["gst"] else "")


def per_month(u, lang):
    """"/ month" after a rent, or nothing when the rent is on request."""
    return T[lang]["per_month"] if u["rent"] is not None else ""


def rent_text(u, lang):
    """The rent in a sentence: "S$4,113 + GST a month" or "Rent on request"."""
    if u["rent"] is None:
        return money(u, lang)
    return f"{money(u)} a month" if lang == "en" else f"每月 {money(u)}"


def wa_link(lang, u=None):
    t = T[lang]
    if u and u.get("sale"):
        return f"https://wa.me/{WA}?text=" + urllib.parse.quote(t["wa_sale"].format(size=size(u, lang)))
    msg = t["wa_unit" if u["rent"] is not None else "wa_unit_ask"].format(name=tx(u, "name", lang), money=money(u)) if u else t["wa_gen"]
    return f"https://wa.me/{WA}?text=" + urllib.parse.quote(msg)


def mail_link(lang, u=None):
    t = T[lang]
    subj = t["mail_unit"].format(name=tx(u, "name", lang)) if u else t["mail_gen"]
    return f"mailto:{EMAIL}?subject=" + urllib.parse.quote(subj)


def map_link(u):
    """Google Maps search for the building (never the unit number)."""
    return "https://www.google.com/maps/search/?api=1&query=" + urllib.parse.quote(u["map"])


def photos(u):
    d = OUT / "images" / u["slug"]
    if not d.exists():
        return []
    return sorted(p.name for p in d.iterdir() if p.suffix.lower() in (".jpg", ".jpeg", ".png", ".webp"))


def img_size(u, p):
    try:
        from PIL import Image
        return Image.open(OUT / "images" / u["slug"] / p).size
    except Exception:
        return (1600, 1200)


def plaza_size(f):
    try:
        from PIL import Image
        return Image.open(OUT / "images" / PLAZA_TP["folder"] / f"{f}.jpg").size
    except Exception:
        return (1413, 1060)


def orient(u, p):
    try:
        from PIL import Image
        w, h = Image.open(OUT / "images" / u["slug"] / p).size
        return "portrait" if h > w else "landscape"
    except Exception:
        return "landscape"


def lang_switch(path, lang, alternates):
    links = []
    for l, label in (("en", "EN"), ("zh", "中文")):
        href = url(path, l) if alternates else url("/", l)
        cur = ' aria-current="true"' if l == lang else ""
        links.append(f'<a href="{href}" hreflang="{HREFLANG[l]}" lang="{HREFLANG[l]}"{cur}>{label}</a>')
    return f'<nav class="lang" aria-label="{T[lang]["lang_nav"]}">' + "".join(links) + "</nav>"


def page(lang, title, desc, path, body, og_image=None, ld=None, alternates=True, index=True, unit=None, og_type="website"):
    """path is the page's path without the language prefix, e.g. "/privacy/".
    index=False is for pages that must stay out of search (the 404 page): noindex and no canonical.
    On a unit page, pass unit so every WhatsApp button pre-fills that unit's name."""
    t = T[lang]
    wa = wa_link(lang, unit)
    canon = SITE + url(path, lang)
    head_index = f'<link rel="canonical" href="{canon}">' if index else '<meta name="robots" content="noindex">'
    og = f'<meta property="og:image" content="{SITE}{og_image or LOGO}">'
    alt = ""
    if alternates:
        alt = "".join(f'<link rel="alternate" hreflang="{HREFLANG[l]}" href="{SITE}{url(path, l)}">\n' for l in LANGS)
        alt += f'<link rel="alternate" hreflang="x-default" href="{SITE}{path}">\n'
    home = url("/", lang)
    privacy = f'<a href="{url("/privacy/", lang)}">{t["privacy"]}</a>'
    foot_units = "".join(f'<li><a href="{url("/" + u["slug"] + "/", lang)}">{e(tx(u, "name", lang))}</a></li>' for u in UNITS)
    return f"""<!DOCTYPE html>
<html lang="{HTML_LANG[lang]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
{head_index}
{alt}<meta property="og:type" content="{og_type}">
<meta property="og:locale" content="{'zh_CN' if lang == 'zh' else 'en_SG'}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canon}">
{og}
{ld_tag(ld)}
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" href="/favicon-48.png" type="image/png" sizes="48x48">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
{FONT}
<link rel="stylesheet" href="/style.css">
{beacon()}</head>
<body>
<a class="skip" href="#main">{t['skip']}</a>
<div class="topbar"><header class="top">
  <a class="brand" href="{home}"><img src="/images/brand/dac-mark-96.png" alt="" width="40" height="40"><span>{BRAND}<small>{t['from_owner']}</small></span></a>
  <div class="top-actions">
    <a class="top-link" href="{url('/blog/', lang)}">{t['blog']}</a>
    {lang_switch(path, lang, alternates)}
    <a class="btn btn-wa" href="{wa}">{WA_ICON}{t['wa_head']}</a>
  </div>
</header></div>
<main id="main">
{body}
</main>
<footer class="foot"><div class="foot-in">
  <div class="foot-cols">
    <div class="foot-brand">
      <p class="foot-name"><img src="/images/brand/dac-mark-96.png" alt="" width="36" height="36" loading="lazy">{BRAND}</p>
      <p>{t['foot_tag']}</p>
    </div>
    <div>
      <p class="foot-h">{t['foot_units']}</p>
      <ul>{foot_units}</ul>
    </div>
    <div>
      <p class="foot-h">{t['foot_contact']}</p>
      <ul>
        <li><a href="{wa_link(lang)}">WhatsApp {PHONE_DISPLAY}</a></li>
        <li><a href="tel:+65{WA[2:]}">{t['dock_call']}</a></li>
        <li><a href="{mail_link(lang)}">{EMAIL}</a></li>
      </ul>
    </div>
  </div>
  <div class="foot-small">
    <p>{t['foot1']}</p>
    <p>{t['foot2']}</p>
    <p><a href="{url('/blog/', lang)}">{t['blog']}</a> · {privacy}</p>
  </div>
</div></footer>
<nav class="dock" aria-label="{t['contact']}">
  <a class="btn btn-wa" href="{wa}">{WA_ICON}{t['dock_wa']}</a>
  <a class="btn btn-call" href="tel:+65{WA[2:]}">{t['dock_call']}</a>
</nav>
</body>
</html>
"""


def beacon():
    """Cloudflare Web Analytics (no cookies). Empty until CF_BEACON_TOKEN is set."""
    if not CF_BEACON_TOKEN:
        return ""
    return ("<script defer src=\"https://static.cloudflareinsights.com/beacon.min.js\" "
            f"data-cf-beacon='{{\"token\": \"{CF_BEACON_TOKEN}\"}}'></script>\n")


def ld_tag(ld):
    if not ld:
        return ""
    return '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace("</", "<\\/") + "</script>"


def unit_ld(u, lang):
    name = tx(u, "name", lang)
    ph = photos(u)
    ld = {
        "@context": "https://schema.org",
        "@type": "RealEstateListing",
        "name": name,
        "description": tx(u, "summary", lang),
        "url": f"{SITE}{url('/' + u['slug'] + '/', lang)}",
        "inLanguage": HREFLANG[lang],
        "about": {"@type": "Place", "name": name, "address": {"@type": "PostalAddress", "streetAddress": u["location"], "addressCountry": "SG"}},
        "offers": {
            "@type": "Offer",
            "businessFunction": "http://purl.org/goodrelations/v1#LeaseOut",
            "price": u["rent"],
            "priceCurrency": "SGD",
            "priceSpecification": {"@type": "UnitPriceSpecification", "price": u["rent"], "priceCurrency": "SGD", "unitText": "MONTH", "valueAddedTaxIncluded": False if u["gst"] else True},
            "availability": "https://schema.org/InStock" if u["now"] else "https://schema.org/PreOrder",
            "seller": {"@type": "Organization", "name": BRAND, "logo": SITE + LOGO, "telephone": f"+{WA}", "email": EMAIL},
        },
    }
    if u["rent"] is None:
        del ld["offers"]["price"], ld["offers"]["priceCurrency"], ld["offers"]["priceSpecification"]
    if u.get("sale"):
        ld["offers"]["businessFunction"] = "http://purl.org/goodrelations/v1#Sell"
    if ph:
        ld["image"] = [f"{SITE}/images/{u['slug']}/{p}" for p in ph]
    return ld


def breadcrumb_ld(u, lang):
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": T[lang]["all_units"], "item": SITE + url("/", lang)},
            {"@type": "ListItem", "position": 2, "name": tx(u, "name", lang), "item": SITE + url("/" + u["slug"] + "/", lang)},
        ],
    }


def video_ld(v):
    return {
        "@context": "https://schema.org",
        "@type": "VideoObject",
        "name": v["title"],
        "description": v["description"],
        "thumbnailUrl": SITE + v["thumb"],
        "uploadDate": v["upload_date"],
        "duration": v["duration"],
        "embedUrl": f"https://www.youtube-nocookie.com/embed/{v['id']}",
        "contentUrl": f"https://www.youtube.com/watch?v={v['id']}",
        "inLanguage": "en-SG",
        "contentLocation": {"@type": "Place", "name": "Tanjong Pagar Plaza", "address": {"@type": "PostalAddress", "addressLocality": "Singapore", "addressCountry": "SG"}},
    }


def video_section(u, lang):
    vs = videos(u, lang)
    if not vs:
        return ""
    items = ""
    for v in vs:
        cls, w, h = (" is-vertical", 720, 1280) if v.get("vertical") else ("", 1280, 720)
        items += f"""<div class="video-item{cls}">
  <h2>{e(v['heading'])}</h2>
  <a class="video-play" href="https://www.youtube.com/watch?v={v['id']}" data-id="{v['id']}" aria-label="{e(T[lang]['play'] + v['title'])}">
    <img src="{v['thumb']}" alt="{e(v['title'])}" loading="lazy" width="{w}" height="{h}">
    <span class="play-icon" aria-hidden="true"></span>
  </a>
  <p class="video-caption">{e(v['caption'])}</p>
</div>
"""
    # Click-to-play: nothing loads from YouTube until the visitor presses play.
    return f"""<section class="video">
{items}</section>
<script>document.querySelectorAll('.video-play').forEach(function(a){{a.addEventListener('click',function(ev){{ev.preventDefault();var f=document.createElement('iframe');f.src='https://www.youtube-nocookie.com/embed/'+a.dataset.id+'?autoplay=1&rel=0';f.title=a.getAttribute('aria-label');f.allow='autoplay; encrypted-media; picture-in-picture';f.allowFullscreen=true;f.className='video-frame';a.replaceWith(f);}});}});</script>"""


def board_rows(lang, units):
    rows = []
    for u in units:
        cls = "row now" if u["now"] else "row"
        rows.append(f"""<li><a class="{cls}" href="{url('/' + u['slug'] + '/', lang)}">
  <span class="r-name">{e(tx(u, 'short', lang))}</span>
  <span class="r-size">{e(size(u, lang))}</span>
  <span class="r-rent">{e(money(u, lang))}</span>
  <span class="r-status">{e(tx(u, 'status', lang))}</span>
</a></li>""")
    return "\n".join(rows)


def badge(u, lang):
    cls = "badge sale" if u.get("sale") else "badge now" if u["now"] else "badge later"
    return f'<span class="{cls}">{e(tx(u, "status", lang))}</span>'


def build_home(lang):
    t = T[lang]
    cards = {"rent": [], "sale": []}
    for u in UNITS:
        ph = photos(u)
        href = url("/" + u["slug"] + "/", lang)
        name = tx(u, "name", lang)
        img = (f'<img src="/images/{u["slug"]}/{ph[0]}" alt="{e(name)}" width="{img_size(u, ph[0])[0]}" height="{img_size(u, ph[0])[1]}" loading="lazy">' if ph
               else f'<div class="ph" aria-hidden="true"><span>{e(tx(u, "kind", lang))}</span></div>')
        count = f'<span class="count">{t["photos_n"].format(n=len(ph))}</span>' if len(ph) > 1 else ""
        cards["sale" if u.get("sale") else "rent"].append(f"""<article class="unit">
  <a class="unit-img" href="{href}" tabindex="-1">{img}{badge(u, lang)}{count}</a>
  <div class="unit-text">
    <p class="unit-kind">{e(tx(u, 'kind', lang))} · {e(size(u, lang))}</p>
    <h3><a href="{href}">{e(name)}</a></h3>
    <p class="unit-price"><strong>{e(money(u, lang))}</strong> {per_month(u, lang)}</p>
    <p class="unit-sum">{e(tx(u, 'summary', lang))}</p>
    <p class="unit-links"><a class="btn btn-ghost small" href="{href}">{t['card_more']}</a> <a class="btn btn-wa small" href="{wa_link(lang, u)}">{WA_ICON}{t['card_ask']}</a></p>
  </div>
</article>""")
    tagline = "".join(f"<span><b>{a}</b>{e(rest)}</span>" for a, rest in t["tagline"])
    trust = "".join(f'<li>{CHECK}<div><strong>{e(a)}</strong><span>{e(b)}</span></div></li>' for a, b in t["trust"])
    steps = "\n".join(f'    <li><span class="step-n" aria-hidden="true">{i + 1}</span><strong>{e(a)}</strong><span>{e(b)}</span></li>' for i, (a, b) in enumerate(t["steps"]))
    faqs = "\n".join(f"<details><summary>{e(q)}</summary><p>{rich(ans)}</p></details>" for q, ans in t["faqs"])
    body = f"""<section class="hero">
  <div class="hero-text">
    <h1>{e(t['h1'])}</h1>
    <p class="tagline" aria-label="{e(t['tagline_label'])}">{tagline}</p>
    <p class="lede">{e(t['lede'])}</p>
    <p class="cta-row"><a class="btn btn-wa big" href="{wa_link(lang)}">{WA_ICON}{t['wa_us']}</a> <a class="btn btn-ghost big" href="tel:+65{WA[2:]}">{PHONE_ICON}{PHONE_DISPLAY}</a></p>
  </div>
  <div class="board" role="region" aria-label="{t['board']}">
    <p class="board-title">{t['board']}</p>
    <ul>
{board_rows(lang, RENTALS)}
    </ul>
    <p class="board-title board-sale">{t['sale_board']}</p>
    <ul>
{board_rows(lang, SALES)}
    </ul>
  </div>
</section>
<section class="trust" aria-label="{e(t['trust_label'])}"><ul>{trust}</ul></section>
<section class="units" aria-label="{t['details']}">
{''.join(cards['rent'])}
</section>
<section class="units units-sale" aria-label="{t['sale_board']}">
<h2>{t['sale_head']}</h2>
{''.join(cards['sale'])}
</section>
{blog_strip(lang, POSTS[:3], t['blog_home'], more=True)}
<section class="how">
  <h2>{t['how']}</h2>
  <ol class="steps">
{steps}
  </ol>
</section>
<section class="faq">
  <h2>{t['faq']}</h2>
  <div class="faq-list">
{faqs}
  </div>
</section>"""
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": plain(ans)}} for q, ans in t["faqs"]]}
    list_ld = {"@context": "https://schema.org", "@type": "ItemList", "name": t["list_name"], "itemListElement": [{"@type": "ListItem", "position": i + 1, "item": unit_ld(u, lang)} for i, u in enumerate(RENTALS)]}
    return page(lang, t["home_title"], t["home_desc"] + t["sale_home_desc"], "/", body, ld=[list_ld] + [unit_ld(u, lang) for u in SALES] + [faq_ld])


def lightbox(lang):
    """Full-screen photo viewer. Without JavaScript the photo links simply open the image."""
    b = T[lang]["lb"]
    return f"""<dialog class="lb" aria-label="{b['label']}">
  <img alt="">
  <p class="lb-n" aria-live="polite"></p>
  <button type="button" class="lb-x" aria-label="{b['close']}">&times;</button>
  <button type="button" class="lb-p" aria-label="{b['prev']}">&lsaquo;</button>
  <button type="button" class="lb-f" aria-label="{b['next']}">&rsaquo;</button>
</dialog>
""" + LIGHTBOX_JS


LIGHTBOX_JS = """<script>(function(){
var d=document.querySelector('.lb'),a=[].slice.call(document.querySelectorAll('.gallery a')),im=d.querySelector('img'),n=d.querySelector('.lb-n'),i=0,x=null;
if(!d.showModal)return;
function show(k){i=(k+a.length)%a.length;im.removeAttribute('src');im.src=a[i].href;im.alt=a[i].querySelector('img').alt;n.textContent=(i+1)+' / '+a.length;}
a.forEach(function(l,k){l.addEventListener('click',function(ev){if(ev.ctrlKey||ev.metaKey||ev.shiftKey)return;ev.preventDefault();show(k);d.showModal();});});
d.querySelector('.lb-x').onclick=function(){d.close();};
d.querySelector('.lb-p').onclick=function(){show(i-1);};
d.querySelector('.lb-f').onclick=function(){show(i+1);};
d.addEventListener('click',function(ev){if(ev.target===d)d.close();});
d.addEventListener('keydown',function(ev){if(ev.key==='ArrowLeft')show(i-1);if(ev.key==='ArrowRight')show(i+1);});
d.addEventListener('touchstart',function(ev){x=ev.touches.length===1?ev.touches[0].clientX:null;},{passive:true});
d.addEventListener('touchend',function(ev){if(x===null)return;var m=ev.changedTouches[0].clientX-x;x=null;if(Math.abs(m)>50)show(m<0?i+1:i-1);});
})();</script>"""


def unit_faq(u, lang):
    """Questions about one unit, and the same text as FAQPage data. Empty for units without "faqs"."""
    if not u.get("faqs"):
        return "", []
    qa = [(q, fill(rich(a), lang)) for q, a in tx(u, "faqs", lang)]
    items = "\n".join(f"<details><summary>{e(q)}</summary><p>{a}</p></details>" for q, a in qa)
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": html.unescape(re.sub(r"<[^>]+>", "", a))}} for q, a in qa]}
    return f'<section class="faq"><h2>{T[lang]["faq"]}</h2><div class="faq-list">\n{items}\n</div></section>', [ld]


def plan_section(u, lang):
    """The unit's floor plan. Plans live outside the unit's photo folder so they stay out of the photo gallery."""
    if not u.get("plan"):
        return ""
    p = tx(u, "plan", lang)
    src = f"/images/floor-plans/{p['file']}"
    w, h = image_size(src)
    return f"""<section class="plan">
        <h2>{e(p['title'])}</h2>
        <p>{e(p['note'])}</p>
        <a href="{src}" target="_blank" rel="noopener"><img src="{src}" alt="{e(p['alt'])}" loading="lazy" width="{w}" height="{h}"><span>{e(p['open'])}</span></a>
      </section>"""


def build_unit(u, lang):
    t = T[lang]
    name = tx(u, "name", lang)
    ph = photos(u)
    alts = PHOTO_ALT[lang].get(u["slug"], {})
    if ph:
        gallery = '<div class="gallery">' + "".join(
            f'<a href="/images/{u["slug"]}/{p}"><img class="{orient(u, p)}" src="/images/{u["slug"]}/{p}" width="{img_size(u, p)[0]}" height="{img_size(u, p)[1]}" alt="{e(alts.get(p.rsplit(".", 1)[0], t["photo_n"].format(name=name, n=i + 1)))}" loading="{"eager" if i == 0 else "lazy"}"></a>'
            for i, p in enumerate(ph)) + "</div>"
        if len(ph) > 1:
            gallery += f'<p class="swipe-hint" aria-hidden="true">{t["swipe"].format(n=len(ph))}</p>'
    else:
        gallery = f'<div class="gallery"><div class="ph big" aria-hidden="true"><span>{e(tx(u, "kind", lang))}</span><small>{t["soon"]}</small></div></div>'
    facts = "".join(f"<tr><th scope=\"row\">{e(k)}</th><td>{rich(v)}</td></tr>" for k, v in list(tx(u, "facts", lang)) + ([] if u.get("sale") else LEASE_TERMS[lang]))
    paras = "".join(f"<p>{rich(p)}</p>" for p in tx(u, "body", lang))
    area = ""
    if u.get("area") == "TP":
        a = AREA_TP[lang]
        figs = "".join(f'<figure><img src="/images/{AREA_TP["folder"]}/{f}.jpg" alt="{e(c)}" loading="lazy" width="1200" height="1471"><figcaption>{e(c)}</figcaption></figure>' for f, c in a["photos"])
        area = f'<section class="area"><h2>{e(a["title"])}</h2><p>{e(a["intro"])}</p><div class="area-grid">{figs}</div></section>'
        pz = PLAZA_TP[lang]
        pfigs = "".join(f'<figure><img src="/images/{PLAZA_TP["folder"]}/{f}.jpg" alt="{e(c)}" loading="lazy" width="{w}" height="{h}"><figcaption>{e(c)}</figcaption></figure>'
                        for f, c in pz["photos"] if not (u.get("sale") and f in PLAZA_SHOWROOM) for w, h in [plaza_size(f)])
        area = f'<section class="area plaza"><h2>{e(pz["title"])}</h2><p>{e(pz["intro"])}</p><div class="area-grid">{pfigs}</div></section>' + area
    others = []
    for o in UNITS:
        if o is u:
            continue
        oph = photos(o)
        oimg = f'<img src="/images/{o["slug"]}/{oph[0]}" alt="" width="{img_size(o, oph[0])[0]}" height="{img_size(o, oph[0])[1]}" loading="lazy">' if oph else '<div class="ph" aria-hidden="true"></div>'
        others.append(f'<li><a href="{url("/" + o["slug"] + "/", lang)}">{oimg}<span class="o-text"><span class="o-name">{e(tx(o, "name", lang))}</span><span class="o-meta">{e(size(o, lang))} · {e(money(o, lang))} {per_month(o, lang)}</span></span></a></li>')
    points = "".join(f"<li>{CHECK}{e(x)}</li>" for x in t["sale_points" if u.get("sale") else "enq_points"])
    faq, faq_ld = unit_faq(u, lang)
    body = f"""<nav class="crumb"><a href="{url('/', lang)}">{t['all_units']}</a></nav>
<article class="detail">
  <header class="detail-head">
    <p class="unit-kind">{e(tx(u, 'kind', lang))} · {e(size(u, lang))}</p>
    <h1>{e(tx(u, 'h1', lang))}</h1>
    <p class="detail-sub">{e(tx(u, 'location', lang))} · <a href="{e(map_link(u))}" target="_blank" rel="noopener">{t['map']}</a></p>
  </header>
  <div class="detail-body">
    <div class="detail-photos">{gallery}</div>
    <aside class="enquire" aria-label="{e(t['enq_title'])}">
      {badge(u, lang)}
      <p class="price">{e(money(u, lang))} <span>{per_month(u, lang)}</span></p>
      <p class="enq-size">{e(size(u, lang))} · {e(tx(u, 'kind', lang))}</p>
      <a class="btn btn-wa big" href="{wa_link(lang, u)}">{WA_ICON}{t['ask_wa']}</a>
      <div class="enq-alt"><a class="btn btn-ghost" href="tel:+65{WA[2:]}">{PHONE_ICON}{t['enq_call']}</a> <a class="btn btn-ghost" href="{mail_link(lang, u)}">{t['enq_mail']}</a></div>
      <ul class="enq-points">{points}</ul>
    </aside>
    <div class="detail-main">
      <div class="detail-copy">{paras}</div>
      <table class="facts"><tbody>{facts}</tbody></table>{plan_section(u, lang)}
    </div>
  </div>
</article>
{lightbox(lang) if ph else ""}
{video_section(u, lang)}
{faq}
{area}
{blog_strip(lang, [p for p in POSTS if u["slug"] in p["units"]][:3], t["blog_related"])}
<section class="others"><h2>{t['others']}</h2><ul>{''.join(others)}</ul></section>"""
    og = f"/images/{u['slug']}/{ph[0]}" if ph else None
    ld = [unit_ld(u, lang), breadcrumb_ld(u, lang)] + [video_ld(v) for v in videos(u, lang)] + faq_ld
    return page(lang, f"{tx(u, 'seo_title', lang)} | DAC Spaces",
                t["sale_desc" if u.get("sale") else "unit_desc"].format(summary=tx(u, "summary", lang), money=rent_text(u, lang)),
                f"/{u['slug']}/", body, og, ld=ld, unit=u)


# ---- Blog ----
# Each article is a folder tools/blog/<slug>/ with meta.json (dates, photo, units, and per language: title, description,
# short answer, questions, sources) and en.html / zh.html for the body. Bodies may use:
#   {{rent:<unit-slug>}}   the unit's rent from UNITS, so an article never shows an old rent
#   {{unit:<unit-slug>}}   a link to the unit's page, with its name
#   {{sale}}               the note about the shop for sale
#   {{costs}}              the upfront cost table, worked out from UNITS
BLOG = Path(__file__).resolve().parent / "blog"
GST_RATE = 0.09
LEASE_DUTY = 0.004  # IRAS lease duty for leases of 4 years or less


def load_posts():
    posts = []
    for f in BLOG.glob("*/meta.json"):
        p = json.loads(f.read_text(encoding="utf-8"))
        p["slug"] = f.parent.name
        p.setdefault("updated", p["date"])
        p["body"] = {l: (f.parent / f"{l}.html").read_text(encoding="utf-8") for l in LANGS}
        posts.append(p)
    return sorted(posts, key=lambda p: (p["date"], p.get("order", 0)), reverse=True)


POSTS = load_posts()


def post_path(p):
    return f"/blog/{p['slug']}/"


def nice_date(iso, lang):
    d = datetime.date.fromisoformat(iso)
    return f"{d.year} 年 {d.month} 月 {d.day} 日" if lang == "zh" else f"{d.day} {d:%B %Y}"


def image_size(src):
    from PIL import Image
    with Image.open(OUT / src.lstrip("/")) as im:
        return im.size


def upfront(rent, years):
    """Deposit, first month's rent with GST, and lease duty (rounded down to the dollar, as IRAS does)."""
    deposit = rent * years
    first = round(rent * (1 + GST_RATE), 2)
    duty = int(round(rent * 12 * years * LEASE_DUTY, 2))
    return deposit, first, duty, deposit + first + duty


def costs_table(lang):
    head = {"en": ["Unit and lease", "Deposit", "First month, with 9% GST", "Stamp duty", "Total"],
            "zh": ["单位和租期", "押金", "首月租金（含 9% GST）", "印花税", "合计"]}[lang]
    rows = []
    for u in UNITS:
        if u["rent"] is None or not u["gst"]:
            continue
        for y in (1, 2):
            term = f"{y} 年" if lang == "zh" else f"{y} year{'s' if y > 1 else ''}"
            cells = "".join(f"<td>S${round(v):,}</td>" for v in upfront(u["rent"], y))
            rows.append(f'<tr><th scope="row">{e(tx(u, "short", lang))}{"，" if lang == "zh" else ", "}{term}</th>{cells}</tr>')
    return ('<div class="table-wrap" tabindex="0"><table class="wide"><thead><tr>' + "".join(f'<th scope="col">{h}</th>' for h in head)
            + "</tr></thead><tbody>" + "".join(rows) + "</tbody></table></div>")


# Approved wording (27 Dec 2026). Don't change it without asking PS.
SALE_NOTE = {
    "en": ("For sale by the owner", "A ground-floor shop at Tanjong Pagar Plaza, 603 sqft, facing the central atrium. Price on request, no GST. Sold with the existing tenant, details on request.",
           "Ask about this shop on WhatsApp", "Hi, I read your guide on dac.com.sg and would like to ask about the Tanjong Pagar Plaza shop for sale (603 sqft)."),
    "zh": ("业主直售", "Tanjong Pagar Plaza 底层店铺，603 平方尺，面向中央中庭。价格请询问，免 GST。连现有租约出售，详情请询问。",
           "在 WhatsApp 询问这间店铺", "你好，我在 dac.com.sg 看到你们的指南，想询问 Tanjong Pagar Plaza 出售的店铺（603 平方尺）。"),
}


def sale_note(lang):
    head, text, label, msg = SALE_NOTE[lang]
    return (f'<aside class="post-sale"><h2>{e(head)}</h2><p>{e(text)}</p><p><a class="btn btn-wa" href="https://wa.me/{WA}?text={urllib.parse.quote(msg)}">'
            f'{WA_ICON}{e(label)}</a></p></aside>')


def fill(text, lang):
    """Fill the {{...}} placeholders; an unknown one stops the build."""
    units = {u["slug"]: u for u in UNITS}

    def sub(m):
        kind, _, arg = m.group(1).partition(":")
        if kind == "sale":
            return sale_note(lang)
        if kind == "costs":
            return costs_table(lang)
        if kind == "rent":
            return rent_text(units[arg], lang)
        if kind == "unit":
            return f'<a href="{url("/" + arg + "/", lang)}">{e(tx(units[arg], "name", lang))}</a>'
        raise ValueError(f"unknown placeholder {m.group(0)}")
    return re.sub(r"\{\{([^}]+)\}\}", sub, text)


def post_card(p, lang):
    m = p[lang]
    w, h = image_size(p["image"])
    return (f'<li><a href="{url(post_path(p), lang)}"><img src="{p["image"]}" alt="" width="{w}" height="{h}" loading="lazy">'
            f'<span class="o-text"><span class="o-name">{e(m["title"])}</span><span class="o-meta">{e(m["desc"])}</span></span></a></li>')


def blog_strip(lang, posts, title, more=False):
    if not posts:
        return ""
    link = f'<p class="posts-all"><a href="{url("/blog/", lang)}">{T[lang]["blog_all"]}</a></p>' if more else ""
    return f'<section class="others posts"><h2>{e(title)}</h2><ul>{"".join(post_card(p, lang) for p in posts)}</ul>{link}</section>'


def build_blog_index(lang):
    t = T[lang]
    body = f"""<section class="others posts blog-index">
  <h1>{e(t['blog_h1'])}</h1>
  <p class="lede">{e(t['blog_intro'])}</p>
  <ul>{''.join(post_card(p, lang) for p in POSTS)}</ul>
</section>"""
    ld = {"@context": "https://schema.org", "@type": "Blog", "name": f"{BRAND} {t['blog']}", "description": t["blog_desc"],
          "url": SITE + url("/blog/", lang), "inLanguage": HREFLANG[lang],
          "blogPost": [{"@type": "BlogPosting", "headline": p[lang]["title"], "url": SITE + url(post_path(p), lang), "datePublished": p["date"]} for p in POSTS]}
    return page(lang, t["blog_title"], t["blog_desc"], "/blog/", body, ld=ld)


def build_post(p, lang):
    t, m = T[lang], p[lang]
    path = post_path(p)
    w, h = image_size(p["image"])
    faq = "".join(f"<h3>{e(q)}</h3><p>{fill(e(a), lang)}</p>" for q, a in m["faq"])
    sources = "".join(f'<li><a href="{e(link)}" target="_blank" rel="noopener">{e(name)}</a></li>' for name, link in m["sources"])
    dates = t["blog_date"].format(date=f'<time datetime="{p["date"]}">{nice_date(p["date"], lang)}</time>')
    if p["updated"] != p["date"]:
        dates += " · " + t["blog_updated"].format(date=f'<time datetime="{p["updated"]}">{nice_date(p["updated"], lang)}</time>')
    units = []
    for u in UNITS:
        if u["slug"] in p["units"]:
            ph = photos(u)
            iw, ih = img_size(u, ph[0])
            units.append(f'<li><a href="{url("/" + u["slug"] + "/", lang)}"><img src="/images/{u["slug"]}/{ph[0]}" alt="" width="{iw}" height="{ih}" loading="lazy"><span class="o-text"><span class="o-name">{e(tx(u, "name", lang))}</span><span class="o-meta">{e(size(u, lang))} · {e(money(u, lang))} {per_month(u, lang)}</span></span></a></li>')
    others = [o for o in POSTS if o is not p][:3]
    body = f"""<nav class="crumb"><a href="{url('/blog/', lang)}">{t['blog']}</a></nav>
<article class="prose post">
  <h1>{e(m['title'])}</h1>
  <p class="post-meta">{t['blog_by']} · {dates}</p>
  <img class="post-img" src="{p['image']}" alt="{e(m['image_alt'])}" width="{w}" height="{h}">
  <div class="post-short"><h2>{t['blog_short']}</h2><p>{fill(e(m['short']), lang)}</p></div>
{fill(p['body'][lang], lang)}
  <h2>{t['blog_faq']}</h2>
  {faq}
  <h2>{t['blog_sources']}</h2>
  <ul class="post-sources">{sources}</ul>
  <p class="post-note">{t['blog_note'].format(date=nice_date(p['updated'], lang))}</p>
  <p class="cta-row"><a class="btn btn-wa big" href="{wa_link(lang)}">{WA_ICON}{t['wa_us']}</a></p>
</article>
<section class="others"><h2>{t['blog_units']}</h2><ul>{''.join(units)}</ul></section>
{blog_strip(lang, others, t['blog_more'])}"""
    org = {"@type": "Organization", "name": BRAND, "url": SITE + "/", "logo": {"@type": "ImageObject", "url": SITE + LOGO}}
    canon = SITE + url(path, lang)
    ld = [
        {"@context": "https://schema.org", "@type": "BlogPosting", "headline": m["title"], "description": m["desc"], "image": SITE + p["image"],
         "datePublished": p["date"], "dateModified": p["updated"], "author": org, "publisher": org, "mainEntityOfPage": canon,
         "inLanguage": HREFLANG[lang], "citation": [link for _, link in m["sources"]]},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": t["all_units"], "item": SITE + url("/", lang)},
            {"@type": "ListItem", "position": 2, "name": t["blog"], "item": SITE + url("/blog/", lang)},
            {"@type": "ListItem", "position": 3, "name": m["title"], "item": canon}]},
    ]
    return page(lang, f"{m['seo_title']} | {BRAND}", m["desc"], path, body, p["image"], ld=ld, og_type="article")


def build_privacy(lang):
    t = T[lang]
    body_paras = list(t["privacy_body"])
    if CF_BEACON_TOKEN:
        body_paras.insert(1, t["privacy_stats"])
    paras = "\n".join(f"<p>{e(p)}</p>" for p in body_paras)
    body = f"""<article class="prose">
<h1>{t['privacy']}</h1>
{paras}
</article>"""
    return page(lang, t["privacy_title"], t["privacy_desc"], "/privacy/", body)


def build_404(lang):
    t = T[lang]
    body = f"""<article class="prose"><h1>{t['nf_h1']}</h1><p>{t['nf_body']}</p></article>"""
    return page(lang, t["nf_title"], t["nf_desc"], "/404", body, alternates=False, index=False)


def write(rel, text):
    p = OUT / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for lang in LANGS:
        d = PREFIX[lang].lstrip("/")
        d = d + "/" if d else ""
        write(f"{d}index.html", build_home(lang))
        for u in UNITS:
            write(f"{d}{u['slug']}/index.html", build_unit(u, lang))
            (OUT / "images" / u["slug"]).mkdir(parents=True, exist_ok=True)
        write(f"{d}blog/index.html", build_blog_index(lang))
        for p in POSTS:
            write(f"{d}blog/{p['slug']}/index.html", build_post(p, lang))
        write(f"{d}privacy/index.html", build_privacy(lang))
        write(f"{d}404.html", build_404(lang))  # Cloudflare serves the nearest 404.html, so /zh/ gets the Chinese one
    # lastmod changes only when a page's HTML actually changes, so Google can trust it.
    # tools/lastmod.json keeps each page's content hash and the date it last changed.
    today = datetime.date.today().isoformat()
    state_file = Path(__file__).resolve().parent / "lastmod.json"
    state = json.loads(state_file.read_text()) if state_file.exists() else {}
    paths = ["/"] + [f"/{u['slug']}/" for u in UNITS] + ["/blog/"] + [post_path(p) for p in POSTS] + ["/privacy/"]
    entries = []
    for p in paths:
        alts = "".join(f'    <xhtml:link rel="alternate" hreflang="{HREFLANG[l]}" href="{SITE}{url(p, l)}"/>\n' for l in LANGS)
        alts += f'    <xhtml:link rel="alternate" hreflang="x-default" href="{SITE}{p}"/>\n'
        for lang in LANGS:
            loc = url(p, lang)
            digest = hashlib.sha256((OUT / loc.lstrip("/") / "index.html").read_bytes()).hexdigest()
            if state.get(loc, {}).get("hash") != digest:
                state[loc] = {"hash": digest, "date": today}
            entries.append(f"  <url>\n    <loc>{SITE}{loc}</loc>\n    <lastmod>{state[loc]['date']}</lastmod>\n{alts}  </url>\n")
    state_file.write_text(json.dumps(state, indent=1, sort_keys=True) + "\n")
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
          + "".join(entries) + "</urlset>\n")
    lines = [f"# {BRAND}", "", "> Spaces for lease in Singapore, and one shop for sale, offered directly by their owners. No agent fees or commission. " + f"Enquiries: WhatsApp +{WA}, or email {EMAIL}. The site is in English and Simplified Chinese (under {SITE}/zh/).", "", "## Units for lease", ""]
    for u in RENTALS:
        lines.append(f"- [{u['name']}]({SITE}/{u['slug']}/): {u['size']}, {rent_text(u, 'en') if u['rent'] else 'rent on request'}, {u['status'].lower()}. {u['summary']}")
    lines += ["", "## Shop for sale", ""] + [f"- [{u['name']}]({SITE}/{u['slug']}/): {u['size']}, price on request, no GST. {u['summary']}" for u in SALES]
    lines += ["", "## Property guides", ""] + [f"- [{p['en']['title']}]({SITE}{post_path(p)}): {p['en']['desc']}" for p in POSTS]
    lines += ["", "## Notes", "", "- Rents are monthly. Commercial and industrial rents exclude GST. Floor areas are approximate.", "- Minimum lease is 1 year. Deposit is 1 month's rent for each year of the lease.", f"- {BRAND} is not a property agency.", ""]
    lines += ["## 中文（简体）", "", f"> 新加坡出租空间，业主直租，另有一间店铺业主直售，免中介费、免佣金。咨询：WhatsApp +{WA}，或发邮件至 {EMAIL}。", ""]
    for u in RENTALS:
        lines.append(f"- [{tx(u, 'name', 'zh')}]({SITE}/zh/{u['slug']}/)：{size(u, 'zh')}，{rent_text(u, 'zh')}，{tx(u, 'status', 'zh')}。{tx(u, 'summary', 'zh')}")
    lines += [""] + [f"- [{tx(u, 'name', 'zh')}]({SITE}/zh/{u['slug']}/)：{size(u, 'zh')}，价格请询问，免 GST。{tx(u, 'summary', 'zh')}" for u in SALES]
    lines += [""] + [f"- [{p['zh']['title']}]({SITE}/zh{post_path(p)})：{p['zh']['desc']}" for p in POSTS]
    lines += ["", "- 租金按月计算。商业和工业单位租金不含 GST。面积为约数。", "- 最短租期 1 年。押金为每一年租期押一个月租金。", f"- {BRAND} 不是房地产中介。", ""]
    write("llms.txt", "\n".join(lines))
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
    # Icons (favicon.ico, favicon-48.png, apple-touch-icon.png) and images/brand/ are static files in site/.
    print("built", OUT)


if __name__ == "__main__":
    main()
