MAXINT = 2**63 - 1


def parse_data(day: int, env: str) -> list[str]:
    with open(f"inputs/test/{day}.txt") as f:
        test = [line.strip() for line in f.readlines()]

    with open(f"inputs/prod/{day}.txt") as f:
        prod = [line.strip() for line in f.readlines()]

    return test if env == "test" else prod


def mul(ls: list[int, float]) -> int | float:
    product = 1
    for n in ls:
        product *= n
    return product
