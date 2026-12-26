#!/usr/bin/env python3
"""Folio E.18 (ENGINEERING): Home heat pump, Carnot floor, and why its biggest loss depends on what you fix first."""
from __future__ import annotations

SLUG = 'e18'

PILLAR = 'engineering'

_SCITE = {
    'doi': '10.1039/c2ee22653g',
    'fetched_on': '2026-12-23',
    'citing_publications': 459,
    'supporting': 0,
    'mentioning': 188,
    'contrasting': 0,
    'retracted': False,
    'summary': (
        'Scite Smart Citation Index entry for Staffell, Brett, Brandon & Hawkes 2012, "A review of domestic heat '
        'pumps" (Energy & Environmental Science, DOI 10.1039/c2ee22653g), fetched 2026-12-23 [observed: Scite ML '
        'citation classification, accessed 2026-12-23]: 459 citing publications, with 0 supporting, 188 mentioning, '
        'and 0 contrasting classified citation statements, and no retraction notice. Citing publications and '
        'classified citation statements are distinct counts, and describe that paper rather than this folio.'
    ),
}

FOLIO = {
    'folio_id': 'E.18',
    'slug': 'e18',
    'pillar': 'engineering',
    'category_code': 'E',
    'parent_folios': ['E.04', 'P.01'],
    'lineage_mode': 'CONTINUATION · Continues E.04 Heat Exchangers & P.01 Entropy Production',
    'title': 'How Much Room Is Left? A Heat Pump and the Loss You Fix First',
    'subtitle': "To give a room ten units of heat on a cool day, a plain electric heater uses ten units of electricity, a typical heat pump about three, and physics allows about half a unit. In this page's simple model three losses fill that space, and which one looks biggest depends on the order in which you fix them.",

    'date_published': '2026-12-23',
    'date_redated': '2026-12-23',
    'current_edition': 'REV 1.0',
    'status_badge': 'HEAT PUMP FLOOR · REV 1.0',
    'primary_kernel': 'skills/engineering/e18/verify_e18_heat_pump_floor.py',
    'governing_law': (
        'W = Q (T_h − T_c) / (η T_h) · T_h = T_w + 2 K, T_c = T_o − 6 K · '
        'W_min = Q (T_r − T_o) / T_r · W − W_min = T_o S_gen'
    ),
    'governing_law_latex': r"W = \frac{Q\,(T_h - T_c)}{\eta\,T_h}, \\ W_{\mathrm{min}} = \frac{Q\,(T_r - T_o)}{T_r}, \\ W - W_{\mathrm{min}} = T_o\,S_{\mathrm{gen}}",
    'colophon': {
        'identifier': 'E.18 · Home Heat Pump Floor & Repair Order · REV 1.0',
        'kernels': 'Carnot Limit with Heat-Exchanger Gaps · Entropy Ledger T_o S_gen · All Six Repair Orders',
        'benchmarks': (
            'Model values (assumed Q = 10 units, room 20 °C, gaps 2 K and 6 K, η = 0.5) at water 45 °C and outdoors '
            '5 °C: W = 2.999 · W_min = 0.512 · average saving over six orders: water 1.097, machine 1.010, gaps 0.380 · '
            'entropy ledger: water 0.746, machine 1.532, gaps 0.209'
        ),
        'bridge': 'Continues E.04 and P.01 · An explanation of a simplified model, not a design method',
    },
    'sliders': [
        {'label': 'Radiator Water Temperature', 'min': 25, 'max': 60, 'step': 1, 'value': 45, 'unit': ' °C'},
        {'label': 'Outdoor Temperature', 'min': -15, 'max': 15, 'step': 1, 'value': 5, 'unit': ' °C'},
    ],
    'steps': [
        (
            'Stage 1 (The Floor): Take Q = 10 units of heat (kilowatt-hours, say) delivered to a room at T_r = 20 °C '
            'while outdoor air sits at T_o. The first law says the electricity W and the heat drawn from outdoors add '
            'up to Q. The second law says entropy cannot fall, so Q / T_r must be at least (Q − W) / T_o, with '
            'temperatures in kelvins. Rearranged, W ≥ W_min = Q (T_r − T_o) / T_r. At 5 °C outdoors W_min = 0.512 '
            'units, and at −7 °C it is 0.921. No heat pump drawing on that outdoor air can use less.'
        ),
        (
            'Stage 2 (Three Losses on Top): Real machines sit above the floor for three reasons in this model. '
            'Water: radiators run at T_w, hotter than the room. Gaps: heat only crosses a heat exchanger downhill, so '
            'the working fluid is assumed 2 K hotter than the water and 6 K colder than the air. Machine: compressor, '
            'motor, valve, and fan losses are lumped into one assumed factor η = 0.5, half of ideal. Together, '
            'W = Q (T_h − T_c) / (η T_h) with T_h = T_w + 2 K and T_c = T_o − 6 K. At 45 °C water and 5 °C outdoors '
            'W = 2.999 units.'
        ),
        (
            'Stage 3 (Six Orders, One Total): Remove the losses one at a time. There are six orders, and in each the '
            'three savings add to the same W − W_min = 2.487. The single savings do not stay put. Cooling the water '
            'to 20 °C saves 1.440 if done first and 0.746 if done last. Perfecting the machine saves 1.499 first and '
            '0.512 last. In three orders water ranks first; in the other three the machine does. The verifier repeats '
            'this at 1,116 whole-degree settings and finds that same three-to-three split at 733 of them. That is the multiplication at work: whichever of the two you fix first usually looks bigger.'
        ),
        (
            'Stage 4 (An Independent Ledger and What Would Show It Is Wrong): Entropy gives a second route. Multiply '
            'T_o by the entropy made in each part and the pieces are water 0.746, machine 1.532, and gaps 0.209, '
            'which also add to 2.487. What we claim: in a steady machine with these three losses, the size '
            'of each saving depends on repair order, and at many settings so does which loss ranks first. It fails if '
            '(1) the orders or the ledger do not close, (2) measured losses turn out to add, not multiply, so that the machine\'s waste does not grow with the lift, or (3) defrosting, pumps, or on-off cycling take a '
            'large share, since none is modeled.'
        ),
    ],
    'readouts': [
        {'label': 'Electricity for 10 Units of Heat', 'label_es': 'Electricidad por 10 Unidades de Calor', 'value': 'W = 3.00 · Floor 0.51 (5.9× the floor, model)'},
        {'label': 'Heat per Unit of Electricity', 'label_es': 'Calor por Unidad de Electricidad', 'value': 'COP = 3.33 · Perfect machine, no gaps, at this water 7.95 (model)'},
        {'label': 'Savings If Fixed First', 'label_es': 'Ahorro si se Arregla Primero', 'value': 'Water 1.44 · Machine 1.50 · Gaps 0.48 (sum 3.42, above the floor 2.49)'},
        {'label': 'Which Loss Ranks First?', 'label_es': '¿Qué Pérdida Queda Primero?', 'value': 'DEPENDS ON ORDER · WATER 3, MACHINE 3, GAPS 0 OF 6'},
    ],
    'spec_plate': {
        'division': 'HEATING SYSTEMS / ILLUSTRATIVE MODEL (FILING LABEL · NOT A DESIGN METHOD)',
        'title': 'Steady Air-to-Water Heat Pump with Fixed Heat-Exchanger Gaps and a Constant Share of Ideal',
        'body': (
            'An explanation of a simplified model, not a sizing or design method: ten units of heat, one room at '
            '20 °C, steady outdoor air, assumed heat-exchanger gaps of 2 K and 6 K, and a machine assumed to reach '
            'half of the ideal. Water temperature here means the temperature leaving the machine. Defrosting, '
            'circulation pumps, humidity, minimum compressor speed, on-off cycling, sound limits, and hot tap water, '
            'which is stored hotter for safety, all fall outside this two-slider model. An installer should size '
            'real equipment from the building and the maker\'s data.'
        ),
        'meta': (
            'Sources: Staffell et al. 2012 (DOI 10.1039/c2ee22653g) · Lämmle et al. 2023 (DOI 10.1002/ente.202300379) · '
            'Jurkschat et al. 2023 (DOI 10.3390/en16217352) · Voloshchuk et al. 2021 (DOI 10.3390/app112311535) · '
            'Güngör Çelik 2024 (DOI 10.17798/bitlisfen.1308933) · Assumed model values, not measurements of one machine'
        ),
    },
    'sidenote_1': {
        'kicker': 'SIDENOTE E.18-A · KNOCK OUT THE HOT WATER',
        'body': (
            'Suppose radiators were endless, so water at 20 °C could heat a 20 °C room. The water loss vanishes, yet '
            'the model still asks for 1.559 units at 5 °C outdoors, three times the floor of 0.512. The gaps and the '
            'machine remain. Radiator size also has falling returns. Holding the heat steady and starting at 45 °C, '
            'the usual radiator rule (output grows as the 1.3 power of the temperature difference) gives 34.7 °C '
            'water for twice the surface, 28.6 °C for four times, and 25.0 °C for eight times. The electricity '
            'falls from 2.999 to 2.432, 2.081, and 1.869 units.'
        ),
    },
    'sidenote_2': {
        'kicker': 'SIDENOTE E.18-B · KNOCK OUT THE MACHINE LOSS',
        'body': (
            'Now suppose the machine were perfect inside (η = 1) while water stays at 45 °C and the gaps stay open. '
            'Electricity halves to 1.499 units, still nearly three times the floor. The water upgrade is then worth '
            'half as much too: ideal 20 °C water would save 0.720 units instead of 1.440, because a perfect machine '
            'wastes nothing extra on each degree of lift. That is the whole reason the ranking moves. The machine '
            'loss multiplies the lift, so no fixed slice belongs to one part alone.'
        ),
    },
    'skill': {
        'filename': 'heat-pump-floor-repair-order-SKILL.md',
        'name': 'heat-pump-floor-repair-order',
        'description': (
            'AI-agnostic engineering skill for comparing a home heat pump with its Carnot floor, splitting the waste '
            'three ways, and checking whether a claim about the biggest loss survives a change in repair order. An '
            'explanation of a simplified model, not a design method.'
        ),
        'rules': [
            (
                'This is an explanation of a simplified steady model with assumed gaps (2 K, 6 K) and an assumed '
                'half-of-ideal machine; do not size, buy, or adjust real equipment from its numbers.'
            ),
            (
                'Always state the floor with its conditions: Q (T_r - T_o) / T_r in kelvins, for this room and this '
                'outdoor air. A warmer source or a cooler delivery temperature changes the floor.'
            ),
            (
                'Before calling any loss the biggest, compute the saving from removing it first, last, and on '
                'average over all orders, and say which of these the claim uses.'
            ),
            (
                'Check that every repair order adds up to W - W_min, and that T_o times the entropy made in each '
                'part adds up to the same number by a separate calculation.'
            ),
            (
                'Do not turn a saving at one steady condition into a yearly bill: weather, defrosting, pumps, '
                'cycling, and hot tap water are not modeled.'
            ),
        ],
    },
    'revisions': [
        {
            'edition': 'REV 1.0',
            'date': '2026-12-23',
            'summary': (
                'REV 1.0 (Published 2026-12-23): Volume VII engineering folio continuing E.04 and P.01 with the least '
                'electricity a home heat pump could use, three losses above it, all six repair orders, and an '
                'independent entropy ledger.'
            ),
            'opus': (
                'Independent verification: all fourteen cited DOIs resolved on Crossref and Scite on 2026-12-23 with '
                'zero retraction notices. The text says how far the heat pump papers were read. The physics papers in '
                'Act IV are cited for their published abstracts and our own arithmetic. Every model number is recomputed offline by '
                'skills/engineering/e18/verify_e18_heat_pump_floor.py (with --planted-defect).'
            ),
        },
    ],
    'volume': 7,
    'volume_code': 'VOL. 07',
    'reading_time': '19 MIN READ',
    'word_count': '4,300 WORDS',
    'scite': dict(_SCITE),
}

LONGFORM_DATA = {
    'reading_time': '19 MIN READ',
    'word_count': '4,300 WORDS',
    'parent_folios': ['E.04', 'P.01'],
    'lineage_mode': 'CONTINUATION · Continues E.04 Heat Exchangers & P.01 Entropy Production',
    'scite': dict(_SCITE),
    'act1_title': 'Act I — A Dial, a Radiator, and a Floor Nobody Can Dig Under',
    'act1_dropcap': (
        'An installer kneels beside a radiator on a cold morning, one hand on the dial that sets how hot its water '
        'runs. Ten degrees cooler, and the same warm room costs the household noticeably less electricity. The dial '
        'works because a heat pump does not make most of its heat. It lifts heat out of the outdoor air, and a '
        'smaller lift takes less work. Sadi Carnot found the rule behind that lift in 1824 while thinking about steam '
        'engines. Three decades later William Thomson, who became Lord Kelvin, was writing about warming buildings '
        'with currents of air. The rule sets a floor that no clever design can dig under. By the simple sums on this '
        'page, a typical home machine uses about six times that floor. Where does the rest go? Each loss can be '
        'named, yet the biggest one changes with the order in which you fix them.'
    ),
    'why_it_matters': 'People spend money on the biggest loss. In this model the same heat pump has two, depending on which you fix first.',
    'toy_after_bridge': True,
    'act1_plain_bridge': (
        'In plain words, a heat pump is a fridge turned around. It gathers warmth from cold outdoor air and '
        'passes it, hotter, to the water in your radiators. Suppose a room needs ten units of heat while it is '
        'five degrees outside. A plain electric heater uses ten units of electricity. A typical heat pump uses '
        'about three. The least that physics allows is about half a unit. Three things fill the space in between. '
        'The radiator water runs hotter than the room. Heat needs an extra push to cross each heat exchanger. And '
        'the machine wastes some electricity inside itself, through friction and other losses. Cooler water '
        'shrinks the first loss, and larger radiators make cooler water possible. So one useful fix can be a dial '
        'or a bigger radiator. It works only if the radiators still keep the room warm, and it does not apply to '
        'stored hot tap water.'
    ),
    'act1_body': (
        'What do real homes show? Manuel Lämmle and colleagues (2023, DOI 10.1002/ente.202300379) measured heat pumps in existing homes, and we read much of '
        'that paper. Among the 58 systems they re-examined, the median air-source machine delivered 3.3 units of '
        'room heat per unit of electricity over a year. Homes with radiators had a median of 3.2 and homes with '
        'floor heating 4.2, which the authors put down mainly to water temperature: 38.9 °C on average for radiators and 33.2 °C for floors. For a wider view, Iain Staffell, Dan Brett, Nigel Brandon, and Adam Hawkes (2012, DOI 10.1039/c2ee22653g) reviewed domestic heat pumps; we read the abstract only.'
        '\n\n'
        'Simon Jurkschat and colleagues (2023, DOI 10.3390/en16217352) studied measurements from 100 apartment '
        'buildings and concluded that supply temperatures could often come down without cooling the rooms. The '
        'hardest-working radiator set the limit. Their savings are estimates from recorded data, not a before-and-'
        'after trial.'
        '\n\n'
        'The question of order is not ours either. Engineers call one careful version of it advanced exergy '
        'analysis. Volodymyr Voloshchuk and colleagues (2021, DOI 10.3390/app112311535) explain how it separates the '
        'waste a part causes by itself from the waste it causes through its neighbors. Ayşegül Güngör Çelik (2024, '
        'DOI 10.17798/bitlisfen.1308933, abstract only) applied it to an air-source heat pump. This page does '
        'something simpler: it tries every order and shows you the spread.'
    ),
    'act1_stakes': (
        'Why care about a ranking? Because people spend money on it. If a chart says the compressor wastes the most, '
        'a buyer waits for a better compressor. If a chart says the hot water wastes the most, the same buyer calls '
        'a plumber. In this model, at 45 °C water and 5 °C outdoors, both charts can be drawn from the same machine. '
        'Fix the machine first and it saves 1.50 units against 0.75 for the water at the end. Fix the water first '
        'and it saves 1.44 units against 0.51 for the machine at the end. Averaged over all six orders the two '
        'nearly tie, at 1.10 for water and 1.01 for the machine. So the useful question is not which loss is '
        'biggest. It is which fix you can make next, and what it saves from where you stand today.'
    ),
    'pullquote': '"In this model there is often no single biggest loss. What counts is the next fix, and what it saves from where you stand today."',

    'chronology': [
        (
            '1824',
            'Sadi Carnot publishes Reflections on the Motive Power of Fire, tying the most work heat can do to two '
            'temperatures.'
        ),
        (
            '1854',
            'William Thomson\'s paper on heating or cooling buildings with currents of air is printed in the '
            'Philosophical Magazine (DOI 10.1080/14786445408647437). We have not read its full text.'
        ),
        (
            '2012',
            'Staffell, Brett, Brandon, and Hawkes publish a review of domestic heat pumps (DOI 10.1039/c2ee22653g).'
        ),
        (
            '2021–2024',
            'Voloshchuk et al. (DOI 10.3390/app112311535) compare ways to split avoidable waste in a cooling machine, '
            'and Güngör Çelik (DOI 10.17798/bitlisfen.1308933) applies the approach to an air-source heat pump.'
        ),
        (
            '2023',
            'Lämmle et al. (DOI 10.1002/ente.202300379) link measured performance to water temperature, and Jurkschat '
            'et al. (DOI 10.3390/en16217352) estimate how far that temperature could fall in 100 apartment buildings.'
        ),
    ],
    'act2_title': 'Act II — How It Works: A Hand Pump, Three Extra Lifts, and an Awkward Sum',
    'act2_analogy': (
        'Work the handle of an old hand pump over a village well. Every bucket must rise from the water below to the '
        'spout above, so a deeper well means more effort. Now raise the spout a meter higher than the bucket needs, '
        'let the water in the shaft sink a little further, and leave the handle stiff with rust. Each fault costs you '
        'effort. The rust is worse on a deep well than on a shallow one, because you fight it on every stroke. Lower '
        'the spout and the rust costs less as well. Where this picture stops: a bucket weighs the same at any depth, '
        'so its lift depends only on height, while the work to move heat also depends on how warm the delivery side '
        'is above absolute zero.'
    ),
    'act2_plain_primer': (
        'Two sliders run the technical panel below. Radiator Water Temperature sets how hot the water leaves the '
        'machine, from a lukewarm 25 °C to a hot 60 °C. Outdoor Temperature sets the air the machine draws on, from '
        'a hard frost at −15 °C to a mild 15 °C. The room stays at 20 °C and always receives ten units of heat. Read '
        'the first line for the electricity used and the floor beneath it. The third line shows what each fix would '
        'save if you did it first. Add those three numbers and you get more than all the electricity above the floor, '
        'which cannot be right. That awkward sum is the clue this page follows.'
    ),
    'distill_diagram': {
        'analogy_title': 'Spout Height, Water Level, and Rust',
        'analogy_sub': 'Every extra degree of lift costs work, and a wasteful machine charges extra for each one',
        'force_a_title': 'Radiator Water Temperature',
        'force_a_sub': 'Hotter water raises the delivery side; bigger radiators let it come down',
        'force_b_title': 'Outdoor Temperature',
        'force_b_sub': 'Colder air lowers the source side and lifts the floor itself',
        'threshold_title': 'Does the Ranking Survive a New Order?',
        'threshold_pass': 'One loss ranks first in all six orders, so naming it is safe',
        'threshold_fail': 'First place changes hands, so there is no single biggest loss',
    },
    'act2_intuition': (
        'Start with the floor. Heat Q reaches a room at absolute temperature T_r, and the pump draws the rest of '
        'its energy, Q − W, from outdoor air at T_o. A perfect machine makes no entropy, so Q / T_r = (Q − W) / '
        'T_o, which gives W_min = Q (T_r − T_o) / T_r. With T_r = 293.15 K and T_o = 278.15 K the floor is 0.512 '
        'units of electricity for ten of heat. Now add the real lift. The water leaves at T_w, the working fluid '
        'condenses at T_h = T_w + 2 K, and it boils at T_c = T_o − 6 K. If the machine reaches a share η of the '
        'ideal, W = Q (T_h − T_c) / (η T_h). The rule of thumb η = 0.5 has some support: Lämmle and colleagues '
        'use it in a worked example, giving 4.4 units of heat per unit of electricity for a 35 °C lift and 3.0 '
        'for 55 °C from a 0 °C source. Their half is counted from source to water, so it already includes the '
        'gaps. Ours applies between the gaps, which makes our machine about 0.42 on their scale. So η = 0.5 here '
        'is an assumption, and so are the two round gaps. With water at 45 °C the model gives 3.33 units of heat per unit of electricity, close to '
        'their measured median of 3.3. Treat that as a sanity check and not as proof, because their homes ran '
        'cooler water over a whole year of weather.'
    ),
    'act2_deepening': (
        'Why do the three savings refuse to add up? Write the electricity as a lift divided by η. Perfecting the '
        'machine halves the electricity that any lift needs, so it saves more when the lift is long. Shortening '
        'the lift saves twice as much while the machine is still wasteful. So the machine fix and the two lift '
        'fixes shrink each other\'s value. Fixed first, the three save 1.440 (water), 1.499 (machine), and 0.484 '
        '(gaps), a sum of 3.423, though only 2.487 units lie above the floor. Fixed last, they save 0.746, 0.512, and 0.268, a sum '
        'of only 1.525. Neither sum matches that 2.487.'
        '\n\n'
        'Averaging over all six orders is one fair split, an idea known from game theory as the Shapley value. It '
        'gives 1.097 for water, 1.010 for the machine, and 0.380 for the gaps, and those do add to 2.487. Yet the '
        'average moves with the weather. At −7 °C outdoors the machine leads, 1.402 to 1.049. At 55 °C water and '
        '5 °C outdoors the water leads, 1.49 to 1.14.'
        '\n\n'
        'Entropy offers a different split that needs no order at all. Outdoor temperature times the entropy made '
        'in each part is the work wasted there, a result engineers call the Gouy–Stodola theorem. That ledger '
        'books 1.532 units to the machine, 0.746 to the water, and 0.209 to the gaps. It is a true record of '
        'where the waste happens now. It is not a forecast of what a repair saves, because cooling the water also '
        'shrinks what the machine wastes. Two honest accounts, two different answers, one machine.'
    ),
    'walkthrough': [
        (
            'Experiment 1 (Turn the Water Down): Start at 45 °C water and 5 °C outdoors, where W = 3.00. Lower the '
            'water to 35 °C. Electricity falls to 2.45, a saving of 0.55 units or about 18%, and the floor stays at '
            '0.51. A real home can only do this if its radiators still give enough heat.'
        ),
        (
            'Experiment 2 (Let the Cold In): Return the water to 45 °C and lower the outdoor air to −7 °C. '
            'Electricity rises to 3.75 and the floor itself rises to 0.92. Fixing the machine first would now save '
            '1.87 units, against 1.38 for the water. A real house would also need more than ten units of heat that day.'
        ),
        (
            'Experiment 3 (Find a Clear Winner): Set the water to 30 °C and the outdoor air to −15 °C. Electricity is '
            '3.47, and the last line changes: the machine now ranks first in all six orders. With cool water and '
            'bitter air there is little water loss left to argue about.'
        ),
    ],
    'act4_title': 'Act IV — Other Floors, Honest Limits, and Where This Stops',
    'act4_human_ai': (
        'An early draft of this page made the very mistake it now warns about. It removed the losses in one '
        'order, found the compressor on top, and said so in a headline. Our AI reviewers objected and proposed '
        'the hot water instead. Running every order, at every whole-degree setting of the two sliders, showed '
        'that neither headline was safe. At 733 of 1,116 settings water and the machine each rank first in three '
        'orders. At 206, mostly cool water in cold air, the machine ranks first in all six. The other 177 split '
        'some other way. The check is short enough to read: skills/engineering/e18/verify_e18_heat_pump_floor.py '
        'builds the distance to the floor once by subtraction and again by adding up the entropy made in each part, and it must '
        'fail when we plant any of three mistakes in it.'
    ),
    'act4_deepening': (
        'Other machines have floors too, and some are closer. Making fresh water from the sea has a least energy '
        'set by salt; Elimelech and Phillip (2011, DOI 10.1126/science.1200488, abstract only) review how far it '
        'can fall. In our own ideal sum, for seawater at an assumed 27 bar of osmotic pressure with half of it '
        'recovered, the limit is 1.04 kWh per cubic meter. One single push at full pressure takes 1.50, even with '
        'perfect pumps and all the pressure in the leftover brine recovered. Two stages, split at the best point, take 1.24, and four take 1.14. Splitting one big step into small ones buys back most of the waste. Computing has a floor as well. '
        'Bérut and colleagues (2012, DOI 10.1038/nature10872, abstract only) erased one bit held by a tiny bead '
        'and saw the heat released approach the predicted minimum when they went slowly.'
        '\n\n'
        'This page leaves people out, and they should be named. Renters rarely choose their radiators. Some homes '
        'have no room for bigger ones. Leaky homes lose heat faster, and insulation cuts the ten units themselves '
        'before any machine starts. Someone with a gas boiler and high electricity prices faces a different sum. '
        'None of that changes the floor, but all of it changes which fix should come next.'
        '\n\n'
        'Does any of this unite gravity with quantum physics? No. Both theories have to respect the laws of heat, '
        'which is why physicists keep meeting heat at the border between them. Tolman and Ehrenfest (1930, DOI '
        '10.1103/PhysRev.36.1791) showed that a column of still air in balance is very slightly warmer at the '
        'bottom, by about 0.3 trillionths of a degree over ten meters at room temperature. Hawking (1975, DOI '
        '10.1007/BF02345020) gave black holes a temperature, about 62 billionths of a kelvin for one as heavy as '
        'the Sun, although gravity itself stays classical in that work. Jacobson (1995, DOI '
        '10.1103/PhysRevLett.75.1260) derived Einstein\'s equation from heat flow, after assuming that a horizon\'s '
        'entropy grows with its area. Two 2017 proposals (Bose et al., DOI 10.1103/PhysRevLett.119.240401; '
        'Marletto and Vedral, DOI 10.1103/PhysRevLett.119.240402) would test whether gravity can entangle two '
        'small masses. This article stays on the near side of that border.'
    ),
    'cf_bridge': '',
    'sources': [
        (
            'Staffell, I., Brett, D., Brandon, N., & Hawkes, A. (2012). A review of domestic heat pumps. Energy & '
            'Environmental Science, 5(11), 9291. DOI: 10.1039/c2ee22653g.'
        ),
        (
            'Lämmle, M., Metz, J., Kropp, M., Wapler, J., Oltersdorf, T., Günther, D., Herkel, S., & Bongs, C. (2023). '
            'Heat Pump Systems in Existing Multifamily Buildings: A Meta-Analysis of Field Measurement Data Focusing '
            'on the Relationship of Temperature and Performance of Heat Pump Systems. Energy Technology, 11(12), '
            '2300379. DOI: 10.1002/ente.202300379.'
        ),
        (
            'Jurkschat, S., Sehr, F. F., Fransen, K., Beblek, A., & Grinewitschus, V. (2023). Measurement Data-Based '
            'Estimation of the Suitability of Existing Properties for the Operation of x to Water Heat Pumps Using a '
            'Seed of 100 Multi-Family Houses and Different Power Shifting Approaches. Energies, 16(21), 7352. '
            'DOI: 10.3390/en16217352.'
        ),
        (
            'Voloshchuk, V., Gullo, P., Nikiforovich, E., & Buyak, N. (2021). Simulation and Exergy Analysis of a '
            'Refrigeration System Using an Open-Source Web-Based Interactive Tool—Comparison of the Conventional '
            'Approach and a Novel One for Avoidable Exergy Destruction Estimation. Applied Sciences, 11(23), 11535. '
            'DOI: 10.3390/app112311535.'
        ),
        (
            'Güngör Çelik, A. (2024). Advanced Exergy Assessment of an Air Source Heat Pump Unit. Bitlis Eren '
            'Üniversitesi Fen Bilimleri Dergisi, 13(1), 15–22. DOI: 10.17798/bitlisfen.1308933.'
        ),
        (
            'Thomson, W. (1854). On the œconomy of the heating or cooling of buildings by means of currents of air. '
            'The London, Edinburgh, and Dublin Philosophical Magazine and Journal of Science, 7(43), 138–142. '
            'DOI: 10.1080/14786445408647437.'
        ),
        (
            'Elimelech, M., & Phillip, W. A. (2011). The Future of Seawater Desalination: Energy, Technology, and the '
            'Environment. Science, 333(6043), 712–717. DOI: 10.1126/science.1200488.'
        ),
        (
            'Bérut, A., Arakelyan, A., Petrosyan, A., Ciliberto, S., Dillenschneider, R., & Lutz, E. (2012). '
            'Experimental verification of Landauer\'s principle linking information and thermodynamics. Nature, '
            '483(7388), 187–189. DOI: 10.1038/nature10872.'
        ),
        (
            'Tolman, R. C., & Ehrenfest, P. (1930). Temperature Equilibrium in a Static Gravitational Field. Physical '
            'Review, 36(12), 1791–1798. DOI: 10.1103/PhysRev.36.1791.'
        ),
        (
            'Hawking, S. W. (1975). Particle creation by black holes. Communications in Mathematical Physics, 43(3), '
            '199–220. DOI: 10.1007/BF02345020.'
        ),
        (
            'Jacobson, T. (1995). Thermodynamics of Spacetime: The Einstein Equation of State. Physical Review '
            'Letters, 75(7), 1260–1263. DOI: 10.1103/PhysRevLett.75.1260.'
        ),
        (
            'Bose, S., Mazumdar, A., Morley, G. W., et al. (2017). Spin Entanglement Witness for Quantum Gravity. '
            'Physical Review Letters, 119(24), 240401. DOI: 10.1103/PhysRevLett.119.240401.'
        ),
        (
            'Marletto, C., & Vedral, V. (2017). Gravitationally Induced Entanglement between Two Massive Particles is '
            'Sufficient Evidence of Quantum Effects in Gravity. Physical Review Letters, 119(24), 240402. '
            'DOI: 10.1103/PhysRevLett.119.240402.'
        ),
        (
            'Nicholson, J. M., et al. (2021). scite: A smart citation index that displays the context of citations '
            'and classifies their intent using deep learning (https://scite.ai). Quantitative Science Studies, 2(3), '
            '882–898. DOI: 10.1162/qss_a_00146.'
        ),
    ],
    'svg': (
        '<svg class="tp-svg-stage" viewBox="0 0 680 220" role="img" aria-label="Electricity needed for ten units of '
        'heat against radiator water temperature, above a dashed floor, beside what each of three fixes saves when '
        'done first or last">\n'
        '            <line x1="48" y1="180" x2="352" y2="180" stroke="currentColor" stroke-opacity="0.35"/>\n'
        '            <line x1="48" y1="30" x2="48" y2="180" stroke="currentColor" stroke-opacity="0.35"/>\n'
        '            <text x="52" y="21" font-size="10.2" font-weight="600" fill="currentColor" data-en="Electricity for 10 units of heat" data-es="Electricidad por 10 unidades de calor">Electricity for 10 units of heat</text>\n'
        '            <path id="tp-e18-real-curve" data-custom-curve="1" d="M 48.0 129.1 L 91.4 121.0 L 134.9 113.2 L 178.3 105.6 L 221.7 98.2 L 265.1 91.1 L 308.6 84.2 L 352.0 77.5" fill="none" stroke="var(--tp-prussian)" stroke-width="2.5" vector-effect="non-scaling-stroke"/>\n'
        '            <path id="tp-e18-ideal-curve" data-custom-curve="1" d="M 48.0 161.7 L 91.4 157.5 L 134.9 153.4 L 178.3 149.5 L 221.7 145.7 L 265.1 142.0 L 308.6 138.4 L 352.0 135.0" fill="none" stroke="var(--tp-sienna)" stroke-width="1.9" stroke-dasharray="4,3" vector-effect="non-scaling-stroke"/>\n'
        '            <line id="tp-e18-floor-line" x1="48" y1="166.0" x2="352" y2="166.0" stroke="var(--tp-verdigris)" stroke-width="1.8" stroke-dasharray="2,3"/>\n'
        '            <circle id="tp-svg-eng-point" cx="221.7" cy="98.2" r="5.6" fill="var(--tp-minium)"/>\n'
        '            <text x="48" y="193" font-size="8.4" fill="currentColor" data-en="Water 25 °C" data-es="Agua 25 °C">Water 25 °C</text>\n'
        '            <text x="352" y="193" text-anchor="end" font-size="8.4" fill="currentColor">60 °C</text>\n'
        '            <text x="112" y="193" font-size="8.4" fill="var(--tp-prussian)" data-en="Machine" data-es="Máquina">Machine</text>\n'
        '            <text x="160" y="193" font-size="8.4" fill="var(--tp-sienna)" data-en="Perfect, no gaps" data-es="Perfecta, sin saltos">Perfect, no gaps</text>\n'
        '            <text x="254" y="193" font-size="8.4" fill="var(--tp-verdigris)" data-en="Floor" data-es="Piso">Floor</text>\n'
        '            <line x1="372" y1="24" x2="372" y2="192" stroke="currentColor" stroke-opacity="0.2"/>\n'
        '            <text x="386" y="21" font-size="10.2" font-weight="600" fill="currentColor" data-en="Saved if fixed first (outline) or last (solid)" data-es="Ahorro si va primero (contorno) o al final (relleno)">Saved if fixed first (outline) or last (solid)</text>\n'
        '            <rect id="tp-e18-water-first" x="404" y="104" width="54" height="72" rx="2" fill="none" stroke="var(--tp-prussian)" stroke-width="1.6"/>\n'
        '            <rect id="tp-e18-water-last" x="404" y="139" width="54" height="37" rx="2" fill="var(--tp-prussian)" fill-opacity="0.45"/>\n'
        '            <rect id="tp-e18-machine-first" x="492" y="101" width="54" height="75" rx="2" fill="none" stroke="var(--tp-sienna)" stroke-width="1.6"/>\n'
        '            <rect id="tp-e18-machine-last" x="492" y="150" width="54" height="26" rx="2" fill="var(--tp-sienna)" fill-opacity="0.45"/>\n'
        '            <rect id="tp-e18-gaps-first" x="580" y="152" width="54" height="24" rx="2" fill="none" stroke="var(--tp-verdigris)" stroke-width="1.6"/>\n'
        '            <rect id="tp-e18-gaps-last" x="580" y="163" width="54" height="13" rx="2" fill="var(--tp-verdigris)" fill-opacity="0.45"/>\n'
        '            <text id="tp-e18-water-lbl" x="431" y="98" text-anchor="middle" font-size="8.8" fill="var(--tp-prussian)">1.44 / 0.75</text>\n'
        '            <text id="tp-e18-machine-lbl" x="519" y="95" text-anchor="middle" font-size="8.8" fill="var(--tp-sienna)">1.50 / 0.51</text>\n'
        '            <text id="tp-e18-gaps-lbl" x="607" y="146" text-anchor="middle" font-size="8.8" fill="var(--tp-verdigris)">0.48 / 0.27</text>\n'
        '            <text x="431" y="190" text-anchor="middle" font-size="8.6" fill="currentColor" data-en="Water" data-es="Agua">Water</text>\n'
        '            <text x="519" y="190" text-anchor="middle" font-size="8.6" fill="currentColor" data-en="Machine" data-es="Máquina">Machine</text>\n'
        '            <text x="607" y="190" text-anchor="middle" font-size="8.6" fill="currentColor" data-en="Gaps" data-es="Saltos">Gaps</text>\n'
        '            <text id="tp-e18-status-lbl" x="48" y="209" font-size="9.3" fill="currentColor">Water 45 °C · Outdoors 5 °C · 3.00 units used, floor 0.51 · Not a design method</text>\n'
        '          </svg>'
    ),
}

PLATE_CAPTION = {
    'alt': (
        'AI illustration: a white radiator glows amber in a dim room; outside, a heat pump unit stands in a frosty garden.'
    ),
    'alt_es': (
        'Ilustración de IA: un radiador blanco brilla en ámbar en un cuarto oscuro; afuera, una bomba de calor en un jardín helado.'
    ),
    'caption_es': (
        'Lámina conceptual E.18-V (imaginando cómo se vería) · Ilustración generada con IA de un radiador blanco y largo en un cuarto '
        'oscuro, con una bomba de calor afuera, en un jardín helado: una imagen libre del calor que pasa del aire frío a un cuarto '
        'tibio. El brillo ámbar es artístico, porque los radiadores de verdad no brillan. No es una casa, un producto ni una instalación real.'
    ),
    'caption': (
        'AI-generated illustration, not a real home or product. The figure below it is drawn from the same numbers the '
        'offline verifier recomputes.'
    ),
}

DISPATCH = {
    'kicker': 'HOME HEATING DISPATCH · LÄMMLE 2023 · JURKSCHAT 2023 · GÜNGÖR ÇELIK 2024',
    'headline': 'The Same Heat Pump Has Two Biggest Losses, Depending on Which You Fix First',
    'body': (
        'At 45 °C water and 5 °C outdoors the model uses 3.00 units of electricity against a floor of 0.51. Fixed '
        'first, the machine would save 1.50 and the water 1.44; averaged over six orders, water leads 1.10 to 1.01. '
        'An explanation of a simplified model, not a design method.'
    ),
}

META_3D = (
    'Heat Pump Electricity Surface Above the Carnot Floor',
    'X: Radiator Water Temperature (°C) · Z: Outdoor Temperature (°C) · Y: Electricity W for 10 Units of Heat',
)

ES_TRANSLATION = {
    # Show the plain slider guide in Spanish too, not the technical digest (see build_longform_folios.py).
    'title_es': '¿Cuánto margen queda? Una bomba de calor y la pérdida que arreglas primero',
    'subtitle_es': 'Para darle diez unidades de calor a un cuarto en un día fresco, un calentador eléctrico común usa diez unidades de electricidad, una bomba de calor típica cerca de tres, y la física permite más o menos media unidad. En el modelo sencillo de esta página, tres pérdidas llenan ese espacio, y cuál parece la mayor depende del orden en que las arregles.',

    'why_es': 'La gente gasta dinero en la pérdida mayor. En este modelo la misma bomba de calor tiene dos, según cuál arregles primero.',

    'bridge_es': 'Continúa E.04 y P.01: una explicación de un modelo simplificado, no es un método de diseño.',
    'plain_es': (
        'En palabras sencillas, una bomba de calor es un refrigerador puesto al revés. Junta calor del aire frío '
        'de afuera y lo entrega, más caliente, al agua de tus radiadores. Supón que un cuarto necesita diez '
        'unidades de calor mientras afuera hay cinco grados. Un calentador eléctrico común usa diez unidades de '
        'electricidad. Una bomba de calor típica usa cerca de tres. Lo mínimo que permite la física es más o '
        'menos media unidad. Tres cosas llenan ese espacio. El agua del radiador va más caliente que el cuarto. '
        'El calor necesita un empujón extra para cruzar cada intercambiador. Y la máquina desperdicia '
        'electricidad por dentro, por fricción y otras pérdidas. El agua más fresca reduce la primera pérdida, y '
        'los radiadores más grandes la hacen posible. Así que un buen arreglo puede ser una perilla o un radiador '
        'más grande. Solo funciona si los radiadores todavía mantienen tibio el cuarto, y no aplica al agua '
        'caliente almacenada para la llave.'
    ),
    'deep_es': (
        'El piso es W_min = Q (T_r − T_o) / T_r: 0.512 unidades de electricidad por diez de calor con el cuarto a '
        '20 °C y 5 °C afuera. El modelo suma tres pérdidas: agua a T_w, saltos supuestos de 2 K y 6 K en los '
        'intercambiadores, y una máquina que alcanza la mitad del ideal (η = 0.5). Con agua a 45 °C usa 2.999 '
        'unidades. En los seis órdenes de arreglo los ahorros suman 2.487, pero cada ahorro cambia: el agua ahorra '
        '1.440 si va primero y 0.746 si va al final; la máquina, 1.499 y 0.512. El promedio da 1.097 para el agua, '
        '1.010 para la máquina y 0.380 para los saltos. Una cuenta aparte con entropía asigna 1.532 a la máquina, '
        '0.746 al agua y 0.209 a los saltos. Lämmle et al. (2023, DOI 10.1002/ente.202300379) midieron una mediana '
        'anual de 3.3 unidades de calor por unidad de electricidad en equipos de aire. Esta página es una explicación, '
        'no es un método de diseño.'
    ),
    'act1_dropcap_es': (
        'Una persona instaladora se arrodilla junto a un radiador en una mañana fría, con una mano en la perilla que '
        'fija qué tan caliente corre el agua. Diez grados menos, y el mismo cuarto tibio le cuesta al hogar bastante '
        'menos electricidad. La perilla funciona porque una bomba de calor no fabrica la mayor parte de su calor. Lo '
        'sube desde el aire de afuera, y una subida más corta pide menos trabajo. Sadi Carnot encontró la regla detrás '
        'de esa subida en 1824, mientras pensaba en máquinas de vapor. Tres décadas después, William Thomson, quien '
        'llegó a ser Lord Kelvin, escribía sobre calentar edificios con corrientes de aire. La regla fija un piso que '
        'ningún diseño ingenioso puede perforar. Según las cuentas sencillas de esta página, una máquina doméstica '
        'típica usa unas seis veces ese piso. ¿A dónde se va el resto? Cada pérdida tiene nombre, pero la mayor cambia '
        'según el orden en que las arregles.'
    ),
    'act1_body_es': (
        '¿Qué muestran las casas reales? Manuel Lämmle y colegas (2023, DOI 10.1002/ente.202300379) midieron bombas de calor en viviendas existentes, '
        'y leímos buena parte de ese artículo. Entre los 58 sistemas que volvieron a examinar, la mediana de los '
        'equipos de aire fue de 3.3 unidades de calor por unidad de electricidad a lo largo de un año. Las casas con '
        'radiadores tuvieron una mediana de 3.2 y las de piso radiante, 4.2; el grupo lo atribuye sobre todo a la '
        'temperatura del agua: 38.9 °C en promedio con radiadores y 33.2 °C con piso radiante. Para una mirada más amplia, Iain Staffell, Dan Brett, Nigel Brandon y Adam Hawkes (2012, DOI 10.1039/c2ee22653g) revisaron las bombas de calor domésticas; solo leímos el resumen.'
        '\n\n'
        'Simon Jurkschat y colegas (2023, DOI 10.3390/en16217352) estudiaron mediciones de 100 edificios de '
        'departamentos y concluyeron que muchas veces se podría bajar la temperatura del agua sin enfriar los cuartos. '
        'El radiador más exigido ponía el límite. Sus ahorros son estimaciones a partir de datos registrados, no una '
        'prueba de antes y después.'
        '\n\n'
        'La pregunta del orden tampoco es nuestra. En ingeniería, una versión cuidadosa se llama análisis exergético '
        'avanzado. Volodymyr Voloshchuk y colegas (2021, DOI 10.3390/app112311535) explican cómo separa el desperdicio '
        'que una pieza causa por sí sola del que causa a través de sus vecinas. Ayşegül Güngör Çelik (2024, DOI '
        '10.17798/bitlisfen.1308933, solo el resumen) lo aplicó a una bomba de calor de aire. Esta página hace algo '
        'más simple: prueba todos los órdenes y te muestra cuánto varían.'
    ),
    'act1_stakes_es': (
        '¿Por qué importa una clasificación? Porque la gente gasta dinero según ella. Si una gráfica dice que el '
        'compresor desperdicia más, quien compra espera a que salga un compresor mejor. Si dice que el agua caliente desperdicia '
        'más, esa misma persona llama a quien instala radiadores. En este modelo, con agua a 45 °C y 5 °C afuera, las '
        'dos gráficas salen de la misma máquina. Arregla primero la máquina y ahorra 1.50 unidades, contra 0.75 del '
        'agua al final. Arregla primero el agua y ahorra 1.44, contra 0.51 de la máquina al final. En promedio sobre '
        'los seis órdenes casi empatan: 1.10 para el agua y 1.01 para la máquina. Así que la pregunta útil no es cuál '
        'pérdida es la mayor. Es qué arreglo puedes hacer ahora y cuánto ahorra desde donde estás hoy.'
    ),
    'pullquote_es': '"En este modelo, muchas veces no hay una sola pérdida mayor. Lo que cuenta es el siguiente arreglo, y lo que ahorra desde donde estás hoy."',

    'act2_analogy_es': (
        'Mueve la palanca de una vieja bomba de mano sobre el pozo de un pueblo. Cada cubeta debe subir desde el agua '
        'hasta la salida, así que un pozo más hondo pide más esfuerzo. Ahora pon la salida un metro más arriba de lo '
        'que la cubeta necesita, deja que el nivel del agua baje un poco y permite que el óxido endurezca la palanca. '
        'Cada falla te cuesta esfuerzo. El óxido pesa más en un pozo hondo que en uno poco profundo, porque luchas contra él en '
        'cada jalón. Baja la salida y el óxido también cuesta menos. Hasta aquí llega la imagen: una cubeta pesa lo '
        'mismo a cualquier profundidad, así que su subida depende solo de la altura, mientras que el trabajo de mover '
        'calor depende también de qué tan lejos del cero absoluto está el lado caliente.'
    ),
    'act2_plain_primer_es': (
        'Dos deslizadores mueven el panel técnico de abajo. Temperatura del Agua del Radiador (Radiator Water Temperature en el panel) fija qué tan caliente '
        'sale el agua de la máquina, desde unos tibios 25 °C hasta 60 °C. Temperatura Exterior (Outdoor Temperature) fija el aire que usa la '
        'máquina, desde una helada de −15 °C hasta unos suaves 15 °C. El cuarto se queda a 20 °C y siempre recibe diez '
        'unidades de calor. Lee la primera línea para ver la electricidad usada y el piso debajo de ella. La tercera '
        'muestra cuánto ahorraría cada arreglo si lo hicieras primero. Suma esos tres números y obtienes más que toda '
        'la diferencia, lo cual no puede ser. Esa suma incómoda es la pista que sigue esta página.'
    ),
    'act2_intuition_es': (
        'Empieza por el piso. El calor Q llega a un cuarto con temperatura absoluta T_r, y la bomba toma el resto '
        'de su energía, Q − W, del aire exterior a T_o. Una máquina perfecta no crea entropía, así que Q / T_r = '
        '(Q − W) / T_o, y de ahí W_min = Q (T_r − T_o) / T_r. Con T_r = 293.15 K y T_o = 278.15 K, el piso es de '
        '0.512 unidades de electricidad por diez de calor. Ahora agrega la subida real. El agua sale a T_w, el '
        'fluido de trabajo se condensa a T_h = T_w + 2 K y hierve a T_c = T_o − 6 K. Si la máquina alcanza una '
        'fracción η del ideal, W = Q (T_h − T_c) / (η T_h). La regla práctica η = 0.5 tiene algo de respaldo: '
        'Lämmle y colegas la usan en un ejemplo, que da 4.4 unidades de calor por unidad de electricidad para una '
        'subida de 35 °C y 3.0 para 55 °C desde una fuente a 0 °C. Su mitad se cuenta de la fuente al agua, así '
        'que ya incluye los saltos. La nuestra se aplica entre los saltos, y eso deja a nuestra máquina en cerca '
        'de 0.42 en su escala. Así que aquí η = 0.5 es un supuesto, igual que los dos saltos redondos. Con agua a '
        '45 °C el modelo da 3.33 unidades de calor por unidad de electricidad, cerca de la mediana medida de 3.3. Tómalo como una revisión de sentido común y '
        'no como prueba, porque esas casas usaron agua más fresca durante todo un año de clima.'
    ),
    'act2_deepening_es': (
        '¿Por qué los tres ahorros no suman bien? Escribe la electricidad como una subida dividida entre η. '
        'Perfeccionar la máquina reduce a la mitad la electricidad que pide cualquier subida, así que ahorra más '
        'cuando la subida es larga. Acortar la subida ahorra el doble mientras la máquina todavía desperdicia. '
        'Así, el arreglo de la máquina y los dos que acortan la subida se quitan valor entre sí. Si van primero, '
        'los tres ahorran 1.440 (agua), 1.499 (máquina) y 0.484 (saltos), una suma de 3.423 contra una diferencia '
        'real de 2.487. Si van al final, ahorran 0.746, 0.512 y 0.268, una suma de apenas 1.525. Ninguna de las '
        'dos sumas es la diferencia real.'
        '\n\n'
        'Promediar los seis órdenes es un reparto justo, una idea que la teoría de juegos llama valor de Shapley. '
        'Da 1.097 para el agua, 1.010 para la máquina y 0.380 para los saltos, y esos sí suman 2.487. Pero el '
        'promedio se mueve con el clima. Con −7 °C afuera va adelante la máquina, 1.402 contra 1.049. Con agua a '
        '55 °C y 5 °C afuera va adelante el agua, 1.49 contra 1.14.'
        '\n\n'
        'La entropía ofrece otro reparto que no necesita ningún orden. La temperatura exterior por la entropía '
        'creada en cada parte es el trabajo desperdiciado ahí, un resultado que en ingeniería se llama teorema de '
        'Gouy–Stodola. Esa cuenta asigna 1.532 unidades a la máquina, 0.746 al agua y 0.209 a los saltos. Es un '
        'registro fiel de dónde ocurre el desperdicio ahora. No es un pronóstico de lo que ahorra un arreglo, '
        'porque enfriar el agua también reduce lo que desperdicia la máquina. Dos cuentas honestas, dos '
        'respuestas distintas, una sola máquina.'
    ),
    'act4_human_ai_es': (
        'Un primer borrador de esta página cometió justo el error del que ahora advierte. Quitó las pérdidas en '
        'un solo orden, encontró al compresor arriba y lo puso en un titular. Las IA que lo revisaron no '
        'estuvieron de acuerdo y propusieron el agua caliente. Probar todos los órdenes, en cada grado entero de '
        'los dos deslizadores, mostró que ningún titular era seguro. En 733 de 1,116 ajustes, el agua y la '
        'máquina quedan primero en tres órdenes cada una. En 206, casi todos con agua fresca y aire frío, la '
        'máquina queda primero en los seis. Los otros 177 se reparten de otra forma. La revisión es corta y se '
        'puede leer: skills/engineering/e18/verify_e18_heat_pump_floor.py construye la diferencia una vez por '
        'resta y otra al sumar la entropía creada en cada parte, y debe fallar cuando le plantamos cualquiera de '
        'tres errores.'
    ),
    'act4_deepening_es': (
        'Otras máquinas también tienen piso, y algunas están más cerca. Sacar agua dulce del mar tiene una '
        'energía mínima que fija la sal; Elimelech y Phillip (2011, DOI 10.1126/science.1200488, solo el resumen) '
        'revisan cuánto puede bajar. En nuestra propia cuenta ideal, para agua de mar con una presión osmótica '
        'supuesta de 27 bar y la mitad recuperada, el límite es 1.04 kWh por metro cúbico. Un solo empujón a toda '
        'presión usa 1.50, aun con bombas perfectas y si se recupera toda la presión de la salmuera que sobra. '
        'Dos etapas, repartidas en el mejor punto, usan 1.24 y cuatro usan 1.14. Partir un paso grande en pasos pequeños recupera la mayor parte '
        'del desperdicio. La computación también tiene un piso. Bérut y colegas (2012, DOI 10.1038/nature10872, '
        'solo el resumen) borraron un bit guardado en una esfera diminuta y vieron que el calor liberado se '
        'acercaba al mínimo previsto cuando iban despacio.'
        '\n\n'
        'Esta página deja fuera a personas que hay que nombrar. Quien renta casi nunca elige sus radiadores. '
        'Algunas casas no tienen espacio para unos más grandes. Las casas con fugas pierden calor más rápido, y '
        'el aislamiento reduce las diez unidades antes de que arranque cualquier máquina. Quien tiene caldera de '
        'gas y electricidad cara enfrenta otra cuenta. Nada de eso cambia el piso, pero todo cambia cuál arreglo '
        'conviene hacer después.'
        '\n\n'
        '¿Algo de esto une la gravedad con la física cuántica? No. Las dos teorías tienen que respetar las leyes '
        'del calor, y por eso la física se topa con el calor en la frontera entre ambas. Tolman y Ehrenfest '
        '(1930, DOI 10.1103/PhysRev.36.1791) mostraron que una columna de aire quieto y en equilibrio está un '
        'poquito más caliente abajo, cerca de 0.3 billonésimas de grado en diez metros a temperatura ambiente. '
        'Hawking (1975, DOI 10.1007/BF02345020) les dio temperatura a los agujeros negros, unas 62 '
        'milmillonésimas de kelvin para uno con la masa del Sol, aunque en ese trabajo la gravedad sigue siendo '
        'clásica. Jacobson (1995, DOI 10.1103/PhysRevLett.75.1260) dedujo la ecuación de Einstein a partir del '
        'flujo de calor, tras suponer que la entropía de un horizonte crece con su área. Dos propuestas de 2017 '
        '(Bose et al., DOI 10.1103/PhysRevLett.119.240401; Marletto y Vedral, DOI 10.1103/PhysRevLett.119.240402) '
        'pondrían a prueba si la gravedad puede entrelazar dos masas pequeñas. Este artículo se queda de este '
        'lado de la frontera.'
    ),
    'disc_body_es': (
        'Con agua a 45 °C y 5 °C afuera, el modelo usa 3.00 unidades de electricidad contra un piso de 0.51. Si va '
        'primero, la máquina ahorraría 1.50 y el agua 1.44; en el promedio de seis órdenes va adelante el agua, 1.10 '
        'contra 1.01. Una explicación de un modelo simplificado, no un método de diseño.'
    ),
    'steps_es': [
        (
            'Etapa 1 (El Piso): Toma Q = 10 unidades de calor (kilowatts-hora, por ejemplo) entregadas a un cuarto a '
            'T_r = 20 °C mientras el aire exterior está a T_o. La primera ley dice que la electricidad W y el calor '
            'tomado de afuera suman Q. La segunda dice que la entropía no puede bajar, así que Q / T_r debe ser al '
            'menos (Q − W) / T_o, con temperaturas en kelvins. Despejando, W ≥ W_min = Q (T_r − T_o) / T_r. Con 5 °C '
            'afuera W_min = 0.512 unidades, y con −7 °C es 0.921. Ninguna bomba de calor que use ese aire puede gastar menos.'
        ),
        (
            'Etapa 2 (Tres Pérdidas Encima): En este modelo las máquinas reales quedan arriba del piso por tres '
            'razones. Agua: los radiadores trabajan a T_w, más calientes que el cuarto. Saltos: el calor solo cruza un '
            'intercambiador cuesta abajo, así que suponemos el fluido 2 K más caliente que el agua y 6 K más frío que '
            'el aire. Máquina: las pérdidas de compresor, motor, válvula y ventilador se juntan en un factor supuesto '
            'η = 0.5, la mitad del ideal. En conjunto, W = Q (T_h − T_c) / (η T_h) con T_h = T_w + 2 K y T_c = T_o − 6 K. '
            'Con agua a 45 °C y 5 °C afuera, W = 2.999 unidades.'
        ),
        (
            'Etapa 3 (Seis Órdenes, Un Total): Quita las pérdidas una por una. Hay seis órdenes, y en cada uno los tres '
            'ahorros suman la misma W − W_min = 2.487. Los ahorros sueltos no se quedan quietos. Bajar el agua a 20 °C '
            'ahorra 1.440 si va primero y 0.746 si va al final. Perfeccionar la máquina ahorra 1.499 primero y 0.512 al '
            'final. En tres órdenes gana el agua; en los otros tres, la máquina. El verificador repite esto en 1,116 '
            'ajustes de grados enteros y encuentra ese mismo reparto de tres a tres en 733. Es la multiplicación en acción: el que arreglas primero de los dos suele verse mayor.'
        ),
        (
            'Etapa 4 (Una Cuenta Aparte y Qué Mostraría que Está Mal): La entropía da un segundo camino. Multiplica '
            'T_o por la entropía creada en cada parte y salen 0.746 para el agua, 1.532 para la máquina y 0.209 para '
            'los saltos, que también suman 2.487. Lo que afirmamos: en una máquina estable con estas tres '
            'pérdidas, el tamaño de cada ahorro depende del orden de arreglo, y en muchos ajustes también depende '
            'cuál pérdida queda primero. Falla si (1) los órdenes o la cuenta no cierran, (2) las pérdidas '
            'medidas resultan sumarse y no multiplicarse, de modo que el desperdicio de la máquina no crece con la subida, o (3) el '
            'deshielo, las bombas de agua o los arranques y paros toman una parte grande, pues no están en el modelo.'
        ),
    ],
    'rules_es': [
        (
            'Esto es una explicación de un modelo estable y simplificado, con saltos supuestos (2 K, 6 K) y una máquina '
            'supuesta a la mitad del ideal; no dimensiones, compres ni ajustes equipo real con sus números.'
        ),
        (
            'Da siempre el piso con sus condiciones: Q (T_r - T_o) / T_r en kelvins, para este cuarto y este aire '
            'exterior. Una fuente más tibia o una entrega más fresca cambia el piso.'
        ),
        (
            'Antes de llamar mayor a una pérdida, calcula el ahorro de quitarla primero, al final y en promedio sobre '
            'todos los órdenes, y di cuál de esos usa la afirmación.'
        ),
        (
            'Revisa que cada orden de arreglo sume W - W_min, y que T_o por la entropía creada en cada parte sume el '
            'mismo número con un cálculo aparte.'
        ),
        (
            'No conviertas el ahorro en una condición estable en un recibo anual: el clima, el deshielo, las bombas de '
            'agua, los arranques y el agua caliente de la llave no están en el modelo.'
        ),
    ],
    'walkthrough_es': [
        (
            'Experimento 1 (Baja la Temperatura del Agua): Empieza con agua a 45 °C y 5 °C afuera, donde W = 3.00. Baja '
            'el agua a 35 °C. La electricidad cae a 2.45, un ahorro de 0.55 unidades o cerca de 18%, y el piso sigue en '
            '0.51. Una casa real solo puede hacerlo si sus radiadores todavía dan suficiente calor.'
        ),
        (
            'Experimento 2 (Deja Entrar el Frío): Regresa el agua a 45 °C y baja el aire exterior a −7 °C. La '
            'electricidad sube a 3.75 y el piso mismo sube a 0.92. Arreglar primero la máquina ahorraría ahora 1.87 '
            'unidades, contra 1.38 del agua. Una casa real también necesitaría más de diez unidades de calor ese día.'
        ),
        (
            'Experimento 3 (Encuentra un Ganador Claro): Pon el agua a 30 °C y el aire exterior a −15 °C. La '
            'electricidad es 3.47, y la última línea cambia: la máquina queda primero en los seis órdenes. Con agua '
            'fresca y aire helado queda poca pérdida de agua que discutir.'
        ),
    ],
    'distill_diagram_es': {
        'analogy_title': 'Altura de la Salida, Nivel del Agua y Óxido',
        'analogy_sub': 'Cada grado extra de subida cuesta trabajo, y una máquina que desperdicia cobra de más por cada uno',
        'force_a_title': 'Temperatura del Agua del Radiador',
        'force_a_sub': 'El agua más caliente sube el lado de entrega; los radiadores grandes permiten bajarla',
        'force_b_title': 'Temperatura Exterior',
        'force_b_sub': 'El aire más frío baja el lado de la fuente y levanta el piso mismo',
        'threshold_title': '¿La Clasificación Resiste Otro Orden?',
        'threshold_pass': 'Una pérdida queda primero en los seis órdenes, así que se puede nombrar',
        'threshold_fail': 'El primer lugar cambia de manos, así que no hay una sola pérdida mayor',
    },
    'sidenote_1_es': {
        'kicker': 'NOTA LATERAL E.18-A · QUITA EL AGUA CALIENTE',
        'body': (
            'Supón radiadores sin fin, de modo que agua a 20 °C pudiera calentar un cuarto a 20 °C. La pérdida del agua '
            'desaparece, pero el modelo todavía pide 1.559 unidades con 5 °C afuera, tres veces el piso de 0.512. Quedan '
            'los saltos y la máquina. El tamaño del radiador también rinde cada vez menos. Con el mismo calor y '
            'partiendo de 45 °C, la regla usual (la entrega crece con la potencia 1.3 de la diferencia de temperatura) '
            'da agua a 34.7 °C con el doble de superficie, 28.6 °C con cuatro veces y 25.0 °C con ocho. La electricidad '
            'baja de 2.999 a 2.432, 2.081 y 1.869 unidades.'
        ),
    },
    'sidenote_2_es': {
        'kicker': 'NOTA LATERAL E.18-B · QUITA LA PÉRDIDA DE LA MÁQUINA',
        'body': (
            'Ahora supón una máquina perfecta por dentro (η = 1), con el agua a 45 °C y los saltos abiertos. La '
            'electricidad baja a la mitad, 1.499 unidades, todavía casi tres veces el piso. La mejora del agua '
            'también vale la mitad: el agua ideal a 20 °C ahorraría 0.720 unidades en vez de 1.440, porque una '
            'máquina perfecta no desperdicia nada extra en cada grado de subida. Esa es toda la razón de que la '
            'clasificación se mueva. La pérdida de la máquina multiplica la subida, así que ninguna rebanada fija le '
            'toca a una sola parte.'
        ),
    },
}

# Plain chapters in place of the shared template sentences, which do not describe this folio (see build_longform_folios.py).
PLAIN_SPINE = {'en': {'i1': ['The page compares two machines that do the same job. Both keep a room at 20 °C while it is 5 °C outside, and both deliver ten units '
               'of heat. One is typical. The other is as good as physics allows. Everything between them is loss, and the model gives it three '
               'names: water hotter than the room, heat exchangers that need a push, and waste inside the machine.',
               'The model leaves a lot out. It has no frost on the outdoor coil, no pumps, no stopping and starting, and no tank of hot tap water. '
               'It also assumes that the machine reaches half of the ideal and that the exchangers need gaps of 2 and 6 degrees. Change those '
               'assumptions and the numbers change. The pattern stays: when losses multiply, what one fix is worth depends on the fixes already '
               'made.'],
        'stage': ['Change the room or the weather and the floor moves. If the outdoor air were as warm as the room, the floor would be zero.',
                  "Notice that the machine's half applies to the whole lift. That is why its waste grows when the water runs hotter.",
                  'The savings from fixing each loss first add to 3.42, more than the 2.49 there is to save. Both numbers are right. They answer '
                  'different questions.',
                  'The two routes use different sums, so a slip in one should show up as a disagreement. The checker compares them over a grid of '
                  'water and outdoor temperatures.'],
        'ii1': ['Read the rule from left to right. Q is the heat the room receives. The difference between the hot and the cold temperature is the '
                'lift, counted from the cold fluid outdoors to the hot fluid indoors. Multiply the heat by the lift, divide by the hot temperature in kelvins, and you have the electricity an ideal machine would need for that lift. Divide by η, the share of the ideal the real machine reaches, and you have '
                'what the meter shows.',
                'The next part is the floor. It uses the room and the outdoor air themselves, with no gaps and a perfect machine. The last part says '
                'what lies between the two: the outdoor temperature multiplied by the entropy made along the way.'],
        'ii2': 'The argument takes four steps. You can follow each one with a pocket calculator, and the script that comes with this page recomputes '
               'the numbers:',
        'ii3': ['The skill file that comes with this page asks anyone who reuses it, person or AI, to keep five rules:',
                'The checker tests the numbers, not the judgment. We planted three mistakes in it, one at a time, to see that it fails when it '
                'should.'],
        'ii4': '<strong>What the two tests show:</strong> take one loss away and another can be worth a different amount. A chart that gives each '
               'loss one fixed slice cannot show that.',
        'iii2': 'Set the water to 45 °C and the outdoor air to 5 °C. The table shows what the model gives there. The last line says the ranking '
                'depends on the order because, out of six orders, water comes first in three and the machine in the other three.',
        'iv3': ['The same trap waits wherever losses multiply instead of add. Before you trust a chart of losses, ask in what order it removed them. '
                'Another page asks a heat exchanger a question just as plain, whether more tube can ever cool less: <a '
                'href="https://informatico.ai/essays/bigger-cooler-cools-less/">The Cooler That Got Worse as It Got Bigger</a>.',
                '<strong>About this edition:</strong> {rev}'],
        'labels': [('Classical Obstruction &amp; Structural Boundary', 'What We Compare, and What We Leave Out'),
                   ('Formal Problem Statement, State-Space Manifold &amp; Governing Operator', 'The Rule in One Line'),
                   ('Four-Stage Proof &amp; Mechanism Decomposition (Stages 1&ndash;4)', 'The Argument in Four Steps'),
                   ('Deterministic Verification Invariants, Dimensional Scaling &amp; Stability Bounds', 'Five Rules for Using These Numbers'),
                   ('Counterfactual Axiom-Knockout &amp; Singular Boundary Anatomy', 'What If One Loss Disappeared?'),
                   ('Worked Numerical Verification &amp; Reference Telemetry Benchmark', 'Check the Numbers'),
                   ('Cross-Disciplinary Continuum &amp; Systems Transfer', 'Where Else This Happens'),
                   (' Derivation &amp; State Transition', ''),
                   ('CANONICAL GOVERNING OPERATOR', 'THE RULE BEHIND THIS PAGE'),
                   ('Observable / Proof Metric', 'What Is Measured'),
                   ('<strong>Formal Stage Mechanism:</strong> ', ''),
                   ('Primary Counterfactual Knockout', 'First test'),
                   ('Secondary Coupling &amp; Regime Boundary', 'Second test'),
                   ('<strong>Invariant E.18-R', '<strong>Rule R')]},
 'es': {'i1': ['Esta página compara dos máquinas que hacen el mismo trabajo. Las dos mantienen un cuarto a 20 °C mientras afuera hay 5 °C, y las dos '
               'entregan diez unidades de calor. Una es típica. La otra es tan buena como permite la física. Todo lo que hay entre ellas es pérdida, '
               'y el modelo le da tres nombres: agua más caliente que el cuarto, intercambiadores que necesitan un empujón y desperdicio dentro de '
               'la máquina.',
               'El modelo deja mucho fuera. No tiene escarcha en el serpentín de afuera, ni bombas de agua, ni arranques y paros, ni un tanque de '
               'agua caliente para la llave. También supone que la máquina alcanza la mitad del ideal y que los intercambiadores necesitan saltos de '
               '2 y 6 grados. Cambia esos supuestos y cambian los números. El patrón se queda: cuando las pérdidas se multiplican, lo que vale un '
               'arreglo depende de los arreglos que ya hiciste.'],
        'stage': ['Cambia el cuarto o el clima y el piso se mueve. Si el aire de afuera estuviera tan tibio como el cuarto, el piso sería cero.',
                  'Fíjate en que el factor de un medio de la máquina se aplica a toda la subida. Por eso su desperdicio crece cuando el agua corre más caliente.',
                  'Los ahorros de arreglar cada pérdida primero suman 3.42, más que los 2.49 que hay por ahorrar. Los dos números son correctos. '
                  'Responden preguntas distintas.',
                  'Los dos caminos usan cuentas distintas, así que un error en uno debería notarse como un desacuerdo. El verificador los compara en '
                  'una cuadrícula de temperaturas del agua y del exterior.'],
        'ii1': ['Lee la regla de izquierda a derecha. Q es el calor que recibe el cuarto. La diferencia entre la temperatura caliente y la fría es '
                'la subida, contada desde el fluido frío de afuera hasta el fluido caliente de adentro. Multiplica el calor por la subida, divide entre la temperatura caliente en kelvins, y tienes la electricidad que necesitaría una máquina ideal para esa subida. Divide entre η, la fracción del ideal que '
                'alcanza la máquina real, y tienes lo que marca el medidor.',
                'La siguiente parte es el piso. Usa el cuarto y el aire exterior mismos, sin saltos y con una máquina perfecta. La última parte dice '
                'qué hay entre los dos: la temperatura exterior multiplicada por la entropía creada en el camino.'],
        'ii2': 'El argumento tiene cuatro pasos. Puedes seguir cada uno con una calculadora de bolsillo, y el programa que acompaña a esta página '
               'recalcula los números:',
        'ii3': ['El archivo de skill que acompaña a esta página le pide a quien lo reutilice, persona o IA, que respete cinco reglas:',
                'El verificador revisa los números, no el criterio. Le plantamos tres errores, uno a la vez, para ver que falla cuando debe.'],
        'ii4': '<strong>Lo que muestran las dos pruebas:</strong> quita una pérdida y otra puede valer una cantidad distinta. Una gráfica que le da '
               'a cada pérdida una sola rebanada fija no puede mostrar eso.',
        'iii2': 'Pon el agua a 45 °C y el aire exterior a 5 °C. La tabla muestra lo que da el modelo ahí. La última línea dice que la clasificación '
                'depende del orden porque, de seis órdenes, el agua va primero en tres y la máquina en los otros tres.',
        'iv3': ['La misma trampa espera donde las pérdidas se multiplican en lugar de sumarse. Antes de confiar en una gráfica de pérdidas, pregunta '
                'en qué orden las quitó. Otra página le hace a un intercambiador de calor una pregunta igual de sencilla, si más tubo puede enfriar '
                'menos: <a href="https://informatico.ai/es-mx/essays/bigger-cooler-cools-less/">El Enfriador Que Empeoraba al Crecer</a>.',
                '<strong>Sobre esta edición:</strong> {rev}'],
        'labels': [('Obstrucci&oacute;n Cl&aacute;sica y Frontera Estructural', 'Qué Comparamos y Qué Dejamos Fuera'),
                   ('Enunciado Formal, Variedad de Espacio de Estados y Operador Gobernante', 'La Regla en una Línea'),
                   ('Descomposici&oacute;n Demostrativa y Mecanismo en Cuatro Etapas (Etapas 1&ndash;4)', 'El Argumento en Cuatro Pasos'),
                   ('Invariantes de Verificaci&oacute;n Determinista, Escalamiento Dimensional y Cotas de Estabilidad',
                    'Cinco Reglas para Usar Estos Números'),
                   ('An&aacute;lisis Contrafactual de Supresi&oacute;n de Axiomas y Anatom&iacute;a de Frontera Singular',
                    '¿Y Si Desapareciera una Pérdida?'),
                   ('Verificaci&oacute;n Num&eacute;rica Paso a Paso y Telemetr&iacute;a de Referencia', 'Revisa los Números'),
                   ('Transferencia Interdisciplinaria de Sistemas y Continuo', 'Dónde Más Pasa Esto'),
                   ('Derivaci&oacute;n y Transici&oacute;n de Estado &middot; ', ''),
                   ('OPERADOR GOBERNANTE CAN&Oacute;NICO', 'LA REGLA DETRÁS DE ESTA PÁGINA'),
                   ('Observable / M&eacute;trica de Prueba', 'Qué Se Mide'),
                   ('<strong>Mecanismo formal de la etapa:</strong> ', ''),
                   ('Supresi&oacute;n contrafactual primaria', 'Primera prueba'),
                   ('Acoplamiento secundario y frontera de r&eacute;gimen', 'Segunda prueba'),
                   ('<strong>Invariante E.18-R', '<strong>Regla R')]}}

# Template labels to replace anywhere on the page, in both languages.
PLAIN_SPINE['page'] = [('Frontier discovery', 'What this page shows'),
 ('Descubrimiento de frontera', 'Lo que muestra esta página'),
 ('2 · TWO COMPETING FORCES', '2 · TWO TEMPERATURES YOU CAN CHANGE'),
 ('2 · DOS FUERZAS EN COMPETENCIA', '2 · DOS TEMPERATURAS QUE PUEDES CAMBIAR'),
 ('3 · CRITICAL TIPPING POINT', '3 · THE QUESTION'),
 ('3 · UMBRAL CRÍTICO DE FASE', '3 · LA PREGUNTA'),
 ('STABLE / NOMINAL REGIME', 'SAME LOSS FIRST IN EVERY ORDER'),
 ('RÉGIMEN ESTABLE / NOMINAL', 'LA MISMA PÉRDIDA PRIMERO EN TODOS LOS ÓRDENES'),
 ('CRITICAL BREAKDOWN REGIME', 'FIRST PLACE DEPENDS ON THE ORDER'),
 ('RÉGIMEN DE RUPTURA CRÍTICA', 'EL PRIMER LUGAR DEPENDE DEL ORDEN'),
 ('sets two competing mechanisms in tension (center) around a sharp tipping point (right) that you can test directly',
  'leads to the two temperatures you can change (center) and to the question of whether the ranking survives a new order (right), which you can test'),
 ('pone en tensión dos mecanismos en competencia (centro) alrededor de un umbral crítico (derecha) que puedes probar directamente',
  'lleva a las dos temperaturas que puedes cambiar (centro) y a la pregunta de si la clasificación resiste otro orden (derecha), que puedes probar'),
 ('VISUAL INTUITION BRIDGE → GOVERNING OPERATOR', 'FROM THE PICTURE TO THE RULE'),
 ('PUENTE DE INTUICIÓN VISUAL → OPERADOR GOBERNANTE', 'DEL DIBUJO A LA REGLA'),
 ('Acto I — Historia humana y punto de inflexi&oacute;n (E.18)', 'Acto I — Una perilla, un radiador y un piso que nadie puede perforar'),
 ('Acto II — C&oacute;mo funciona: de la intuici&oacute;n a la ley gobernante (E.18)',
  'Acto II — Cómo funciona: una bomba de mano, tres subidas de más y una suma incómoda'),
 ('Acto IV — Potencial humano + IA y transferencia entre escalas (E.18)', 'Acto IV — Otros pisos, límites honestos y hasta dónde llega esto'),
 ('Live parameter coupling:', 'Drag this number:'),
 ('Acoplamiento en vivo:', 'Arrastra este número:'),
 ('under governing law', 'It feeds this rule:'),
 ('bajo la ley gobernante', 'Alimenta esta regla:'),
 ('Mecanismo T&eacute;cnico, Fuerzas en Competencia y Umbral Cr&iacute;tico:', 'Los números:'),
 ('no asesoría médica', 'no es asesoría profesional'),
 ('<strong>Acto III — Laboratorio interactivo:</strong> los deslizadores en tiempo real y las cuatro lentes del observatorio (superficie 3D, retrato de fase, listón de '
  'conservación y radar polar) permiten explorar los umbrales críticos directamente en el navegador.',
  '<strong>Acto III — Laboratorio:</strong> dos deslizadores, el del agua y el del aire exterior, muestran la electricidad, el piso y cuál pérdida queda primero en cada '
  'orden.')]
PLAIN_SPINE['headline_es'] = 'La misma bomba de calor tiene dos pérdidas mayores, según cuál arregles primero'

LONGFORM_DATA['plain_spine'] = PLAIN_SPINE
