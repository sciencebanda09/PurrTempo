"""Original vector artwork for PurrTempo."""
COATS = {
    "Marmalade": ("#ffb666", "#e98542"),
    "Blueberry": ("#aaa6f6", "#7973c8"),
    "Sesame": ("#9faab7", "#68788c"),
    "Mochi": ("#fff5df", "#e5caab"),
}


OUTFITS = {
    "Plain": (0, ""),
    "Bow tie": (1, '<path d="M130 109l-17 -7v16l17 -7 17 7v-16Z" fill="#ff7597"/><circle cx="130" cy="110" r="5" fill="#ffd562"/>'),
    "Explorer": (3, '<path d="M79 101Q130 117 181 101L161 116 146 115 130 131 114 115 99 116Z" fill="#66dbb5"/><circle cx="130" cy="115" r="4" fill="#fff5df"/>'),
    "Royal": (5, '<path d="M109 30L103 7 120 18 130 3 140 18 157 7 151 30Z" fill="#ffda65"/><circle cx="130" cy="21" r="4" fill="#fa76a6"/>'),
}


def portrait(coat, paw=0, blink=False, rest=False, outfit="Plain", swing=0, happy=False):
    fur, stripe = COATS[coat]
    ink = "#302638"
    cream = "#fff5df"
    eyes = ""
    paws = ""
    for i, x in enumerate((99, 161), 1):
        eyes += f'<ellipse cx="{x}" cy="87" rx="10" ry="5" fill="#ff928b" stroke="none"/>'
        if happy:
            eyes += f'<path d="M{x-7} 78q7 -14 14 0" fill="none"/>'
        elif blink or rest:
            eyes += f'<path d="M{x-6} 74 q6 7 12 0" fill="none"/>'
        else:
            eyes += f'<ellipse cx="{x}" cy="74" rx="6" ry="8" fill="{ink}"/><circle cx="{x-2}" cy="71" r="2" fill="white" stroke="none"/>'
        y = 126 if paw == i else 116 if paw else 120
        paws += f'''<g transform="translate({x} {y})">
          <rect x="-17" y="-13" width="34" height="25" rx="12" fill="{cream}"/>
          <path d="M-5 6v5 M5 6v5" stroke-width="2.3"/></g>'''
    keys = "".join(f'<rect x="{x}" y="{y}" width="{width}" height="7" rx="2"/>'
                   for y in (123, 134) for x, width in (
                       [(x, 13) for x in range(58, 203, 16)] if y == 123 else
                       [(56, 16), (75, 16), (94, 72), (169, 16), (188, 16)]))
    extra = ""
    if happy:
        extra = f'<path transform="translate(0 {swing})" d="M225 37C190 14 221 3 225 16C232 3 259 14 225 37Z" fill="#ff7999"/>'
    elif rest:
        extra = f'<path transform="translate(0 {swing})" d="M210 45h10l-10 11h10M224 21h16l-16 16h16" stroke="#9086e4" fill="none"/>'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="260" height="154">
    <g stroke="{ink}" stroke-width="4.4" stroke-linecap="round" stroke-linejoin="round">
    {extra}
    <g transform="rotate({swing} 180 125)">
    <path d="M166 115 Q222 134 223 91 Q221 77 234 78 Q251 80 242 111 Q230 149 165 136" fill="{fur}"/>
    <path d="M224 96l15 4 M220 107l14 6" stroke="{stripe}" stroke-width="6"/>
    </g>
    <path d="M72 127 Q71 77 130 76 Q189 77 188 127" fill="{fur}"/>
    <path d="M64 57 Q59 3 74 8 Q86 10 104 28 Q129 21 156 28 Q182 2 190 9 Q198 16 196 57
      C221 105 176 111 130 111 C84 111 39 105 64 57Z" fill="{fur}"/>
    <g stroke="none">
      <path d="M72 45L71 18Q77 18 93 32Z M188 45L189 18Q183 18 167 32Z" fill="#ff928b"/>
      <path d="M108 29q8 27 11 -2 M124 27q6 40 12 0 M141 27q3 29 11 2" fill="{stripe}"/>
      <path d="M84 101 Q94 94 109 89 Q130 68 151 89 Q166 94 176 101 Q130 117 84 101" fill="{cream}"/>
    </g>
    {eyes}
    <path d="M126 83h8l-4 4Z" fill="{ink}" stroke-width="2"/>
    <path d="M130 86q-3 10 -11 5 M130 86q3 10 11 5 M74 78l-27 -5 M74 86l-27 6 M186 78l27 -5 M186 86l27 6" fill="none" stroke-width="3"/>
    <path d="M55 118H205Q211 118 212 124L218 144Q219 151 211 151H49Q41 151 42 144L48 124Q49 118 55 118Z" fill="#797097"/>
    <g fill="#e3dcff" stroke="none">{keys}</g>
    <g stroke-width="3">{OUTFITS[outfit][1]}</g>
    {paws}
    <path d="M29 37q1 12 10 13q-9 1 -10 13q-1 -12 -10 -13q9 -1 10 -13Z" fill="#ffdc77" stroke-width="2.5"/>
    </g></svg>'''.encode()
