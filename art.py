"""Original vector artwork for PurrTempo."""
COATS = {
    "Marmalade": ("#ffb666", "#e98542"),
    "Blueberry": ("#aaa6f6", "#7973c8"),
    "Sesame": ("#9faab7", "#68788c"),
    "Mochi": ("#fff5df", "#e5caab"),
    "Strawberry": ("#ffabc4", "#e86f99"),
    "Matcha": ("#b8e5a4", "#79b96d"),
}


def _flowers():
    flowers = ""
    for x, y, petal, center in (
        (92, 35, "#ff9bb5", "#ffdc77"),
        (111, 30, "#ffdc77", "#ff7999"),
        (130, 28, "#a1efcf", "#ff7999"),
        (149, 30, "#ffdc77", "#ff7999"),
        (168, 35, "#ff9bb5", "#ffdc77"),
    ):
        for dx, dy in ((0, -5.5), (5.5, 0), (0, 5.5), (-5.5, 0), (3.8, -3.8), (-3.8, -3.8)):
            flowers += (f'<circle cx="{x+dx}" cy="{y+dy}" r="4.2" fill="{petal}" '
                        f'stroke="#302638" stroke-width="1.5"/>')
        flowers += f'<circle cx="{x}" cy="{y}" r="3.1" fill="{center}" stroke-width="1.7"/>'
    return flowers


OUTFITS = {
    "Plain": (0, ""),
    "Bow tie": (1, '<path d="M129 109l-19 -9v19l19 -9 19 9v-19Z" fill="#ff7597"/>'
                    '<circle cx="129" cy="110" r="5" fill="#ffd562"/>'
                    '<circle cx="117" cy="106" r="1.7" fill="#fff5df" stroke="none"/>'
                    '<circle cx="141" cy="114" r="1.7" fill="#fff5df" stroke="none"/>'),
    "Explorer": (3, '<path d="M79 101Q130 117 181 101L161 116 146 115 130 131 114 115 99 116Z" fill="#66dbb5"/>'
                    '<circle cx="130" cy="115" r="4" fill="#fff5df"/>'
                    '<path d="M94 108l7 8M166 108l-7 8" stroke-width="2.2"/>'),
    "Royal": (5, '<path d="M108 31L101 6 120 18 130 2 140 18 159 6 152 31Z" fill="#ffda65"/>'
                 '<circle cx="130" cy="21" r="4.2" fill="#fa76a6"/>'
                 '<circle cx="111" cy="23" r="2.6" fill="#7fc8ff" stroke="none"/>'
                 '<circle cx="149" cy="23" r="2.6" fill="#7fc8ff" stroke="none"/>'),
    "Flower crown": (7, _flowers()),
    "Wizard": (10, '<path d="M101 39Q127 -11 158 34L165 40Q130 30 96 41Z" fill="#7d6ee6"/>'
                   '<path d="M96 41q35 -11 69 -1l-3 9q-32 -8 -64 0Z" fill="#5c4cc4"/>'
                   '<path d="M130 14l3.5 7 7.5 1-5.5 5 1.5 7.5-7 -4-7 4 1.5 -7.5-5.5 -5 7.5 -1Z" fill="#ffdc77" stroke="none"/>'
                   '<circle cx="143" cy="31" r="2.2" fill="#a1efcf" stroke="none"/>'
                   '<circle cx="113" cy="30" r="2.2" fill="#ff9bb5" stroke="none"/>'),
}


def portrait(coat, paw=0, blink=False, rest=False, outfit="Plain", swing=0, happy=False, angry=False,
             look_x=0, look_y=0):
    fur, stripe = COATS[coat]
    ink = "#302638"
    cream = "#fff5df"
    pink = "#ff8fae"
    bob = round(swing / 3)
    pulse = abs(swing) / 6

    eyes = f'<g stroke="none" fill="{pink}" opacity=".72">'
    eyes += '<ellipse cx="82" cy="90" rx="12" ry="5"/><ellipse cx="178" cy="90" rx="12" ry="5"/></g>'
    eyes += '<path d="M75 88l4 3M82 87l4 3M170 88l4 3M177 87l4 3" stroke="#ff6f99" stroke-width="1.6" opacity=".75"/>'
    for i, x in enumerate((99, 161), 1):
        px, py = x + look_x, 75 + look_y
        if angry:
            eyes += f'<ellipse cx="{px}" cy="{py + 1}" rx="7" ry="8.5" fill="{ink}"/>'
            eyes += f'<circle cx="{px-2.5}" cy="{py - 2}" r="2.4" fill="#fff" stroke="none"/>'
        elif happy:
            eyes += f'<path d="M{x-8} 78q8 -16 16 0" fill="none"/>'
        elif blink or rest:
            eyes += f'<path d="M{x-8} 75q8 7 16 0" fill="none"/>'
        else:
            eyes += f'<ellipse cx="{x}" cy="74" rx="10" ry="11.5" fill="#fffaf0" stroke-width="2.4"/>'
            eyes += f'<ellipse cx="{px}" cy="{py}" rx="6.4" ry="8.4" fill="{ink}" stroke="none"/>'
            eyes += f'<circle cx="{px-2.2}" cy="{py-3}" r="2.6" fill="#fff" stroke="none"/>'
            eyes += f'<circle cx="{px+2.4}" cy="{py+3.2}" r="1.4" fill="#fff" stroke="none" opacity=".85"/>'
    if angry:
        eyes += f'<path d="M88 62L111 72M172 62L149 72" fill="none" stroke="{ink}" stroke-width="4.4"/>'

    paws = ""
    for i, x in enumerate((99, 161), 1):
        y = 127 if paw == i else 114 if paw else 120
        paws += f'''<g transform="translate({x} {y})">
          <rect x="-17" y="-13" width="34" height="25" rx="12" fill="{cream}"/>
          <g fill="#ff9bb5" stroke-width="2">
            <ellipse cx="0" cy="4" rx="5" ry="3.7"/>
            <circle cx="-8" cy="-4" r="2.4"/><circle cx="0" cy="-7" r="2.4"/><circle cx="8" cy="-4" r="2.4"/>
          </g></g>'''

    keys = ""
    paw_x = 99 if paw == 1 else 161 if paw == 2 else 0
    for y in (123, 134):
        for x, width in (
            [(x, 13) for x in range(58, 203, 16)] if y == 123 else
            [(56, 16), (75, 16), (94, 72), (169, 16), (188, 16)]
        ):
            fill = "#e3dcff"
            if paw and abs(paw_x - (x + width / 2)) < width / 2 + 8:
                fill = "#ffd3e0" if paw == 1 else "#a1efcf"
            keys += f'<rect x="{x}" y="{y}" width="{width}" height="7" rx="2.5" fill="{fill}"/>'

    if angry:
        extra = f'''<g transform="translate(222 36) rotate({swing * 2})" fill="none" stroke="#ff5d73" stroke-width="3.4" stroke-linecap="round">
          <path d="M0 -9q5 0 6 5M9 0q0 5 -5 6M0 9q-5 0 -6 -5M-9 0q0 -5 5 -6"/>
        </g>
        <path transform="translate(0 {swing // 3})" d="M30 30l5 10M23 44l10 5" stroke="#ff5d73" stroke-width="3" fill="none"/>'''
    elif happy:
        off = swing // 2
        extra = f'''<g transform="translate(0 {off}) rotate(-12 32 30)">
          <path d="M32 44C8 28 20 10 32 21C44 10 56 28 32 44Z" fill="#ff7999"/>
        </g>
        <g transform="translate(232 29) scale(.68) translate(0 {swing // 3}) rotate(12)">
          <path d="M0 18C-24 2 -12 -16 0 -5C12 -16 24 2 0 18Z" fill="#ff9bb5"/>
        </g>
        <path transform="translate(231 9) rotate(14)" d="M0 0l4 8 9 1-7 6 2 9-8 -4-8 4 2 -9-7 -6 9 -1Z" fill="#ffdc77" stroke="none"/>
        <circle cx="20" cy="20" r="3" fill="#a1efcf" stroke="none"/>
        <circle cx="246" cy="61" r="3" fill="#ffdc77" stroke="none"/>
        <circle cx="58" cy="12" r="2.4" fill="#ff9bb5" stroke="none"/>
        <circle cx="213" cy="57" r="2.4" fill="#a1efcf" stroke="none"/>'''
    elif rest:
        extra = f'''<path d="M29 14a15 15 0 1 0 18 25a12 12 0 1 1 -18 -25Z" fill="#ffdc77" stroke-width="2.5"/>
        <g fill="#fff5df" stroke="none"><circle cx="54" cy="20" r="2.2"/><circle cx="22" cy="49" r="1.7"/><circle cx="43" cy="55" r="1.4"/></g>
        <g stroke="#9086e4" fill="none">
          <path transform="translate(0 {swing // 2})" d="M214 42h10l-10 12h10" stroke-width="4.5"/>
          <path transform="translate(0 {-swing // 2})" d="M232 18h15l-15 18h15" stroke-width="4.2" opacity=".88"/>
          <path transform="translate(0 {swing // 3})" d="M244 3h8l-8 10h8" stroke-width="3.5" opacity=".65"/>
        </g>'''
    else:
        main_scale = 0.88 + 0.22 * pulse
        main_opacity = 0.6 + 0.4 * pulse
        small_opacity = 1.05 - main_opacity
        extra = f'''<g transform="translate(29 38) scale({main_scale:.2f}) translate(-29 -38)" opacity="{main_opacity:.2f}">
          <path d="M29 24q1.5 12 10 13q-8.5 1 -10 13q-1.5 -12 -10 -13q8.5 -1 10 -13Z" fill="#ffdc77" stroke-width="2.5"/>
        </g>
        <g transform="translate(237 26) scale({1.05 - 0.25 * pulse:.2f}) translate(-237 -26)" opacity="{small_opacity:.2f}">
          <path d="M237 17q1 8 7 9q-6 1 -7 9q-1 -8 -7 -9q6 -1 7 -9Z" fill="#fff5df" stroke-width="2.2"/>
        </g>'''

    if angry:
        mouth = ('<path d="M120 97q10 -12 20 0" fill="none" stroke-width="3.2"/>'
                 '<path d="M127 92l3 -2 3 2" fill="none" stroke-width="2.2"/>')
    elif happy:
        mouth = ('<path d="M130 87q-6 11 -12 5M130 87q6 11 12 5" fill="none" stroke-width="3"/>'
                 '<path d="M124 94q6 7 12 0q-6 3 -12 0Z" fill="#ff8fae" stroke-width="2.2"/>')
    else:
        mouth = '<path d="M130 87q-3 10 -11 5M130 87q3 10 11 5" fill="none" stroke-width="3"/>'

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="260" height="154">
    <g stroke="{ink}" stroke-width="4.4" stroke-linecap="round" stroke-linejoin="round">
    {extra}
    <g transform="translate(0 {bob})">
      <g transform="rotate({swing} 180 125)">
        <path d="M166 115 Q222 134 223 91 Q221 77 234 78 Q251 80 242 111 Q230 149 165 136" fill="{fur}"/>
        <path d="M224 96l15 4M220 107l14 6" stroke="{stripe}" stroke-width="6"/>
      </g>
      <path d="M72 127 Q71 77 130 76 Q189 77 188 127" fill="{fur}"/>
      <path d="M64 57 Q59 3 74 8 Q86 10 104 28 Q129 21 156 28 Q182 2 190 9 Q198 16 196 57
        C221 105 176 111 130 111 C84 111 39 105 64 57Z" fill="{fur}"/>
      <g stroke="none">
        <path d="M72 45L71 18Q77 18 93 32Z M188 45L189 18Q183 18 167 32Z" fill="#ff928b"/>
        <path d="M108 29q8 27 11 -2M124 27q6 40 12 0M141 27q3 29 11 2" fill="{stripe}"/>
        <path d="M84 102 Q94 93 109 90 Q130 67 151 90 Q166 93 176 102
          Q161 109 147 105 Q138 113 130 108 Q122 113 113 105 Q99 109 84 102Z" fill="{cream}"/>
      </g>
      {eyes}
      <path d="M125 82h10l-5 5Z" fill="#ff7e9d" stroke-width="2.5"/>
      {mouth}
      <path d="M75 79Q61 76 46 72M75 87Q61 88 46 93M185 79Q199 76 214 72M185 87Q199 88 214 93" fill="none" stroke-width="3"/>
      <g stroke-width="3">{OUTFITS[outfit][1]}</g>
    </g>
    <path d="M55 118H205Q211 118 212 124L218 144Q219 151 211 151H49Q41 151 42 144L48 124Q49 118 55 118Z" fill="#797097"/>
    <path d="M54 121H206" stroke="#a79bd0" stroke-width="1.6" opacity=".55"/>
    <g stroke="none">{keys}
      <path d="M130 140C124 136 126 133 130 136C134 133 136 136 130 140Z" fill="#ff9bb5"/>
    </g>
    {paws}
    </g></svg>'''.encode()
