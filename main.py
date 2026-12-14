ENTRY = "Sorry I'm late — my alarm and I had a meeting about my lateness, and it ran over."

def main() -> None:
    assert len(ENTRY) <= 160
    print(ENTRY)


if __name__ == "__main__":
    main()
