"""Draws the last year of contributions as a football pitch.

The ball is passed between the busiest day of each stretch of the year, then scores.
Usage: python3 pitch.py calendar.json output-folder
"""
import json
import sys
from pathlib import Path

from build import DARK, LIGHT, svg, text

STEP, CELL = 13.8, 11.6
LEFT, TOP = 34, 74
PASSES = 11
# The whole year is too small to read on a phone, so the narrow layout shows its last part.
NARROW_WEEKS = 26
SECONDS = 11
# Moments in the loop, in percent.
KICK_OFF, SHOT, GOAL, RESTART = 4, 72, 76, 96
OPACITY = {"NONE": 0, "FIRST_QUARTILE": .3, "SECOND_QUARTILE": .5, "THIRD_QUARTILE": .75, "FOURTH_QUARTILE": 1}


def centre(week, day):
    return LEFT + week * STEP + CELL / 2, TOP + day["weekday"] * STEP + CELL / 2


def busiest(weeks, passes):
    """The busiest day in each of that many equal stretches, skipping stretches with none."""
    found = []
    for part in range(passes):
        start, end = part * len(weeks) // passes, (part + 1) * len(weeks) // passes
        days = [(day["contributionCount"], index, day) for index in range(start, end) for day in weeks[index]["contributionDays"]]
        count, index, day = max(days, key=lambda item: item[0])
        if count:
            found.append(centre(index, day))
    return found


def draw(c, calendar, narrow):
    weeks = calendar["weeks"][-NARROW_WEEKS:] if narrow else calendar["weeks"]
    period = "half year" if narrow else "year"
    right, bottom = LEFT + len(weeks) * STEP - 2, TOP + 7 * STEP - 2
    middle, half = (TOP + bottom) / 2, (LEFT + right) / 2
    goal_x, net_x = right + 16, right + 62

    pitch = "".join(
        f'<rect x="{LEFT - 8 + i * (right - LEFT + 24) / 12:.1f}" y="{TOP - 8}" width="{(right - LEFT + 24) / 12:.1f}" height="{bottom - TOP + 16}" fill="{c["mint"]}" opacity="{.05 if i % 2 else .1}"/>'
        for i in range(12)
    )
    pitch += f'''<g fill="none" stroke="{c['line']}" stroke-width="1.5"><rect x="{LEFT - 8}" y="{TOP - 8}" width="{goal_x - LEFT + 8}" height="{bottom - TOP + 16}"/>
<path d="M{half} {TOP - 8}V{bottom + 8}"/><circle cx="{half}" cy="{middle}" r="32"/><path d="M{goal_x} {middle - 40}H{goal_x - 62}V{middle + 40}H{goal_x}"/></g>'''

    cells = "".join(
        f'<rect x="{LEFT + week * STEP:.1f}" y="{TOP + day["weekday"] * STEP:.1f}" width="{CELL}" height="{CELL}" rx="2.5" fill="{c["mint"]}" opacity="{OPACITY[day["contributionLevel"]]}"/>'
        for week, column in enumerate(weeks)
        for day in column["contributionDays"]
        if day["contributionCount"]
    )

    net = "".join(f"M{goal_x + i * 11.5:.1f} {middle - 30 + i}V{middle + 30 - i}" for i in range(1, 4))
    net += "".join(f"M{goal_x} {middle + y}H{net_x - 6}" for y in (-18, -6, 6, 18))
    goal = f'''<g class="net" fill="none" stroke="{c['soft']}"><path d="{net}" opacity=".55"/>
<path d="M{goal_x} {middle - 30}L{net_x - 6} {middle - 25}V{middle + 25}L{goal_x} {middle + 30}" opacity=".8"/></g>
<path d="M{goal_x} {middle - 31}V{middle + 31}" stroke="{c['ink']}" stroke-width="3.5" stroke-linecap="round"/>'''

    # Starts on the centre spot when there is nothing to pass between.
    stops = busiest(weeks, PASSES // 2 + 1 if narrow else PASSES) or [(half, middle)]
    times = [KICK_OFF + (SHOT - KICK_OFF) * i / max(len(stops) - 1, 1) for i in range(len(stops))]
    points, moments = [*stops, (net_x - 20, middle + 6)], [*times, GOAL]

    lengths = [0.0]
    for (x1, y1), (x2, y2) in zip(points, points[1:]):
        lengths.append(lengths[-1] + ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** .5)
    total = lengths[-1]

    move = f"0%{{transform:translate({points[0][0]:.1f}px,{points[0][1]:.1f}px)}}" + "".join(
        f"{moment:.2f}%{{transform:translate({x:.1f}px,{y:.1f}px)}}" for (x, y), moment in zip(points, moments)
    )
    trail = f"0%{{stroke-dashoffset:{total:.1f}}}" + "".join(
        f"{moment:.2f}%{{stroke-dashoffset:{total - length:.1f}}}" for length, moment in zip(lengths, moments)
    )
    end_x, end_y = points[-1]
    css = f'''
.ball,.trail,.players circle,.net,.count,.scored{{animation:{SECONDS}s ease-in-out infinite}}
.ball{{transform:translate({end_x:.1f}px,{end_y:.1f}px);animation-name:move,blink}}
.trail{{stroke-dasharray:{total:.1f};animation-name:trail,blink}}
@keyframes move{{{move}100%{{transform:translate({end_x:.1f}px,{end_y:.1f}px)}}}}
@keyframes trail{{{trail}100%{{stroke-dashoffset:0}}}}
@keyframes blink{{0%{{opacity:0}}2%,{RESTART}%{{opacity:1}}100%{{opacity:0}}}}
.net{{animation-name:net}}@keyframes net{{0%,{GOAL - .5}%,{GOAL + 6}%,100%{{transform:none}}{GOAL + 1}%{{transform:translateX(5px)}}{GOAL + 3}%{{transform:translateX(-2px)}}}}
.scored{{opacity:0;animation-name:scored}}@keyframes scored{{0%,{GOAL}%{{opacity:0;transform:translateY(8px)}}{GOAL + 2}%,{RESTART}%{{opacity:1;transform:none}}100%{{opacity:0}}}}
.count{{animation-name:count}}@keyframes count{{0%,{GOAL}%{{opacity:1}}{GOAL + 1}%,{RESTART}%{{opacity:0}}100%{{opacity:1}}}}
.players circle{{animation-name:touch}}@keyframes touch{{0%{{r:7px;opacity:1}}7%,100%{{r:15px;opacity:0}}}}'''

    path = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in points)
    players = "".join(
        f'<circle cx="{x:.1f}" cy="{y:.1f}" r="15" opacity="0" style="animation-delay:{moment * SECONDS / 100:.2f}s"/>'
        for (x, y), moment in zip(stops, times)
    )
    made = sum(day["contributionCount"] for column in weeks for day in column["contributionDays"])
    count = f"{made if narrow else calendar['totalContributions']:,} contributions"
    edge = round(net_x - 6)
    body = f'''{text(LEFT - 8, 44, "My half year as a match" if narrow else "My year on GitHub, as a football match", 21, c["ink"], 700, 'letter-spacing="-.5"')}
<g class="count">{text(edge, 44, count, 16, c["soft"], 500, 'text-anchor="end"')}</g><g class="scored">{text(edge, 45, "Goal!", 24, c["coral"], 750, 'text-anchor="end" letter-spacing="-.5"')}</g>
{pitch}{cells}{goal}
<path class="trail" d="{path}" fill="none" stroke="{c['coral']}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
<g class="players" fill="none" stroke="{c['coral']}" stroke-width="2">{players}</g>
<g class="ball"><circle r="8" fill="#fff" stroke="#171a21" stroke-width="1.5"/><path d="M0-3.4L3.2-1 2 2.8H-2L-3.2-1Z" fill="#171a21"/><path d="M0-3.4V-7.500M3.2-1L7.1-2.300M2 2.800L4.400 6M-2 2.800L-4.400 6M-3.2-1L-7.1-2.300" stroke="#171a21" stroke-width="1.2"/></g>'''
    w, h = edge + LEFT - 8, round(bottom + 30)
    card = f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="15" fill="{c["bg"]}" stroke="{c["edge"]}"/>'
    return svg(w, h, f"My last {period} on GitHub as a football match: {count}.", card + body, css)


if __name__ == "__main__":
    source, folder = map(Path, sys.argv[1:])
    data = json.loads(source.read_text())["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    folder.mkdir(parents=True, exist_ok=True)
    for theme, colors in (("dark", DARK), ("light", LIGHT)):
        (folder / f"pitch-{theme}.svg").write_text(draw(colors, data, narrow=False))
        (folder / f"pitch-narrow-{theme}.svg").write_text(draw(colors, data, narrow=True))
