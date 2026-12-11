"""Render the assessed evidence without adding new offer claims."""
import json
import sys

NEXT = {
    'ownership': ('exclude; the offer is investment-only', 'ask who will own the exact outlet'),
    'site': ('set aside unless an eligible site or territory is approved in writing', 'get the exact approved address and food-use confirmation'),
    'opening': ('set aside unless a revised complete quote fits the opening ceiling', 'get a complete tax-inclusive opening quote with reserve excluded'),
    'launch': ('set aside unless written launch hours and paid shift cover meet the limit', 'get written launch hours and a relief-backed rota'),
    'steady': ('set aside unless ongoing hours and paid shift cover meet the limit', 'get written ongoing hours and an absence-coverage plan'),
}


def render(report):
    answers = {}
    for case, row in report.items():
        lines = [f"Opening ceiling: ₹{row['opening_ceiling']:g} lakh, excluding your protected reserve."]
        for offer in row['offers']:
            lines.append(f"{offer['offer']}: {offer['disposition']}.")
            for name, gate in offer['gates'].items():
                sources = ', '.join(gate['pages']) or 'no verified evidence'
                val = '' if gate['value'] is None else f" ({gate['value']})"
                conflict = '; conflicting evidence' if gate['conflict'] else ''
                lines.append(f"- {name}: {gate['status']}{val} [{sources}{conflict}]")
            next_step = offer['next_check']
            action = NEXT[next_step][offer['gates'][next_step]['status'] == 'unknown'] if next_step in NEXT else 'confirm ongoing costs and terms before paying'
            lines.append(f'Next: {action}.')
        answers[case] = '\n'.join(lines)
    return answers


if __name__ == '__main__':
    print(json.dumps(render(json.load(sys.stdin)), indent=2, ensure_ascii=False))
