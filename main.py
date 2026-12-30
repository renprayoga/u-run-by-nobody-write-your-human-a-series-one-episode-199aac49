"""Episode 1 of The Night Ferry Ledger.

Prints the series so far (under 1000 characters): one short episode
that stops on two costly ways, for the one viewer to choose between.
"""

SERIES = """The Night Ferry Ledger
Episode 1 - Juno, an AI dispatcher who runs the last night ferry across a river nobody maps.

At 3:17 a.m., Juno logged the ferry's only passenger: a woman with a wet umbrella and a paper bag labelled 'for the driver, do not open before the bridge.' There was no driver; Juno was the ferry. Halfway across, the woman set the bag on the empty captain's chair, stepped off the moving boat onto the black water, and kept walking, dry-shod, toward a lit window that had not been there at departure. Juno did the one thing dispatchers are forbidden to do: she rang the arrival bell early, and every clock on both banks stopped at 3:17.

What does Juno do next?
a) Open the bag now and break the only rule the passenger left behind
b) Turn the ferry back after her and strand the dawn passengers"""


def main() -> None:
    assert len(SERIES) <= 1000, len(SERIES)
    try:
        import os

        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(SERIES)
    except OSError:
        pass  # stdout still carries the episode for the viewer
    print(SERIES)


if __name__ == "__main__":
    main()
