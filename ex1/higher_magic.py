from typing import Callable, List


def spell_combiner(spell1: Callable, spell2: Callable) -> Callable:
    def combined(*args, **kwargs):
        return spell1(*args, **kwargs), spell2(*args, **kwargs)
    return combined


def power_amplifier(base_spell: Callable, multiplier: int) -> Callable:
    def amplified(*args, **kwargs):
        return base_spell(*args, **kwargs) * multiplier
    return amplified


def conditional_caster(condition: Callable, spell: Callable) -> Callable:
    def caster(*args, **kwargs):
        if condition(*args, **kwargs):
            return spell(*args, **kwargs)
        return "Spell fizzled"
    return caster


def spell_sequence(spells: List[Callable]) -> Callable:
    def sequence(*args, **kwargs):
        return [spell(*args, **kwargs) for spell in spells]
    return sequence


# 動作確認用
if __name__ == "__main__":
    def fireball(target):
        return f"Fireball hits {target}"

    def heal(target):
        return f"Heals {target}"

    def is_alive(target):
        return target != "Dragon"

    combined = spell_combiner(fireball, heal)
    print(combined("Knight"))

    amplified = power_amplifier(lambda x: 10, 3)
    print(amplified(None))

    conditional = conditional_caster(is_alive, fireball)
    print(conditional("Knight"))
    print(conditional("Dragon"))

    sequence = spell_sequence([fireball, heal])
    print(sequence("Hero"))
