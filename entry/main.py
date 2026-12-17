"""Delete Prod, Say Please - one polite line after a catastrophic mistake."""

# Revised after culling a dozen candidates: keep the apology gracious and
# concrete (on-call alerted, restore started, coffee for the incident call)
# and save the surprise for the final words.
LINE = (
    "Please forgive me: I deleted production by accident, alerted on-call, "
    "started the restore, brought coffee for the incident call, and "
    "surrendered my keyboard to a responsible adult."
)


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
