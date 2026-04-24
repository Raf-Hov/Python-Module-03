def gen_player_achievements() -> None:
    Alice = {'Crafting Genius',
             'World Savior',
             'Master Explorer',
             'Collector Supreme',
             'Untouchable',
             'Boss Slayer'}
    Bob = {'Crafting Genius',
           'Strategist',
           'World Savior',
           'Master Explorer',
           'Unstoppable',
           'Collector Supreme',
           'Untouchable'}
    Charlie = {'Strategist',
               'Speed Runner',
               'Survivor',
               'Master Explorer',
               'Treasure Hunter',
               'First Steps',
               'Collector Supreme',
               'Untouchable',
               'Sharp Mind'}
    Dylan = {'Strategist',
             'Speed Runner',
             'Unstoppable',
             'Untouchable',
             'Boss Slayer'}
    all_achiv = set(Bob | Alice | Charlie | Dylan)
    print("=== Achievement Tracker System ===")
    print(f"\nPlayer Alice: {Alice}")
    print(f"Player Bob {Bob}")
    print(f"Player Charlie: {Charlie}")
    print(f"Player Dylan: {Dylan}")
    print(f"\nAll distinct achievements: {all_achiv}")
    print(f"\nCommon achievements: {set(Bob & Alice & Charlie & Dylan)}")
    print(f"\nOnly Alice has: {set(Alice - (Bob | Charlie | Dylan))}")
    print(f"Only Bob has: {set(Bob - (Alice | Charlie | Dylan))}")
    print(f"Only Charlie has: {set(Charlie - (Bob | Alice | Dylan))}")
    print(f"Only Dylan has: {set(Dylan - (Bob | Charlie | Alice))}")
    print(f"\nAlice is missing: {set(all_achiv - Alice)}")
    print(f"Bob is missing: {set(all_achiv - Bob)}")
    print(f"Charlie is missing: {set(all_achiv - Charlie)}")
    print(f"Dylan is missing: {set(all_achiv - Dylan)}")


if __name__ == "__main__":
    gen_player_achievements()
