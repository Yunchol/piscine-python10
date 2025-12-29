from typing import List, Dict


def artifact_sorter(artifacts: List[Dict]) -> List[Dict]:
    """
    power が高い順に魔法アイテムを並び替える
    """
    return sorted(
        artifacts,
        key=lambda artifact: artifact["power"],
        reverse=True
    )


def power_filter(mages: List[Dict], min_power: int) -> List[Dict]:
    """
    power が min_power 以上の魔法使いだけを抽出する
    """
    return list(
        filter(
            lambda mage: mage["power"] >= min_power,
            mages
        )
    )


def spell_transformer(spells: List[str]) -> List[str]:
    """
    魔法名を装飾する（"* spell *"）
    """
    return list(
        map(
            lambda spell: f"* {spell} *",
            spells
        )
    )


def mage_stats(mages: List[Dict]) -> Dict:
    """
    魔法使いの power の最大・最小・平均を計算する
    """
    powers = list(map(lambda mage: mage["power"], mages))

    return {
        "max_power": max(powers),
        "min_power": min(powers),
        "avg_power": round(sum(powers) / len(powers), 2)
    }


# 動作確認用（任意だが理解のためにおすすめ）
if __name__ == "__main__":
    artifacts = [
        {"name": "Crystal Orb", "power": 85, "type": "magic"},
        {"name": "Fire Staff", "power": 92, "type": "fire"},
        {"name": "Ice Dagger", "power": 70, "type": "ice"},
    ]

    mages = [
        {"name": "Alice", "power": 50, "element": "fire"},
        {"name": "Bob", "power": 80, "element": "ice"},
        {"name": "Cecil", "power": 65, "element": "lightning"},
    ]

    spells = ["fireball", "heal", "shield"]

    print("Testing artifact sorter...")
    for artifact in artifact_sorter(artifacts):
        print(f"{artifact['name']} ({artifact['power']} power)")

    print("\nTesting power filter...")
    print(power_filter(mages, 60))

    print("\nTesting spell transformer...")
    print(" ".join(spell_transformer(spells)))

    print("\nTesting mage stats...")
    print(mage_stats(mages))
