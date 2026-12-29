"""Public sample only: built-in fictional GBP prices stored as pence."""

EXAMPLES = [("0042", 10000, 9000), ("42", 5000, 500), ("DESK", 2000, 2050)]

def check(rows, limit=1000):
    return [(sku, "BLOCK" if abs(new-old)*10000 > old*limit else "PASS")
            for sku, old, new in rows]

if __name__ == "__main__":
    result = check(EXAMPLES)
    for sku, decision in result:
        print(f"{sku}: {decision}")
    print("Release blocked for this fictional catalogue." if any(v=="BLOCK" for _,v in result) else "Pass")
